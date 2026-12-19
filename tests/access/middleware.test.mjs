import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import { createSession } from '../../server/session.js';
import { onRequest } from '../../functions/_middleware.js';
import { CSP } from '../../server/http.js';

const ORIGIN = 'https://ghars-teacher-guide.pages.dev';
const IMG = '/assets/arkan-img/ln-adab-masa.jpg';

async function addUser(db, o = {}) {
  const r = await db.prepare(
    'INSERT INTO users (email,name,password_hash,packages,is_admin,disabled,expires_at,created_at) VALUES (?,?,?,?,?,?,?,?)'
  ).bind(o.email ?? 'q@x.com', o.name ?? 'قطر', 'h', JSON.stringify(o.packages ?? ['platform', 'ln']),
    o.isAdmin ? 1 : 0, o.disabled ? 1 : 0, null, Date.now()).run();
  return r.meta.last_row_id;
}

async function login(db, o) {
  const uid = await addUser(db, o);
  const { cookie } = await createSession(db, uid, {}, Date.now());
  return { uid, cookie: cookie.split(';')[0] };
}

// محاكاة سلوك Cloudflare Pages للأصول: /x.html ← 308 إلى /x، ورجوع SPA إلى index.html بحالة 200.
function pagesAssets(files) {
  return async (input) => {
    const u = new URL(typeof input === 'string' ? input : input.url ?? input);
    const p = decodeURIComponent(u.pathname);
    if (p.endsWith('.html')) return new Response(null, { status: 308, headers: { Location: p.slice(0, -5) } });
    if (Object.prototype.hasOwnProperty.call(files, p)) {
      const [body, type] = files[p];
      return new Response(body, { headers: { 'Content-Type': type } });
    }
    return new Response('INDEX-HOME', { headers: { 'Content-Type': 'text/html' } });
  };
}
const DEFAULT_ASSETS = pagesAssets({ '/no-access': ['NOACCESS', 'text/html; charset=utf-8'] });

function ctx(db, path, { cookie, accept, nextCalls, method, next, assets } = {}) {
  const headers = {};
  if (cookie) headers.Cookie = cookie;
  if (accept) headers.Accept = accept;
  const pending = [];
  const c = {
    request: new Request(ORIGIN + path, { headers, method: method ?? 'GET' }),
    env: { DB: db, ASSETS: { fetch: assets ?? DEFAULT_ASSETS } },
    next: async () => {
      if (nextCalls) nextCalls.n++;
      if (next) return next();
      if (path.startsWith('/api/')) return new Response('{}', { headers: { 'Content-Type': 'application/json' } });
      return new Response('OK', { headers: { 'Cache-Control': 'public, max-age=604800', 'Content-Type': /\.(jpg|webp|png)(\?|$)/.test(path) ? 'image/jpeg' : 'text/html' } });
    },
    waitUntil: (p) => pending.push(p),
    data: {},
  };
  c.settle = () => Promise.all(pending);
  return c;
}

async function run(c) {
  const res = await onRequest(c);
  await c.settle();
  return res;
}

const views = async (db) => (await db.prepare('SELECT user_id, path FROM page_views').all()).results;

test('anonymous page → 302 to /login?next=%2Fln-program.html%3Fa%3D1', async () => {
  const db = createTestDb();
  const res = await run(ctx(db, '/ln-program.html?a=1'));
  assert.equal(res.status, 302);
  assert.equal(res.headers.get('Location'), '/login?next=%2Fln-program.html%3Fa%3D1');
});

test('anonymous Arabic page → Location stays ASCII with encoded next', async () => {
  const db = createTestDb();
  const ar = '/' + encodeURIComponent('ملفات') + '/' + encodeURIComponent('دليل') + '.html';
  const res = await run(ctx(db, ar));
  assert.equal(res.status, 302);
  const loc = res.headers.get('Location');
  assert.match(loc, /^\/login\?next=%2F%25D9/);
  assert.ok(/^[\x20-\x7e]+$/.test(loc));
  const next = new URL(loc, ORIGIN).searchParams.get('next');
  assert.equal(decodeURIComponent(next), '/ملفات/دليل.html');
});

test('anonymous Accept text/html on extensionless path → redirect', async () => {
  const db = createTestDb();
  const res = await run(ctx(db, '/guide', { accept: 'text/html,application/xhtml+xml' }));
  assert.equal(res.status, 302);
  assert.equal(res.headers.get('Location'), '/login?next=%2Fguide');
});

