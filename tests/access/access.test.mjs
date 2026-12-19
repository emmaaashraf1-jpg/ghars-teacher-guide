import test from 'node:test';
import assert from 'node:assert/strict';
import map from '../../access/packages.js';
import {
  normalizePath, isPublic, isAdminPath, packagesFor, canAccess, ALIASES, globMatcher,
} from '../../server/access.js';
import { globToRegExp } from '../../tools/access/build-packages.mjs';

const QATAR = ['platform', 'ln'];
const norm = (p) => {
  const n = normalizePath(p, map);
  return ALIASES[n] || n;
};

test('root and dirs and extensionless', () => {
  assert.equal(normalizePath('/', map), '/index.html');
  assert.equal(normalizePath('/trial/', map), '/trial/index.html');
  assert.equal(normalizePath('/guide', map), '/guide.html');
  assert.equal(normalizePath('/ln-allamni-lesson1', map), '/ln-allamni-lesson1.html');
});

test('arabic encoded path', () => {
  const enc = encodeURI('/ملفات/ملف.pdf');
  assert.equal(normalizePath(enc, map), '/ملفات/ملف.pdf');
  assert.equal(normalizePath('/%D9%85%D9%84%D9%81', map), '/ملف');
  // ترميز مشوَّه لا يرمي بل يعيد null
  assert.equal(normalizePath('/bad%E0%A4%A', map), null);
});

test('aliases resolve to guide', () => {
  assert.equal(norm('/الدليل'), '/guide.html');
  assert.equal(norm(encodeURI('/الدليل')), '/guide.html');
  assert.equal(norm('/التعريفي'), '/intro-guide.html');
  assert.equal(canAccess(QATAR, norm('/الدليل')), true);
  assert.equal(canAccess(['fam'], norm('/الدليل')), false);
});

test('query strings ignored', () => {
  assert.equal(normalizePath(new URL('https://h/a.webp?v=1').pathname, map), '/a.webp');
  assert.equal(normalizePath(new URL('https://h/index.html#units').pathname, map), '/index.html');
});

test('qatar sees ln and platform not mk or drafts', () => {
  assert.equal(canAccess(QATAR, '/ln-allamni-lesson1.html'), true);
  assert.equal(canAccess(QATAR, '/index.html'), true);
  assert.equal(canAccess(QATAR, '/mk-allamni-lesson1.html'), false);
  assert.equal(canAccess(QATAR, '/_home-a.html'), false);
  assert.equal(canAccess(QATAR, '/admin.html'), false);
});

test('unknown file is all-only', () => {
  assert.equal(canAccess(QATAR, '/new-page.html'), false);
  assert.equal(canAccess(['all'], '/new-page.html'), true);
});

test('shared font open to any package', () => {
  assert.deepEqual(packagesFor('/assets/AlAwwal-Regular.woff2').includes('shared'), true);
  assert.equal(canAccess(['fam'], '/assets/AlAwwal-Regular.woff2'), true);
  assert.equal(canAccess(['mk'], '/brand/logo-ghars.webp'), true);
});

test('unit card images: exactly the 18 real files are public', () => {
  const names = ['abq', 'amal', 'ashab', 'azmina', 'family', 'islam', 'kitab', 'layl', 'makhlouq',
    'maskan', 'mumin', 'nabi', 'past', 'quroon', 'ramadan', 'sihha', 'warif', 'water'];
  for (const n of names) assert.equal(isPublic(`/assets/unit-photo/${n}-card.webp`), true, n);
  for (const n of ['zzz', 'a', 'laylx', 'index']) assert.equal(isPublic(`/assets/unit-photo/${n}-card.webp`), false, n);
});

