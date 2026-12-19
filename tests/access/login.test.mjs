import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import { hashPassword } from '../../server/crypto.js';
import { readSession } from '../../server/session.js';
import { onRequestPost as login } from '../../functions/api/login.js';
import { onRequestPost as logoutApi } from '../../functions/api/logout.js';
import { onRequestGet as logoutPage } from '../../functions/logout.js';
import { onRequestGet as me } from '../../functions/api/me.js';

const ORIGIN = 'https://site.test';
const PW = 'correct-horse-9';
let HASH;

async function addUser(db, o = {}) {
  HASH ??= await hashPassword(PW);
  await db.prepare(
    'INSERT INTO users (email,name,password_hash,packages,is_admin,disabled,expires_at,created_at) VALUES (?,?,?,?,?,?,?,?)'
  ).bind(o.email ?? 'ali@x.com', 'علي', HASH, JSON.stringify(['platform', 'ln']),
    0, o.disabled ? 1 : 0, o.expiresAt ?? null, Date.now()).run();
}
function req(body, { origin = ORIGIN, ip = '9.9.9.9', raw } = {}) {
  return new Request(ORIGIN + '/api/login', {
    method: 'POST',
    headers: { Origin: origin, 'Content-Type': 'application/json', 'CF-Connecting-IP': ip, 'User-Agent': 'Mozilla/5.0 (Windows NT 10) Chrome/120' },
    body: raw ?? JSON.stringify(body),
  });
}
const call = (db, request) => login({ request, env: { DB: db } });
const logRows = (db) => db.prepare('SELECT email,result FROM login_log ORDER BY id').all().then((r) => r.results);

test('correct login sets cookie and returns safe next', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await call(db, req({ email: 'ali@x.com', password: PW, next: '/guide.html' }));
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true, next: '/guide.html' });
  const sc = res.headers.get('Set-Cookie');
  assert.match(sc, /^gh_sess=/);
  const s = await readSession(db, sc.split(';')[0]);
  assert.equal(s.user.email, 'ali@x.com');
  const u = await db.prepare('SELECT last_login_at FROM users').first();
  assert.ok(u.last_login_at > 0);
  assert.deepEqual((await logRows(db)).map((r) => r.result), ['ok']);
});

test('next=//evil.com → /', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await call(db, req({ email: 'ali@x.com', password: PW, next: '//evil.com' }));
  assert.equal((await res.json()).next, '/');
});

test('wrong password → 401 bad and logged', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await call(db, req({ email: 'ali@x.com', password: 'nope' }));
  assert.equal(res.status, 401);
  assert.deepEqual(await res.json(), { ok: false, error: 'bad' });
  assert.equal(res.headers.get('Set-Cookie'), null);
  assert.deepEqual(await logRows(db), [{ email: 'ali@x.com', result: 'bad' }]);
});

test('unknown email → 401 bad', async () => {
  const db = createTestDb();
  const res = await call(db, req({ email: 'ghost@x.com', password: 'x' }));
  assert.equal(res.status, 401);
  assert.deepEqual(await res.json(), { ok: false, error: 'bad' });
  assert.deepEqual(await logRows(db), [{ email: 'ghost@x.com', result: 'bad' }]);
});

test('uppercase email with spaces logs in', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await call(db, req({ email: '  Ali@X.com ', password: PW }));
  assert.equal(res.status, 200);
});

test('11th attempt → 429 limited', async () => {
  const db = createTestDb();
  await addUser(db);
  for (let i = 0; i < 10; i++) {
    const r = await call(db, req({ email: 'ali@x.com', password: 'bad' + i }, { ip: '5.5.5.' + i }));
    assert.equal(r.status, 401);
  }
  const res = await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '7.7.7.7' }));
  assert.equal(res.status, 429);
  assert.deepEqual(await res.json(), { ok: false, error: 'limited' });
  const rows = await logRows(db);
  assert.equal(rows[rows.length - 1].result, 'limited');
});

test('disabled with right password → 403 inactive; wrong password stays 401', async () => {
  const db = createTestDb();
  await addUser(db, { disabled: true });
  const res = await call(db, req({ email: 'ali@x.com', password: PW }));
  assert.equal(res.status, 403);
  assert.deepEqual(await res.json(), { ok: false, error: 'inactive' });
  assert.equal(res.headers.get('Set-Cookie'), null);
  const bad = await call(db, req({ email: 'ali@x.com', password: 'zzz' }));
  assert.equal(bad.status, 401);
});

test('expired account with right password → 403 inactive', async () => {
  const db = createTestDb();
  await addUser(db, { expiresAt: Date.now() - 1000 });
  const res = await call(db, req({ email: 'ali@x.com', password: PW }));
  assert.equal(res.status, 403);
});

test('cross-origin POST → 403', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await call(db, req({ email: 'ali@x.com', password: PW }, { origin: 'https://evil.test' }));
  assert.equal(res.status, 403);
  assert.deepEqual(await logRows(db), []);
});

test('invalid body → 400 bad', async () => {
  const db = createTestDb();
  assert.equal((await call(db, req(null, { raw: 'not json' }))).status, 400);
  assert.equal((await call(db, req({ email: 5, password: 'x' }))).status, 400);
  assert.equal((await call(db, req({ email: 'a@x.com' }))).status, 400);
});

test('logout deletes session row', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await call(db, req({ email: 'ali@x.com', password: PW }));
  const ck = res.headers.get('Set-Cookie').split(';')[0];
  const out = await logoutApi({
    request: new Request(ORIGIN + '/api/logout', { method: 'POST', headers: { Origin: ORIGIN, 'Content-Type': 'application/json', Cookie: ck }, body: '{}' }),
    env: { DB: db },
  });
  assert.equal(out.status, 200);
  assert.match(out.headers.get('Set-Cookie'), /Max-Age=0/);
  assert.equal((await db.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n, 0);
});

test('GET /logout deletes session and redirects to /login', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await call(db, req({ email: 'ali@x.com', password: PW }));
  const ck = res.headers.get('Set-Cookie').split(';')[0];
  const out = await logoutPage({ request: new Request(ORIGIN + '/logout', { headers: { Cookie: ck } }), env: { DB: db } });
  assert.equal(out.status, 302);
  assert.equal(out.headers.get('Location'), '/login');
  assert.match(out.headers.get('Set-Cookie'), /Max-Age=0/);
  assert.equal((await db.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n, 0);
});

test('me returns packages', async () => {
  const user = { id: 1, email: 'ali@x.com', name: 'علي', packages: ['platform', 'ln'], isAdmin: false };
  const res = await me({ request: new Request(ORIGIN + '/api/me'), env: {}, data: { user } });
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { email: 'ali@x.com', name: 'علي', packages: ['platform', 'ln'], isAdmin: false });
});