test('anonymous image → 401', async () => {
  const db = createTestDb();
  const res = await run(ctx(db, IMG));
  assert.equal(res.status, 401);
  assert.equal(await res.text(), '');
});

test('public login and card image pass without session', async () => {
  const db = createTestDb();
  const nextCalls = { n: 0 };
  const a = await run(ctx(db, '/login', { nextCalls }));
  assert.equal(a.status, 200);
  assert.equal(a.headers.get('Cache-Control'), 'no-store');
  const b = await run(ctx(db, '/assets/unit-photo/layl-card.webp?v=1', { nextCalls }));
  assert.equal(b.status, 200);
  assert.equal(nextCalls.n, 2);
});

test('non-canonical path → 400 before anything else', async () => {
  const db = createTestDb();
  const nextCalls = { n: 0 };
  for (const p of ['/brand/..%2fmk-allamni-lesson1.html', '/a//b.html', '/%E0%A4%A.html']) {
    const res = await run(ctx(db, p, { nextCalls }));
    assert.equal(res.status, 400, p);
    assert.equal(res.headers.get('Cache-Control'), 'no-store');
  }
  assert.equal(nextCalls.n, 0);
});

test('qatar session: ln page 200 with private no-store and Vary Cookie', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  const c = ctx(db, '/unit-layl-nahar.html', { cookie });
  const res = await run(c);
  assert.equal(res.status, 200);
  assert.equal(await res.text(), 'OK');
  assert.equal(res.headers.get('Cache-Control'), 'private, no-store');
  assert.match(res.headers.get('Vary'), /Cookie/);
  assert.equal(c.data.user.email, 'q@x.com');
});

test('qatar session: ln image gets private max-age=3600', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  const res = await run(ctx(db, IMG, { cookie }));
  assert.equal(res.status, 200);
  assert.equal(res.headers.get('Cache-Control'), 'private, max-age=3600');
  assert.match(res.headers.get('Vary'), /Cookie/);
});

test('qatar session: mk page → 403 body NOACCESS', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  const nextCalls = { n: 0 };
  const res = await run(ctx(db, '/mk-allamni-lesson1.html', { cookie, nextCalls }));
  assert.equal(res.status, 403);
  assert.equal(await res.text(), 'NOACCESS');
  assert.equal(res.headers.get('Cache-Control'), 'private, no-store');
  assert.equal(nextCalls.n, 0);
});

test('qatar session: /admin.html → 403; /api/admin/users → 403 JSON', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  const a = await run(ctx(db, '/admin.html', { cookie }));
  assert.equal(a.status, 403);
  assert.equal(await a.text(), 'NOACCESS');
  const b = await run(ctx(db, '/api/admin/users', { cookie }));
  assert.equal(b.status, 403);
  assert.match(b.headers.get('Content-Type'), /application\/json/);
});

test('admin without packages may open admin paths', async () => {
  const db = createTestDb();
  const { cookie } = await login(db, { email: 'adm@x.com', isAdmin: true, packages: [] });
  assert.equal((await run(ctx(db, '/admin.html', { cookie }))).status, 200);
  assert.equal((await run(ctx(db, '/api/admin/users', { cookie }))).status, 200);
  assert.equal((await run(ctx(db, '/mk-allamni-lesson1.html', { cookie }))).status, 403);
});

test('admin page and admin.js: admin → 200; "all" non-admin and platform+ln → 403', async () => {
  const db = createTestDb();
  const js = () => new Response('/*js*/', { headers: { 'Content-Type': 'application/javascript' } });
  const admin = await login(db, { email: 'adm@x.com', isAdmin: true, packages: ['all'] });
  const allUser = await login(db, { email: 'rev@x.com', packages: ['all'] });
  const qatar = await login(db, { email: 'q@x.com', packages: ['platform', 'ln'] });
  const cases = [
    ['/admin.html', {}], ['/admin', {}],
    ['/assets/access/admin.js', { next: js }], ['/Assets/Access/Admin.js', { next: js }],
  ];
  for (const [path, o] of cases) {
    const ok = await run(ctx(db, path, { cookie: admin.cookie, ...o }));
    assert.equal(ok.status, 200, `admin ${path}`);
    assert.equal(ok.headers.get('Vary'), 'Cookie');
    for (const who of [allUser, qatar]) {
      const nextCalls = { n: 0 };
      const res = await run(ctx(db, path, { cookie: who.cookie, nextCalls, ...o }));
      assert.equal(res.status, 403, `non-admin ${path}`);
      assert.equal(nextCalls.n, 0, `content must not be fetched for ${path}`);
    }
  }
  // حروف كبيرة: التوجيه لا يفرّق بين الحالات، فتبقى للإدارة وحدها.
  for (const who of [allUser, qatar]) {
    assert.equal((await run(ctx(db, '/ADMIN.HTML', { cookie: who.cookie }))).status, 403);
  }
  // بلا جلسة: الصفحة تُحوَّل إلى الدخول، والملفّ 401.
  assert.equal((await run(ctx(db, '/admin.html'))).status, 302);
  assert.equal((await run(ctx(db, '/assets/access/admin.js'))).status, 401);
});