test('public list exact', () => {
  for (const p of ['/login', '/login.html', '/api/login', '/assets/access/login.css',
    '/assets/access/login.js', '/brand/logo-ghars.webp', '/assets/AlAwwal-Regular.woff2',
    '/assets/AlAwwal-Bold.woff2', '/assets/unit-photo/layl-card.webp', '/favicon.ico',
    '/favicon.svg', '/sw.js', '/trial/sw.js', '/404', '/404.html']) assert.equal(isPublic(p), true, p);
  for (const p of ['/assets/unit-photo/layl-lake.webp', '/index.html', '/assets/unit-photo/',
    '/assets/unit-photo/zzz-card.webp', '/assets/unit-photo/nope-card.webp',
    '/assets/unit-photo/layl-card.webp.html', '/api/admin/users', '/login2']) {
    assert.equal(isPublic(p), false, p);
  }
});

test('admin paths', () => {
  for (const p of ['/admin', '/admin.html', '/assets/access/admin.js', '/api/admin/', '/api/admin/users'])
    assert.equal(isAdminPath(p), true, p);
  for (const p of ['/administer', '/api/administer', '/index.html']) assert.equal(isAdminPath(p), false, p);
});

test('glob matcher parity with generator tool', () => {
  const globs = ['/assets/*.woff2', '/brand/**', '/favicon.*', '/adawat-*.html', '/a?c.html',
    '/ملفات/**', '/ملفات/*.pdf', '/_*', '/_*/**', '/x.y+z(1)/*', '/**/*.css', '/a/**/b'];
  const paths = ['/assets/a.woff2', '/assets/x/a.woff2', '/brand/a/b.webp', '/brand/', '/favicon.ico',
    '/faviconXico', '/adawat-bina.html', '/adawat-.html', '/adawat-a/b.html', '/abc.html', '/a/c.html',
    '/ملفات/م/ن.pdf', '/ملفات/ن.pdf', '/_home.html', '/_a/b/c', '/x.y+z(1)/q', '/xAy+z(1)/q',
    '/s/a.css', '/a.css', '/a/b', '/a/x/y/b', '/a/b/b'];
  for (const g of globs) {
    const a = globToRegExp(g);
    const b = globMatcher(g);
    for (const p of paths) assert.equal(b.test(p), a.test(p), `${g} vs ${p}`);
  }
});

test('illegal paths normalize to null and are denied', () => {
  for (const p of ['/brand/..%2fmk-allamni-lesson1.html', '/brand/%2e%2e%2fmk-allamni-lesson1.html',
    '/brand/..%5cmk-x.html', '/brand/..%2Fmk-x.html', '/brand/%5Cx', '/brand/../mk-allamni-lesson1.html',
    '/brand/./x', '/a//b', '/a\\b', '/a%00b', '/a%0Ab', '/%2e%2e/x']) {
    const n = normalizePath(p, map);
    assert.equal(n, null, p);
    assert.equal(canAccess(['fam'], n), false);
    assert.equal(canAccess(['all'], n), false);
    assert.equal(isPublic(n), false);
    assert.equal(isAdminPath(n), false);
    assert.deepEqual(packagesFor(n), []);
  }
});

test('legit encoded paths still normalize', () => {
  assert.equal(normalizePath('/%D9%85%D9%84%D9%81%D8%A7%D8%AA/x.pdf', map), '/ملفات/x.pdf');
  assert.equal(normalizePath('/a%20b.pdf', map), '/a b.pdf');
  assert.equal(normalizePath('/trial/', map), '/trial/index.html');
});

test('admin path exactness', () => {
  for (const p of ['/api/admin', '/api/admin/', '/api/admin/users']) assert.equal(isAdminPath(p), true, p);
  assert.equal(isAdminPath('/api/adminx'), false);
});

test('malformed encoding is null and denied', () => {
  for (const p of ['/brand/%2e%2e/mk-allamni-lesson1.html%E0%A4%A', '/brand/%2e%2e/%zz', '/bad%E0%A4%A']) {
    const n = normalizePath(p, map);
    assert.equal(n, null, p);
    assert.equal(canAccess(['fam'], n), false);
  }
});
