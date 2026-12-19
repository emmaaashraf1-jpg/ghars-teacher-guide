import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import { createSession } from '../../server/session.js';
import { onRequest } from '../../functions/_middleware.js';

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

function ctx(db, path, { cookie, accept, nextCalls } = {}) {
  const headers = {};
  if (cookie) headers.Cookie = cookie;
  if (accept) headers.Accept = accept;
  const pending = [];
  const c = {
    request: new Request(ORIGIN + path, { headers }),
    env: {
      DB: db,
      ASSETS: { fetch: async () => new Response('NOACCESS', { headers: { 'Content-Type': 'text/html' } }) },
    },
    next: async () => {
      if (nextCalls) nextCalls.n++;
      return new Response('OK', { headers: { 'Cache-Control': 'public, max-age=604800', 'Content-Type': /\.(jpg|webp)(\?|$)/.test(path) ? 'image/jpeg' : 'text/html' } });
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
  const res = await run(ctx(db, '/' + encodeURIComponent('الدليل')));
  assert.equal(res.status, 302);
  const loc = res.headers.get('Location');
  assert.match(loc, /^\/login\?next=%2F%25D8/);
  assert.ok(/^[\x20-\x7e]+$/.test(loc));
  const next = new URL(loc, ORIGIN).searchParams.get('next');
  assert.equal(decodeURIComponent(next), '/الدليل');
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
  assert.equal(res.status, 200);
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