test('disabled mid-session → next request redirected to login', async () => {
  const db = createTestDb();
  const { uid, cookie } = await login(db);
  assert.equal((await run(ctx(db, '/unit-layl-nahar.html', { cookie }))).status, 200);
  await db.prepare('UPDATE users SET disabled = 1 WHERE id = ?').bind(uid).run();
  const res = await run(ctx(db, '/unit-layl-nahar.html', { cookie }));
  assert.equal(res.status, 302);
  assert.match(res.headers.get('Location'), /^\/login\?next=/);
});

test('alias /الدليل allowed for ln', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  const res = await run(ctx(db, '/' + encodeURIComponent('الدليل'), { cookie }));
  assert.equal(res.status, 302);
  assert.equal(res.headers.get('Location'), '/guide.html');
  const other = await login(db, { email: 'm@x.com', packages: ['platform', 'mk'] });
  assert.equal((await run(ctx(db, '/' + encodeURIComponent('الدليل'), { cookie: other.cookie }))).status, 403);
});

test('html view logged once; image view not logged', async () => {
  const db = createTestDb();
  const { uid, cookie } = await login(db);
  await run(ctx(db, '/unit-layl-nahar.html', { cookie }));
  await run(ctx(db, IMG, { cookie }));
  await run(ctx(db, '/mk-allamni-lesson1.html', { cookie }));
  assert.deepEqual(await views(db), [{ user_id: uid, path: '/unit-layl-nahar.html' }]);
});

test('logged-in user opening /login → 302 /', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  for (const p of ['/login', '/login.html']) {
    const res = await run(ctx(db, p, { cookie }));
    assert.equal(res.status, 302);
    assert.equal(res.headers.get('Location'), '/');
  }
});

test('stale session is touched', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  await db.prepare('UPDATE sessions SET last_seen_at = ?').bind(Date.now() - 10 * 60 * 1000).run();
  await run(ctx(db, '/unit-layl-nahar.html', { cookie }));
  const seen = await db.prepare('SELECT last_seen_at FROM sessions').first('last_seen_at');
  assert.ok(Date.now() - seen < 60 * 1000);
});

test('works without waitUntil (awaits inline)', async () => {
  const db = createTestDb();
  const { uid, cookie } = await login(db);
  const c = ctx(db, '/unit-layl-nahar.html', { cookie });
  delete c.waitUntil;
  assert.equal((await onRequest(c)).status, 200);
  assert.deepEqual(await views(db), [{ user_id: uid, path: '/unit-layl-nahar.html' }]);
});

test('anonymous alias → login with next=target', async () => {
  const db = createTestDb();
  const res = await run(ctx(db, '/' + encodeURIComponent('الدليل')));
  assert.equal(res.status, 302);
  assert.equal(res.headers.get('Location'), '/login?next=%2Fguide.html');
});

test('anonymous made-up card name never reaches next()', async () => {
  const db = createTestDb();
  const nextCalls = { n: 0 };
  const res = await run(ctx(db, '/assets/unit-photo/zzz-card.webp', { nextCalls }));
  assert.ok([302, 401].includes(res.status), String(res.status));
  assert.equal(nextCalls.n, 0);
});

