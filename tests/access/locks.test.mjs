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
