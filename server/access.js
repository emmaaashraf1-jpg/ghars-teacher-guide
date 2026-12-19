// قرار الوصول للمسار: منطق نقيّ بلا أيّ استيراد من node:، يعمل في Workers.
import defaultMap, { rules, pages as extraPages } from '../access/packages.js';

// مطابِق glob مطابق حرفيًّا لـ globToRegExp في tools/access/build-packages.mjs
// (يُختبر بالتكافؤ في tests/access/access.test.mjs).
// *  = أيّ حروف عدا /   ·   **  = أيّ حروف بما فيها /   ·   ?  = حرف واحد عدا /
export function globMatcher(glob) {
  let re = '';
  for (let i = 0; i < glob.length; i++) {
    const c = glob[i];
    if (c === '*') {
      if (glob[i + 1] === '*') { re += '.*'; i++; } else re += '[^/]*';
    } else if (c === '?') re += '[^/]';
    else re += c.replace(/[.+^${}()|[\]\\]/g, '\\$&');
  }
  return new RegExp('^' + re + '$');
}

const sharedRes = ((rules.packages.shared || {}).globs || []).map(globMatcher);
// صفحات HTML المنشورة خارج الخريطة (للحِزمة all وحدها): تكفي ليُحسم /x إلى /x.html.
const pageSet = new Set(extraPages || []);
const allGlobRes = Object.values(rules.packages).flatMap((d) => (d.globs || []).map(globMatcher));

export const ALIASES = { '/الدليل': '/guide.html', '/التعريفي': '/intro-guide.html' };

const PUBLIC_EXACT = new Set([
  '/login', '/login.html', '/api/login', '/logout',
  '/assets/access/login.css', '/assets/access/login.js',
  '/brand/logo-ghars.webp',
  '/assets/AlAwwal-Regular.woff2', '/assets/AlAwwal-Bold.woff2',
  '/favicon.ico', '/favicon.svg',
  '/sw.js', '/trial/sw.js',
  '/404', '/404.html',
]);
// صور بطاقات الوحدات على شاشة الدخول: قائمة حرفيّة لا نمط، حتى لا يفتح اسمٌ مختلَق
// بابًا لرجوع Pages إلى index.html.
const UNIT_CARDS = ['abq', 'amal', 'ashab', 'azmina', 'family', 'islam', 'kitab', 'layl', 'makhlouq',
  'maskan', 'mumin', 'nabi', 'past', 'quroon', 'ramadan', 'sihha', 'warif', 'water'];
for (const n of UNIT_CARDS) PUBLIC_EXACT.add(`/assets/unit-photo/${n}-card.webp`);

// يعيد null عند ترميز معطوب (غير قانونيّ ← 400).
function decode(p) {
  try { return decodeURIComponent(p); } catch { return null; }
}

// تنبيه للحارس: إن أعادت normalizePath القيمة null فالمسار غير قانونيّ ويجب الردّ 400.
// (ترميز / أو \ ، أو \ أو حرف تحكّم أو // أو مقطع . / .. بعد الفكّ.)
export function normalizePath(pathname, map = defaultMap) {
  if (/%2f|%5c/i.test(pathname)) return null;
  let p = decode(pathname);
  if (p === null) return null;
  if (p.includes('\\') || /[\x00-\x1f]/.test(p) || p.includes('//')) return null;
  if (p.split('/').some((seg) => seg === '.' || seg === '..')) return null;
  if (p === '' || p === '/') return '/index.html';
  if (!p.startsWith('/')) p = '/' + p;
  if (p.endsWith('/')) return p + 'index.html';
  const last = p.slice(p.lastIndexOf('/') + 1);
  if (!last.includes('.')) {
    const h = p + '.html';
    if (Object.prototype.hasOwnProperty.call(map, h) || pageSet.has(h) || allGlobRes.some((r) => r.test(h))) return h;
  }
  return p;
}

// ملفّات المستودع التي لا تُخدَم لأحد (ولا للمدير ولا لحزمة all): مصدر الخادم والأدوات
// والوثائق والأسرار المحتملة. المقارنة بحروف صغيرة لأنّ التوجيه لا يفرّق بين الحالات.
// (لا صفحة حيّة تحمّل شيئًا من هذه المسارات؛ فُحص بـgrep على HTML/JS/CSS المتتبَّعة.)
export const DENY_DIRS = ['/functions/', '/server/', '/migrations/', '/tests/', '/tools/', '/docs/',
  '/scratchpad/', '/access/', '/units-source/', '/node_modules/'];
const DENY_EXACT = new Set(['/wrangler.toml', '/netlify.toml', '/package.json', '/package-lock.json',
  '/optimization-report.json']);

export function isDenied(raw) {
  if (raw == null) return false;
  const p = String(raw).toLowerCase();
  if (p.split('/').some((seg) => seg.startsWith('.'))) return true;
  if (DENY_DIRS.some((d) => p.startsWith(d))) return true;
  if (DENY_EXACT.has(p)) return true;
  if (/\.(?:md|sha256|mjs)$/.test(p)) return true;
  return /^\/_[^/]*-sample\.html$/.test(p);
}

export function resolveAlias(path) {
  if (path == null) return null;
  return Object.prototype.hasOwnProperty.call(ALIASES, path) ? ALIASES[path] : path;
}

export function isPublic(path) {
  if (path == null) return false;
  return PUBLIC_EXACT.has(path);
}

// مسارات تكفيها جلسة صالحة بصرف النظر عن الحِزم.
export function isSessionOnly(path) {
  return path === '/api/me' || path === '/api/logout';
}

export function isAdminPath(raw) {
  if (raw == null) return false;
  const path = String(raw).toLowerCase(); // دفاع إضافيّ: التوجيه لا يفرّق بين الحالات
  return path === '/admin' || path === '/api/admin' || path === '/admin.html' || path === '/assets/access/admin.js'
    || path.startsWith('/api/admin/');
}

export function packagesFor(path, map = defaultMap) {
  if (path == null) return [];
  const own = Object.prototype.hasOwnProperty.call(map, path) ? map[path] : [];
  const out = own.slice();
  if (sharedRes.some((r) => r.test(path)) && !out.includes('shared')) out.push('shared');
  return out;
}

export function canAccess(userPackages, path, map = defaultMap) {
  if (path == null) return false;
  if (userPackages.includes('all')) return true;
  const need = packagesFor(path, map);
  if (need.includes('shared')) return true;
  return need.some((p) => userPackages.includes(p));
}
