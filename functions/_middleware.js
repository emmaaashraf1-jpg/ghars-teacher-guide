// الحارس: يمرّ عليه كلّ طلب إلى الموقع. الأصل هو المنع.
// ESM متوافق مع Workers، بلا أيّ استيراد من node:.
import { normalizePath, resolveAlias, isPublic, isAdminPath, canAccess } from '../server/access.js';
import { readSession, touchSession } from '../server/session.js';
import { logPageView, purgeOld } from '../server/log.js';
import { json } from '../server/http.js';

const HTML_CC = 'private, no-store';
const ASSET_CC = 'private, max-age=3600';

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
  return new Response(null, { status: 302, headers: { Location: location, 'Cache-Control': 'no-store', ...extra } });
}

// يعيد استجابة جديدة بترويسات قابلة للتعديل (استجابات next() قد تكون ثابتة).
function withHeaders(res, set) {
  const out = new Response(res.body, res);
  for (const [k, v] of Object.entries(set)) out.headers.set(k, v);
  return out;
}

export async function onRequest(context) {
  const { request, env } = context;
  const url = new URL(request.url);

  // ١. المسار القانونيّ أوّلًا: غير القانونيّ يُرفض 400 قبل أيّ شيء.
  const path = normalizePath(url.pathname);
  if (path === null) {
    return new Response('Bad Request', {
      status: 400,
      headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' },
    });
  }
  const target = resolveAlias(path);
  const accept = request.headers.get('Accept') || '';
  const isPage = accept.includes('text/html') || target.endsWith('.html');
  const isLoginPage = path === '/login' || path === '/login.html';
  const cookie = request.headers.get('Cookie');
  const now = Date.now();

  // ٢. صفحة الدخول مع جلسة صالحة ← الرئيسيّة.
  if (isLoginPage && env.DB && (await readSession(env.DB, cookie, now))) {
    return redirect('/');
  }

  // ٣. المسارات العامّة.
  if (isPublic(path)) {
    const res = await context.next();
    return isLoginPage ? withHeaders(res, { 'Cache-Control': 'no-store' }) : res;
  }

  // ٤. الجلسة.
  const session = env.DB ? await readSession(env.DB, cookie, now) : null;
  if (!session) {
    if (isPage) {
      // url.pathname مرمَّز أصلًا، وencodeURIComponent يُبقي Location بحروف ASCII.
      return redirect('/login?next=' + encodeURIComponent(url.pathname + url.search), { Vary: 'Cookie' });
    }
    return new Response(null, { status: 401, headers: { 'Cache-Control': 'no-store', Vary: 'Cookie' } });
  }
  const { user } = session;
  context.data = context.data || {};
  context.data.user = user;

  // ٥. تحديث آخر ظهور، وتنظيف السجلّات القديمة معه (مرّة كلّ ٥ دقائق لكلّ جلسة على الأكثر).
  if (session.touch) {
    await later(context, touchSession(env.DB, session.sessionId, now).then(() => purgeOld(env.DB, now)));
  }

  // ٦. الصلاحيّة. مسارات الإدارة للمدير وحده، بصرف النظر عن حِزمه.
  const adminPath = isAdminPath(path) || isAdminPath(target);
  const allowed = adminPath ? user.isAdmin : canAccess(user.packages, target);
  if (!allowed) {
    if (target.startsWith('/api/')) {
      return json({ error: 'forbidden' }, 403, { Vary: 'Cookie' });
    }
    if (isPage) {
      let body = 'هذا المحتوى غير متاح لحسابك';
      let type = 'text/plain; charset=utf-8';
      if (env.ASSETS && typeof env.ASSETS.fetch === 'function') {
        const page = await env.ASSETS.fetch(new URL('/no-access.html', request.url));
        body = page.body;
        type = page.headers.get('Content-Type') || 'text/html; charset=utf-8';
      }
      return new Response(body, {
        status: 403,
        headers: { 'Content-Type': type, 'Cache-Control': HTML_CC, Vary: 'Cookie' },
      });
    }
    return new Response(null, { status: 403, headers: { 'Cache-Control': 'no-store', Vary: 'Cookie' } });
  }

  // ٧. المحتوى، بترويسات خاصّة.
  const res = await context.next();
  const isHtml = target.endsWith('.html')
    || (res.headers.get('Content-Type') || '').toLowerCase().includes('text/html');
  const out = withHeaders(res, { 'Cache-Control': isHtml ? HTML_CC : ASSET_CC });
  addVaryCookie(out.headers);

  // ٨. سجلّ الصفحات لـHTML فقط.
  if (target.endsWith('.html') && out.status === 200) {
    await later(context, logPageView(env.DB, user.id, target, now));
  }
  return out;
}
