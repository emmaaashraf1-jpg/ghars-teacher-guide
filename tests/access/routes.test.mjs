// M1: _routes.json يُخرج من الدوالّ ملفّات عامّة ثابتة فقط (لا تُحسب على حصّة الطلبات).
// كلّ نمط exclude يتجاوز الحارس كلّيًّا، فيجب ألّا يطابق إلا ما يعدّه server/access.js عامًّا،
// وألّا يمسّ أيّ مسار يردّه isDenied بـ404 ولا أيّ ملفّ محميّ.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import map from '../../access/packages.js';
import { normalizePath, isPublic, isDenied, isAdminPath, isSessionOnly } from '../../server/access.js';

const root = fileURLToPath(new URL('../../', import.meta.url));
const routes = JSON.parse(readFileSync(root + '_routes.json', 'utf8'));

const tracked = execFileSync('git', ['-c', 'core.quotepath=off', 'ls-files', '-z'], { cwd: root, maxBuffer: 64 << 20 })
  .toString('utf8').split('\0').filter(Boolean).map((f) => '/' + f);

// توجيه Pages: * يطابق أيّ شيء بما فيه /؛ والمطابقة تُعامَل بلا تفريق بين الحالات احتياطًا.
const routeRe = (pat) => new RegExp('^' + pat.replace(/[.+^${}()|[\]\\?]/g, '\\$&').replace(/\*/g, '.*') + '$', 'i');

const SENSITIVE = ['/functions/', '/server/', '/migrations/', '/tests/', '/tools/', '/docs/', '/access/'];
const PROBES = [
  '/functions/_middleware.js', '/functions/api/login.js', '/server/access.js', '/server/session.js',
  '/migrations/0001_init.sql', '/tests/access/routes.test.mjs', '/tools/access/build-packages.mjs',
  '/docs/x.md', '/access/rules.json', '/access/packages.js', '/admin.html', '/admin', '/assets/access/admin.js',
  '/api/login', '/api/logout', '/api/me', '/api/admin/users', '/login', '/login.html', '/logout', '/index.html', '/',
  '/wrangler.toml', '/package.json', '/.claude/settings.local.json', '/materials-library.js',
];

test('_routes.json shape: version 1, include ["/*"], within the 100-rule limit', () => {
  assert.equal(routes.version, 1);
  assert.deepEqual(routes.include, ['/*']);
  assert.ok(Array.isArray(routes.exclude) && routes.exclude.length > 0);
  assert.ok(routes.include.length + routes.exclude.length <= 100);
  assert.equal(new Set(routes.exclude.map((p) => p.toLowerCase())).size, routes.exclude.length, 'no duplicates');
});

test('every exclude is an exact tracked public file (no wildcards)', () => {
  const set = new Set(tracked);
  for (const pat of routes.exclude) {
    assert.ok(pat.startsWith('/') && !pat.includes('*'), pat);
    assert.ok(set.has(pat), `not a tracked file: ${pat}`);
    assert.equal(isPublic(pat), true, `not public: ${pat}`);
    assert.equal(isDenied(pat), false, `denied path excluded: ${pat}`);
    assert.equal(normalizePath(pat), pat, `non-canonical: ${pat}`);
    assert.ok(!/\.html?$/i.test(pat) && pat.includes('.'), `pages stay behind the guard: ${pat}`);
  }
});

test('exclude patterns match only public paths among all tracked files, map entries and probes', () => {
  const candidates = new Set([...tracked, ...Object.keys(map), ...PROBES]);
  for (const pat of routes.exclude) {
    const re = routeRe(pat);
    for (const p of candidates) {
      if (!re.test(p)) continue;
      assert.equal(p, pat, `${pat} also matches ${p} (case variant or wildcard)`);
      assert.equal(isPublic(p), true, `${pat} matches non-public ${p}`);
      assert.equal(isDenied(p), false, `${pat} matches denied ${p}`);
      assert.equal(isAdminPath(p) || isSessionOnly(p), false, `${pat} matches guarded ${p}`);
    }
  }
});

test('sensitive directories and guarded routes are never excluded', () => {
  for (const pat of routes.exclude) {
    const low = pat.toLowerCase();
    for (const d of SENSITIVE) assert.ok(!low.startsWith(d), `${pat} is under ${d}`);
    assert.ok(!low.startsWith('/api') && !low.startsWith('/admin') && !low.startsWith('/login.html') && low !== '/login' && low !== '/logout', pat);
  }
  for (const p of PROBES) {
    assert.ok(!routes.exclude.some((pat) => routeRe(pat).test(p)), `probe excluded: ${p}`);
  }
});
