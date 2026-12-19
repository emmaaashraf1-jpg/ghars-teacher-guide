// الحارس: يمرّ عليه كلّ طلب إلى الموقع. الأصل هو المنع.
// ESM متوافق مع Workers، بلا أيّ استيراد من node:.
//
// سلوك Cloudflare Pages الذي يراعيه الحارس:
// - بلا 404.html في الجذر يرجع أيّ مسار مفقود إلى /index.html بحالة 200 (رجوع SPA).
//   لذا أيّ مسار غير HTML يأتي جوابه text/html يُعدّ تسرّبًا ويُردّ 404.
// - /x.html يُجاب بـ308 إلى /x، فصفحة المنع تُجلب بلا امتداد.
// - _redirects لا يُطبَّق على ما يمرّ بالدوالّ، فالأسماء المختصرة تُحوَّل هنا بـ302.
import { normalizePath, resolveAlias, isPublic, isAdminPath, isSessionOnly, canAccess, isDenied } from '../server/access.js';
import { readSession, touchSession, appendClearCookies, SESSION_COOKIE, LEGACY_COOKIE } from '../server/session.js';
import { logPageView } from '../server/log.js';
import { json, securityHeaders } from '../server/http.js';

const HTML_CC = 'private, no-store';
const ASSET_CC = 'private, max-age=3600';
const API_CC = 'private, no-store';
const NO_ACCESS_TEXT = 'هذا المحتوى غير متاح لحسابك';
// صفحات تخدمها Pages بلا امتداد (لا تمرّ بخريطة الحِزم فلا تُحسم إلى .html).
const EXTLESS_PAGES = new Set(['/login', '/admin', '/no-access', '/404']);

// يستعمل waitUntil في Workers، وينتظر مباشرةً حين لا يوجد (اختبارات).
async function later(context, promise) {
  const p = Promise.resolve(promise).catch(() => {});
  if (typeof context.waitUntil === 'function') context.waitUntil(p);
  else await p;
}

function addVaryCookie(headers) {
  const v = headers.get('Vary');
  if (!v) headers.set('Vary', 'Cookie');
  else if (!/(^|,)\s*cookie\s*(,|$)/i.test(v)) headers.set('Vary', v + ', Cookie');
}

function redirect(location, extra = {}) {
  return new Response(null, { status: 302, headers: { ...securityHeaders(), Location: location, 'Cache-Control': 'no-store', ...extra } });
}

