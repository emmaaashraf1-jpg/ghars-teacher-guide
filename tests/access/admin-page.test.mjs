// فحص ثابت لصفحة الإدارة: كلّ ما تحمّله عامّ أو مشترك أو للإدارة وحدها، ولا شيء من محتوى وحدة،
// ولا طلب خارجيّ، ولا إدراج HTML في admin.js، وأسماء الحِزم والنصوص الثابتة حرفيّة.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import map from '../../access/packages.js';
import { normalizePath, isPublic, isAdminPath, isSessionOnly, packagesFor } from '../../server/access.js';

const root = fileURLToPath(new URL('../../', import.meta.url));
const read = (p) => readFileSync(root + p, 'utf8').replace(/\r\n/g, '\n');

const HTML = read('admin.html');
const JS = read('assets/access/admin.js');
const FILES = { 'admin.html': HTML, 'assets/access/admin.js': JS };

// روابط تنقّل لا تُحمَّل مع الصفحة.
const NAV_OK = new Set(['/', '/logout', '/login']);
const UNIT_PKGS = ['ln', 'fam', 'mk', 'am', 'amn', 'platform'];

function refs(name, text) {
  const loads = [];
  const navs = [];
  if (name.endsWith('.html')) {
    for (const m of text.matchAll(/<a\b[^>]*\bhref\s*=\s*"([^"]*)"/gi)) navs.push(m[1]);
    for (const m of text.matchAll(/<(?:link|script|img|source|iframe|video|audio)\b[^>]*\b(?:src|href)\s*=\s*"([^"]*)"/gi)) loads.push(m[1]);
    for (const m of text.matchAll(/<form\b[^>]*\baction\s*=\s*"([^"]*)"/gi)) loads.push(m[1]);
    for (const m of text.matchAll(/url\(\s*['"]?([^'")]+)['"]?\s*\)/gi)) loads.push(m[1]);
  } else {
    // كلّ نصّ حرفيّ يبدأ بـ / ؛ وما يُسند إلى href تنقّلٌ لا تحميل.
    // اللاحقة الموصولة بـ+ (مثل '/activity' في '/api/admin/users/' + id + '/activity') جزءٌ
    // من مسار سابق فُحص بادئته، فلا تُعدّ مسارًا مستقلًّا.
    for (const m of text.matchAll(/(\+\s*)?(\bhref\s*=\s*)?['"`](\/[^'"`\s]*)['"`]/g)) {
      if (m[1]) continue;
      (m[2] ? navs : loads).push(m[3]);
    }
  }
  return { loads, navs };
}

const pathOf = (u) => u.split(/[?#]/)[0];

test('every URL loaded by the admin page is public, shared, session-only or admin-gated', () => {
  let count = 0;
  for (const [name, text] of Object.entries(FILES)) {
    const { loads, navs } = refs(name, text);
    for (const u of loads) {
      count++;
      assert.ok(u.startsWith('/') && !u.startsWith('//'), `${name}: not an absolute same-site path: ${u}`);
      const p = normalizePath(pathOf(u), map);
      assert.ok(p, `${name}: illegal path ${u}`);
      const need = packagesFor(p, map);
      const ok = isPublic(p) || isAdminPath(p) || isSessionOnly(p) || need.includes('shared');
      assert.ok(ok, `${name}: loads a path that is not public/shared/admin: ${u} -> ${p} (${need})`);
      assert.ok(!UNIT_PKGS.some((k) => need.includes(k)), `${name}: loads unit/platform content: ${u}`);
    }
    for (const u of navs) {
      assert.ok(NAV_OK.has(u), `${name}: unexpected link: ${u}`);
    }
  }
  assert.ok(count >= 8, 'the scan found too few URLs; the extractor is likely broken');
  // كلّ مسار مركَّب في admin.js يبدأ ببادئة إداريّة.
  for (const m of JS.matchAll(/'(\/api\/[^']*)' \+/g)) assert.ok(isAdminPath(m[1]), `composed path prefix: ${m[1]}`);
});

test('admin.html and admin.js are themselves admin-gated', () => {
  for (const p of ['/admin', '/admin.html', '/ADMIN.HTML', '/assets/access/admin.js', '/Assets/Access/Admin.js']) {
    assert.ok(isAdminPath(p), p);
    assert.ok(!isPublic(normalizePath(p, map)), p);
  }
  assert.match(HTML, /<script src="\/assets\/access\/admin\.js" defer><\/script>/);
});

test('no external or protocol-relative references', () => {
  for (const [name, text] of Object.entries(FILES)) {
    assert.ok(!/https?:\/\//i.test(text), `${name}: has an http(s) URL`);
    assert.ok(!/['"(]\/\/[a-z]/i.test(text), `${name}: has a protocol-relative URL`);
  }
});

test('admin.js never injects HTML, stores or logs secrets', () => {
  // يُحذف التعليق قبل الفحص حتى لا يُحسب ذكرُ القاعدة نفسها.
  const code = JS.replace(/\/\/[^\n]*/g, '').replace(/\/\*[\s\S]*?\*\//g, '');
  for (const re of [/innerHTML/, /outerHTML/, /insertAdjacentHTML/, /document\.write/, /\beval\s*\(/, /new Function/,
    /localStorage/, /sessionStorage/, /console\./, /\.html\s*\(/]) {
    assert.ok(!re.test(code), `admin.js uses ${re}`);
  }
  assert.ok(/replaceChildren\(/.test(code));
  assert.ok(/textContent/.test(code));
});

test('non-GET requests send JSON with same-origin credentials, and destructive actions confirm', () => {
  assert.match(JS, /credentials: 'same-origin', cache: 'no-store'/);
  assert.match(JS, /opt\.headers\['Content-Type'\] = 'application\/json'/);
  assert.match(JS, /opt\.body = body === undefined \? '\{\}' : JSON\.stringify\(body\)/);
  for (const [fn, endpoint] of [
    ['disableUser', null],
    ['resetPassword', "'/reset-password'"],
    ['kickOne', "'/api/admin/sessions/'"],
    ['kickAll', "'/sessions'"],
  ]) {
    const body = JS.slice(JS.indexOf('function ' + fn + '('));
    const fnText = body.slice(0, body.indexOf('\n  }\n') + 4);
    assert.match(fnText, /confirm\('[^']*[؀-ۿ]/, `${fn} must confirm in Arabic`);
    if (endpoint) assert.ok(fnText.includes(endpoint), `${fn} calls ${endpoint}`);
  }
  assert.match(JS, /Date\.parse\(d \+ 'T23:59:59\+03:00'\)/);
});

test('package names and fixed texts are verbatim', () => {
  for (const [k, v] of [
    ['platform', 'المنصّة: الرئيسيّة والدليل التعريفيّ والخزانة والفهارس والأدوات'],
    ['ln', 'الليل والنهار'],
    ['fam', 'نعمة العائلة'],
    ['mk', 'نعمة المسكن'],
    ['am', 'أنا مخلوق'],
    ['amn', 'أنا مؤمن'],
    ['all', 'كلّ شيء (للإدارة والمراجِعات)'],
  ]) assert.ok(JS.includes(`['${k}', '${v}']`), `package ${k}`);
  for (const s of ['تحقّقي', 'نسخ', 'لن تظهر مرّة أخرى', 'إيقاف', 'تفعيل', 'إعادة تعيين كلمة المرور',
    'الأجهزة الداخلة الآن', 'إخراج هذا الجهاز', 'إخراج الكلّ', 'انتهت الجلسة', 'navigator.clipboard.writeText']) {
    assert.ok(JS.includes(s) || HTML.includes(s), `missing: ${s}`);
  }
});

test('no emoji in the admin page', () => {
  for (const [name, text] of Object.entries(FILES)) {
    assert.ok(!/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u.test(text), `${name}: has an emoji`);
  }
});

test('new-account form pre-ticks platform and warns inline when neither platform nor all is ticked', () => {
  assert.match(JS, /packageBoxes\(\$\('newPk'\), 'np-', \['platform'\]\)/);
  assert.ok(JS.includes('بدون المنصّة لن تفتح الصفحة الرئيسيّة'));
  assert.match(JS, /\$\('newPk'\)\.addEventListener\('change'/);
  const src = JS.slice(JS.indexOf('function needsPlatformWarning'));
  const fn = new Function('return (' + src.slice(0, src.indexOf('}') + 1) + ')')();
  assert.equal(fn(['ln']), true);
  assert.equal(fn([]), true);
  assert.equal(fn(['platform', 'ln']), false);
  assert.equal(fn(['all']), false);
});