test('SPA fallback: non-html asset answered with text/html → 404', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  const next = () => new Response('INDEX-HOME', { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
  const res = await run(ctx(db, '/brand/nope.png', { cookie, next }));
  assert.equal(res.status, 404);
  assert.equal(res.headers.get('Cache-Control'), 'no-store');
  assert.notEqual(await res.text(), 'INDEX-HOME');
});

test('SPA fallback on a public path → 404', async () => {
  const db = createTestDb();
  const next = () => new Response('INDEX-HOME', { headers: { 'Content-Type': 'text/html' } });
  const res = await run(ctx(db, '/favicon.ico', { next }));
  assert.equal(res.status, 404);
});

test('extensionless login page (text/html) is not treated as a leak', async () => {
  const db = createTestDb();
  const res = await run(ctx(db, '/login'));
  assert.equal(res.status, 200);
  assert.equal(await res.text(), 'OK');
});

test('no-access page fetched extensionless; inline fallback when unavailable', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  const seen = [];
  const spy = async (u) => { seen.push(new URL(u).pathname); return DEFAULT_ASSETS(u); };
  const a = await run(ctx(db, '/mk-allamni-lesson1.html', { cookie, assets: spy }));
  assert.equal(a.status, 403);
  assert.equal(await a.text(), 'NOACCESS');
  assert.deepEqual(seen, ['/no-access']);
  const broken = async () => new Response(null, { status: 308, headers: { Location: '/no-access' } });
  const b = await run(ctx(db, '/mk-allamni-lesson1.html', { cookie, assets: broken }));
  assert.equal(b.status, 403);
  assert.match(await b.text(), /هذا المحتوى غير متاح لحسابك/);
  const img = async () => new Response('x', { headers: { 'Content-Type': 'image/png' } });
  const c = await run(ctx(db, '/mk-allamni-lesson1.html', { cookie, assets: img }));
  assert.match(await c.text(), /هذا المحتوى غير متاح لحسابك/);
});

test('stale gh_sess cookie is cleared on redirect and 401', async () => {
  const db = createTestDb();
  const a = await run(ctx(db, '/unit-layl-nahar.html', { cookie: 'gh_sess=bogus' }));
  assert.equal(a.status, 302);
  assert.match(a.headers.get('Set-Cookie') || '', /gh_sess=;.*Max-Age=0/);
  const b = await run(ctx(db, IMG, { cookie: 'gh_sess=bogus' }));
  assert.equal(b.status, 401);
  assert.match(b.headers.get('Set-Cookie') || '', /gh_sess=;.*Max-Age=0/);
  const c = await run(ctx(db, IMG));
  assert.equal(c.headers.get('Set-Cookie'), null);
});

test('stale __Host-gh_sess cookie: both names are cleared', async () => {
  const db = createTestDb();
  const a = await run(ctx(db, '/unit-layl-nahar.html', { cookie: '__Host-gh_sess=bogus' }));
  assert.equal(a.status, 302);
  const sc = a.headers.getSetCookie();
  assert.ok(sc.some((c) => /^__Host-gh_sess=;.*Max-Age=0/.test(c)), sc.join(' | '));
  assert.ok(sc.some((c) => /^gh_sess=;.*Max-Age=0/.test(c)), sc.join(' | '));
});

test('legacy gh_sess session cookie still opens pages', async () => {
  const db = createTestDb();
  const { cookie } = await login(db, {});
  const legacy = cookie.replace(/^__Host-gh_sess=/, 'gh_sess=');
  assert.ok(legacy.startsWith('gh_sess='));
  const res = await run(ctx(db, IMG, { cookie: legacy }));
  assert.equal(res.status, 200);
});

test('page views logged only for GET', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  await run(ctx(db, '/unit-layl-nahar.html', { cookie, method: 'HEAD' }));
  await run(ctx(db, '/unit-layl-nahar.html', { cookie, method: 'POST' }));
  assert.deepEqual(await views(db), []);
});

test('guard never purges: a touched session leaves old rows for the login purge', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  await db.prepare('UPDATE sessions SET last_seen_at = ?').bind(Date.now() - 10 * 60 * 1000).run();
  const old = Date.now() - 100 * 24 * 3600 * 1000;
  await db.prepare('INSERT INTO page_views (at,user_id,path) VALUES (?,?,?)').bind(old, 1, '/old.html').run();
  await run(ctx(db, '/unit-layl-nahar.html', { cookie }));
  const n = (await db.prepare("SELECT COUNT(*) AS n FROM page_views WHERE path = '/old.html'").first()).n;
  assert.equal(n, 1);
});

test('repo source paths → 404 for everyone, admin and "all" included, without next()', async () => {
  const db = createTestDb();
  const admin = await login(db, { email: 'adm@x.com', isAdmin: true, packages: ['all'] });
  for (const p of ['/functions/_middleware.js', '/server/session.js', '/tools/access/create-admin.mjs',
    '/access/packages.js', '/wrangler.toml', '/README-AR.md', '/.git/config', '/Tools/x.html', '/_lock-sample.html']) {
    for (const cookie of [admin.cookie, undefined]) {
      const nextCalls = { n: 0 };
      const res = await run(ctx(db, p, { cookie, nextCalls, accept: 'text/html' }));
      assert.equal(res.status, 404, `${p} ${cookie ? 'admin' : 'anon'}`);
      assert.equal(nextCalls.n, 0, p);
    }
  }
});