function plain(status, text) {
  return new Response(text, {
    status,
    headers: { ...securityHeaders(), 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' },
  });
}

// يعيد استجابة جديدة بترويسات قابلة للتعديل (استجابات next() قد تكون ثابتة).
function withHeaders(res, set) {
  const out = new Response(res.body, res);
  for (const [k, v] of Object.entries(set)) out.headers.set(k, v);
  return out;
}

const isHtmlType = (res) => (res.headers.get('Content-Type') || '').toLowerCase().includes('text/html');

// رجوع SPA: مسار غير HTML جاء جوابه HTML ← 404 بدل تسريب الرئيسيّة.
function leaks(target, res) {
  return !target.endsWith('.html') && !EXTLESS_PAGES.has(target) && isHtmlType(res);
}

// ASCII دائمًا: كلّ حرف غير ASCII يُرمَّز.
const asciiPath = (p) => encodeURI(p);

export async function onRequest(context) {
  const { request, env } = context;
  const url = new URL(request.url);

  // ١. المسار القانونيّ أوّلًا: غير القانونيّ يُرفض 400 قبل أيّ شيء.
  const path = normalizePath(url.pathname);
  if (path === null) return plain(400, 'Bad Request');

  // ١ب. ملفّات المستودع (المصدر والأدوات والوثائق): 404 للجميع، المدير وحزمة all معهم.
  if (isDenied(path)) return plain(404, 'Not Found');

  const target = resolveAlias(path);

  // مسارات الواجهة بحروف صغيرة فقط: توجيه Pages لا يفرّق بين الحالات، فـ/API/admin
  // كان يصل إلى دوالّ الإدارة متجاوزًا فحص isAdminPath.
  for (const p of [path, target]) {
    const low = p.toLowerCase();
    if ((low === '/api' || low.startsWith('/api/')) && p !== low) {
      return json({ error: 'not_found' }, 404);
    }
  }
  const aliased = target !== path;
  const accept = request.headers.get('Accept') || '';
  // آخر مقطع بلا امتداد في GET/HEAD صفحةٌ ولو بلا Accept (عدا الواجهة): يُحوَّل المجهول إلى الدخول.
  const lastSeg = target.slice(target.lastIndexOf('/') + 1);
  const extless = (request.method === 'GET' || request.method === 'HEAD')
    && !lastSeg.includes('.') && !target.startsWith('/api/');
  const isPage = accept.includes('text/html') || target.endsWith('.html') || extless;
  const isLoginPage = path === '/login' || path === '/login.html';
  const cookie = request.headers.get('Cookie');
  const sentCookie = [SESSION_COOKIE, LEGACY_COOKIE]
    .some((n) => new RegExp(`(^|;)\\s*${n}=`).test(cookie || ''));
  const now = Date.now();

  // ٢. صفحة الدخول مع جلسة صالحة ← الرئيسيّة.
  if (isLoginPage && env.DB && (await readSession(env.DB, cookie, now))) {
    return redirect('/');
  }

  // ٣. المسارات العامّة.
  if (isPublic(path)) {
    const res = await context.next();
    if (leaks(path, res)) return plain(404, 'Not Found');
    return isLoginPage ? withHeaders(res, { 'Cache-Control': 'no-store' }) : res;
  }

  // ٤. الجلسة.
  const session = env.DB ? await readSession(env.DB, cookie, now) : null;
  if (!session) {
    const extra = { Vary: 'Cookie' };
    let res;
    if (isPage) {
      // url.pathname مرمَّز أصلًا، وencodeURIComponent يُبقي Location بحروف ASCII.
      const back = aliased ? asciiPath(target) + url.search : url.pathname + url.search;
      res = redirect('/login?next=' + encodeURIComponent(back), extra);
    } else {
      res = new Response(null, { status: 401, headers: { ...securityHeaders(), 'Cache-Control': 'no-store', ...extra } });
    }
    if (sentCookie) appendClearCookies(res.headers);
    return res;
  }
  const { user } = session;
  context.data = context.data || {};
  context.data.user = user;

  // ٥. تحديث آخر ظهور (مرّة كلّ ٥ دقائق لكلّ جلسة على الأكثر). التنظيف بعد الدخول وحده.
  if (session.touch) {
    await later(context, touchSession(env.DB, session.sessionId, now));
  }

  // ٦. الصلاحيّة. مسارات الإدارة للمدير وحده، بصرف النظر عن حِزمه.
  const adminPath = isAdminPath(path) || isAdminPath(target);
  const sessionOnly = isSessionOnly(path);
  const allowed = sessionOnly || (adminPath ? user.isAdmin : canAccess(user.packages, target));
  if (!allowed) {
    if (target.startsWith('/api/')) {
      return json({ error: 'forbidden' }, 403, { Vary: 'Cookie' });
    }
    if (isPage) {
      let body = NO_ACCESS_TEXT;
      let type = 'text/plain; charset=utf-8';
      if (env.ASSETS && typeof env.ASSETS.fetch === 'function') {
        try {
          const page = await env.ASSETS.fetch(new URL('/no-access', request.url));
          if (page.ok && isHtmlType(page)) {
            body = page.body;
            type = page.headers.get('Content-Type');
          }
        } catch { /* يبقى النصّ المضمَّن */ }
      }
      return new Response(body, {
        status: 403,
        headers: { ...securityHeaders({ html: true }), 'Content-Type': type, 'Cache-Control': HTML_CC, Vary: 'Cookie' },
      });
    }
    return new Response(null, { status: 403, headers: { ...securityHeaders(), 'Cache-Control': 'no-store', Vary: 'Cookie' } });
  }

  // ٧. الاسم المختصر: الصلاحيّة فُحصت على الهدف، فيُحوَّل إليه (Pages لا يطبّق _redirects هنا).
  if (aliased) return redirect(asciiPath(target) + url.search, { Vary: 'Cookie' });

  // ٨. المحتوى، بترويسات خاصّة.
  const res = await context.next();
  if (leaks(target, res)) return plain(404, 'Not Found');
  const isHtml = target.endsWith('.html') || isHtmlType(res);
  // ردود الواجهة لا تُخزَّن أبدًا، ولا يُلغى no-store الذي وضعته الدالّة.
  const noStore = target.startsWith('/api/') || /no-store/i.test(res.headers.get('Cache-Control') || '');
  const out = withHeaders(res, { 'Cache-Control': noStore ? API_CC : (isHtml ? HTML_CC : ASSET_CC) });
  addVaryCookie(out.headers);

  // ٩. سجلّ الصفحات لـHTML فقط، ولطلبات GET وحدها.
  if (request.method === 'GET' && target.endsWith('.html') && out.status === 200) {
    await later(context, logPageView(env.DB, user.id, target, now));
  }
  return out;
}
