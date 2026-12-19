// منطق قفل الوحدات في الرئيسيّة (assets/access/locks.js): سكربت كلاسيكيّ يُحمَّل بـ createRequire.
import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { canAccess } from '../../server/access.js';

const require = createRequire(import.meta.url);
const { lockedUnits, isLockedHref, pageOf, UNIT_PKG } = require('../../assets/access/locks.js');
const root = fileURLToPath(new URL('../../', import.meta.url));

test('حزمة all: لا قفل', () => {
  assert.deepEqual(lockedUnits({ packages: ['all'] }), []);
});

test('حساب قطر ["platform","ln"]: أربع مقفلة والليل والنهار مفتوحة', () => {
  const l = lockedUnits({ packages: ['platform', 'ln'] });
  assert.deepEqual(l.slice().sort(), ['unit-family.html', 'unit-makhluq.html', 'unit-maskan.html', 'unit-mumin.html']);
  assert.ok(!l.includes('unit-layl-nahar.html'));
});

test('فشل /api/me أو ردّ بلا packages: لا قفل', () => {
  assert.deepEqual(lockedUnits(null), []);
  assert.deepEqual(lockedUnits(undefined), []);
  assert.deepEqual(lockedUnits({ error: 'unauthorized' }), []);
});

test('الخريطة مطابقة للحِزم وأسماء الملفّات', () => {
  assert.deepEqual(UNIT_PKG, { 'unit-layl-nahar.html': 'ln', 'unit-family.html': 'fam', 'unit-maskan.html': 'mk', 'unit-makhluq.html': 'am', 'unit-mumin.html': 'amn' });
  // كلّ صفحة وحدة لا تُفتح إلّا بحزمتها (اتّساق مع الحارس).
  for (const [page, pkg] of Object.entries(UNIT_PKG)) {
    assert.ok(canAccess([pkg], '/' + page), page);
    assert.ok(!canAccess(['platform'], '/' + page), page);
  }
});

test('مطابقة href: معامِلات ومجلّدات وروابط خارجيّة', () => {
  const l = ['unit-family.html'];
  assert.ok(isLockedHref('unit-family.html', l));
  assert.ok(isLockedHref('/unit-family.html?v=1#units', l));
  assert.ok(isLockedHref('./unit-family.html', l));
  assert.ok(!isLockedHref('unit-layl-nahar.html', l));
  assert.ok(!isLockedHref('https://evil.example/unit-family.html', l));
  assert.ok(!isLockedHref('#units', l));
  assert.equal(pageOf('//x/unit-family.html'), null);
});

test('الملفّ مشترك لكلّ حساب، والرئيسيّة تحمّله بمسار مطلق، والرمز lock موجود', () => {
  assert.ok(canAccess(['platform'], '/assets/access/locks.js'));
  assert.ok(canAccess(['ln'], '/brand/guide-icons.js'));
  const idx = readFileSync(root + 'index.html', 'utf8');
  assert.match(idx, /<script src="\/assets\/access\/locks\.js" defer><\/script>\s*<\/body>/);
  const icons = readFileSync(root + 'brand/guide-icons.js', 'utf8');
  assert.match(icons, /^\s*'lock': \{ t:'#[0-9A-F]{6}', s:'/m);
  const js = readFileSync(root + 'assets/access/locks.js', 'utf8');
  assert.doesNotMatch(js, /grayscale|saturate|opacity\(/);
});

// مستند مزيّف صغير: ما يكفي لـ accountLinks وحدها.
function fakeDoc({ withMenu = true } = {}) {
  const byId = {};
  const mk = (tag) => {
    const e = { tag, id: '', className: '', attrs: {}, textContent: '', children: [] };
    e.setAttribute = (k, v) => { e.attrs[k] = v; };
    e.getAttribute = (k) => e.attrs[k];
    e.innerHTML = undefined;
    return e;
  };
  const cta = mk('a'); cta.className = 'cta';
  const menu = mk('nav');
  menu.children = [mk('a'), cta];
  menu.querySelector = (sel) => (sel === 'a.cta' ? cta : null);
  menu.insertBefore = (node, ref) => {
    const i = ref ? menu.children.indexOf(ref) : menu.children.length;
    menu.children.splice(i, 0, node);
    if (node.id) byId[node.id] = node;
    return node;
  };
  if (withMenu) byId.menu = menu;
  return { menu, cta, getElementById: (id) => byId[id] || null, createElement: mk };
}
const { accountLinks } = require('../../assets/access/locks.js');
const linksOf = (d) => d.menu.children.filter((c) => c.className === 'gh-acct')
  .map((c) => [c.attrs.href, c.textContent]);

test('accountLinks: المدير يرى «الإدارة» و«خروج» قبل زرّ الدعوة', () => {
  const d = fakeDoc();
  assert.equal(accountLinks(d, { email: 'a@x.com', packages: ['all'], isAdmin: true }), 2);
  assert.deepEqual(linksOf(d), [['/admin', 'الإدارة'], ['/logout', 'خروج']]);
  assert.equal(d.menu.children.at(-1), d.cta);
  // لا تكرار عند الاستدعاء ثانيةً
  assert.equal(accountLinks(d, { email: 'a@x.com', packages: ['all'], isAdmin: true }), 0);
  assert.equal(linksOf(d).length, 2);
});

test('accountLinks: غير المدير «خروج» فقط؛ وبلا جلسة أو بلا قائمة لا شيء', () => {
  const d = fakeDoc();
  assert.equal(accountLinks(d, { email: 'q@x.com', packages: ['platform', 'ln'], isAdmin: false }), 1);
  assert.deepEqual(linksOf(d), [['/logout', 'خروج']]);
  const e = fakeDoc();
  assert.equal(accountLinks(e, { email: 'q@x.com', packages: [], isAdmin: 'true' }), 1);
  assert.deepEqual(linksOf(e), [['/logout', 'خروج']]);
  for (const me of [null, undefined, { error: 'unauthorized' }]) {
    const f = fakeDoc();
    assert.equal(accountLinks(f, me), 0);
    assert.deepEqual(linksOf(f), []);
  }
  assert.equal(accountLinks(fakeDoc({ withMenu: false }), { email: 'a@x.com', packages: ['all'], isAdmin: true }), 0);
});

test('accountLinks تبني بـtextContent بلا innerHTML ولا إيموجي، والرئيسيّة فيها #menu', () => {
  const js = readFileSync(root + 'assets/access/locks.js', 'utf8');
  const body = js.slice(js.indexOf('function accountLinks'), js.indexOf('function run('));
  assert.doesNotMatch(body, /innerHTML/);
  assert.doesNotMatch(body, /\p{Extended_Pictographic}/u);
  const idx = readFileSync(root + 'index.html', 'utf8');
  assert.match(idx, /<nav class="menu" id="menu"/);
});