test('anonymous extensionless GET/HEAD without Accept → 302 to login; /api stays 401', async () => {
  const db = createTestDb();
  const a = await run(ctx(db, '/admin'));
  assert.equal(a.status, 302);
  assert.equal(a.headers.get('Location'), '/login?next=%2Fadmin');
  const h = await run(ctx(db, '/trial/index', { method: 'HEAD' }));
  assert.equal(h.status, 302);
  assert.equal((await run(ctx(db, '/api/me'))).status, 401);
  assert.equal((await run(ctx(db, IMG))).status, 401);
});

test('"all" user: unmapped extensionless pages pass via next(); others get 403', async () => {
  const db = createTestDb();
  const all = await login(db, { email: 'rev@x.com', packages: ['all'] });
  const qatar = await login(db, { email: 'q2@x.com', packages: ['platform', 'ln'] });
  for (const p of ['/trial/index', '/trial/', '/unit-template', '/lesson-template']) {
    const nextCalls = { n: 0 };
    const res = await run(ctx(db, p, { cookie: all.cookie, nextCalls }));
    assert.equal(res.status, 200, p);
    assert.equal(nextCalls.n, 1, p);
    assert.equal(res.headers.get('Cache-Control'), 'private, no-store', p);
    const no = await run(ctx(db, p, { cookie: qatar.cookie }));
    assert.equal(no.status, 403, `qatar ${p}`);
  }
});

test('session-only API answered with text/html (SPA fallback) → 404', async () => {
  const db = createTestDb();
  const { cookie } = await login(db);
  const next = () => new Response('INDEX-HOME', { headers: { 'Content-Type': 'text/html' } });
  for (const p of ['/api/me', '/api/logout']) {
    const res = await run(ctx(db, p, { cookie, next }));
    assert.equal(res.status, 404, p);
    assert.notEqual(await res.text(), 'INDEX-HOME');
  }
});

// ---- L3: ردود الحارس نفسه تحمل ترويسات الأمان؛ الملفّات الثابتة لا تُكرَّر عليها ----
function assertSecure(res, { html = false } = {}, label = '') {
  assert.equal(res.headers.get('X-Content-Type-Options'), 'nosniff', label);
  assert.equal(res.headers.get('X-Frame-Options'), 'SAMEORIGIN', label);
  assert.equal(res.headers.get('Referrer-Policy'), 'strict-origin-when-cross-origin', label);
  if (html) assert.equal(res.headers.get('Content-Security-Policy'), CSP, label);
}

test('guard-made responses carry security headers', async () => {
  const db = createTestDb();
  assertSecure(await run(ctx(db, '/ln-program.html')), {}, 'redirect to login');
  assertSecure(await run(ctx(db, IMG)), {}, '401');
  assertSecure(await run(ctx(db, '/a%2fb.html')), {}, '400');
  assertSecure(await run(ctx(db, '/server/access.js')), {}, '404 denied');
  assertSecure(await run(ctx(db, '/API/me')), {}, '404 json');
  const { cookie } = await login(db, {});
  const page = await run(ctx(db, '/mk-allamni-lesson1.html', { cookie }));
  assert.equal(page.status, 403);
  assertSecure(page, { html: true }, '403 no-access html');
  const fallback = await run(ctx(db, '/mk-allamni-lesson1.html', { cookie, assets: async () => { throw new Error('x'); } }));
  assert.equal(fallback.status, 403);
  assertSecure(fallback, { html: true }, '403 inline text');
  const bin = await run(ctx(db, '/assets/arkan-img/mk-x.jpg', { cookie }));
  assert.equal(bin.status, 403);
  assertSecure(bin, {}, '403 empty');
  assertSecure(await run(ctx(db, '/api/admin/users', { cookie })), {}, '403 json');
  assertSecure(await run(ctx(db, '/login', { cookie })), {}, 'logged-in /login redirect');
});

test('static responses from next() are not given duplicate security headers', async () => {
  const db = createTestDb();
  const { cookie } = await login(db, {});
  const res = await run(ctx(db, IMG, { cookie }));
  assert.equal(res.status, 200);
  assert.equal(res.headers.get('X-Frame-Options'), null);
  assert.equal(res.headers.get('Content-Security-Policy'), null);
});
