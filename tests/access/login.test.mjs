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
  assert.match(sc, /^__Host-gh_sess=/);
  // L5: الاسم القديم يُمسح مع كلّ Set-Cookie.
  const all = res.headers.getSetCookie();
  assert.equal(all.length, 2);
  assert.match(all[1], /^gh_sess=;.*Max-Age=0/);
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

test('10 bad from one IP → 429 limited for that IP; limited attempts are not logged', async () => {
  const db = createTestDb();
  await addUser(db);
  for (let i = 0; i < 10; i++) {
    const r = await call(db, req({ email: 'ali@x.com', password: 'bad' + i }, { ip: '5.5.5.5' }));
    assert.equal(r.status, 401);
  }
  const res = await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '5.5.5.5' }));
  assert.equal(res.status, 429);
  assert.deepEqual(await res.json(), { ok: false, error: 'limited' });
  assert.equal(res.headers.get('Set-Cookie'), null);
  const rows = await logRows(db);
  assert.equal(rows.length, 10);
  assert.ok(rows.every((r) => r.result === 'bad'));
});

test('correct password from another IP still logs in while one IP is locked for that email', async () => {
  const db = createTestDb();
  await addUser(db);
  for (let i = 0; i < 12; i++) await call(db, req({ email: 'ali@x.com', password: 'bad' + i }, { ip: '6.6.6.6' }));
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '6.6.6.6' }))).status, 429);
  const ok = await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '7.7.7.7' }));
  assert.equal(ok.status, 200);
  assert.ok(ok.headers.get('Set-Cookie'));
});

test('bad attempts for one email from many IPs do not lock the account', async () => {
  const db = createTestDb();
  await addUser(db);
  for (let i = 0; i < 15; i++) await call(db, req({ email: 'ali@x.com', password: 'bad' + i }, { ip: '5.5.5.' + i }));
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '7.7.7.7' }))).status, 200);
});

test('password spraying: 30 bad from one IP across emails → that IP is limited', async () => {
  const db = createTestDb();
  await addUser(db);
  for (let i = 0; i < 30; i++) await call(db, req({ email: `u${i}@x.com`, password: 'x' }, { ip: '4.4.4.4' }));
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '4.4.4.4' }))).status, 429);
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '3.3.3.3' }))).status, 200);
});

test('IPv6 rotation inside one /64 hits the pair lock', async () => {
  const db = createTestDb();
  await addUser(db);
  for (let i = 0; i < 10; i++) await call(db, req({ email: 'ali@x.com', password: 'bad' + i }, { ip: `2001:db8:aa:bb::${i + 1}` }));
  const res = await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '2001:db8:aa:bb:1234::9' }));
  assert.equal(res.status, 429);
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '2001:db8:aa:cc::1' }))).status, 200);
});

test('per-email ceiling: 50 bad from many /64s → 429 from anywhere, no row written', async () => {
  const db = createTestDb();
  await addUser(db);
  for (let i = 0; i < 50; i++) await call(db, req({ email: 'ali@x.com', password: 'x' }, { ip: `2001:db8:${i.toString(16)}:1::1` }));
  const before = (await logRows(db)).length;
  const res = await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '9.8.7.6' }));
  assert.equal(res.status, 429);
  assert.deepEqual(await res.json(), { ok: false, error: 'limited' });
  assert.equal((await logRows(db)).length, before);
});

test('unknown-email attempts count toward the pair lock like bad', async () => {
  const db = createTestDb();
  for (let i = 0; i < 10; i++) await call(db, req({ email: 'ghost@x.com', password: 'x' }, { ip: '5.5.5.5' }));
  const res = await call(db, req({ email: 'ghost@x.com', password: 'x' }, { ip: '5.5.5.5' }));
  assert.equal(res.status, 429);
});

test('failed attempts purge old rows with probability 1/50 (in waitUntil)', async () => {
  const db = createTestDb();
  await addUser(db);
  const old = Date.now() - 100 * 24 * 3600 * 1000;
  await db.prepare('INSERT INTO page_views (at,user_id,path) VALUES (?,?,?)').bind(old, 1, '/old.html').run();
  const count = async () => (await db.prepare('SELECT COUNT(*) AS n FROM page_views').first()).n;
  const realRandom = Math.random;
  try {
    const pending = [];
    Math.random = () => 0.5;
    const r1 = await login({ request: req({ email: 'ali@x.com', password: 'wrong' }), env: { DB: db }, waitUntil: (p) => pending.push(p) });
    assert.equal(r1.status, 401);
    assert.equal(pending.length, 0);
    assert.equal(await count(), 1);
    Math.random = () => 0.001;
    const r2 = await login({ request: req({ email: 'ali@x.com', password: 'wrong' }), env: { DB: db }, waitUntil: (p) => pending.push(p) });
    assert.equal(r2.status, 401);
    assert.equal(pending.length, 1);
    await Promise.all(pending);
    assert.equal(await count(), 0);
  } finally {
    Math.random = realRandom;
  }
});

test('limited request does not purge either', async () => {
  const db = createTestDb();
  for (let i = 0; i < 10; i++) await call(db, req({ email: 'a@x.com', password: 'x' }, { ip: '5.5.5.5' }));
  const realRandom = Math.random;
  try {
    Math.random = () => 0;
    const pending = [];
    const r = await login({ request: req({ email: 'a@x.com', password: 'x' }, { ip: '5.5.5.5' }), env: { DB: db }, waitUntil: (p) => pending.push(p) });
    assert.equal(r.status, 429);
    assert.equal(pending.length, 0);
  } finally {
    Math.random = realRandom;
  }
});

// L6: الحساب الموقوف أو المنتهي يُجاب تمامًا كالكلمة الخاطئة، ويُسجَّل 'inactive' للإدارة.
test('disabled account: right and wrong password both → identical 401 bad', async () => {
  const db = createTestDb();
  await addUser(db, { disabled: true });
  const right = await call(db, req({ email: 'ali@x.com', password: PW }));
  const wrong = await call(db, req({ email: 'ali@x.com', password: 'zzz' }));
  for (const res of [right, wrong]) {
    assert.equal(res.status, 401);
    assert.deepEqual(await res.json(), { ok: false, error: 'bad' });
    assert.equal(res.headers.get('Set-Cookie'), null);
  }
  assert.deepEqual((await logRows(db)).map((r) => r.result), ['inactive', 'bad']);
  assert.equal((await db.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n, 0);
});

test('expired account with right password → 401 bad, no session', async () => {
  const db = createTestDb();
  await addUser(db, { expiresAt: Date.now() - 1000 });
  const res = await call(db, req({ email: 'ali@x.com', password: PW }));
  assert.equal(res.status, 401);
  assert.deepEqual(await res.json(), { ok: false, error: 'bad' });
  assert.equal(res.headers.get('Set-Cookie'), null);
});

test('inactive attempts count toward the lock like bad', async () => {
  const db = createTestDb();
  await addUser(db, { disabled: true });
  for (let i = 0; i < 10; i++) await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '5.5.5.5' }));
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '5.5.5.5' }))).status, 429);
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

test('a legacy gh_sess session still works and is replaced on next login', async () => {
  const db = createTestDb();
  await addUser(db);
  const first = await call(db, req({ email: 'ali@x.com', password: PW }));
  const token = first.headers.get('Set-Cookie').split(';')[0].split('=')[1];
  assert.ok(await readSession(db, `gh_sess=${token}`));
  const r = req({ email: 'ali@x.com', password: PW });
  r.headers.set('Cookie', `gh_sess=${token}`);
  await call(db, r);
  assert.equal(await readSession(db, `gh_sess=${token}`), null);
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
  const cleared = out.headers.getSetCookie();
  assert.ok(cleared.some((c) => /^__Host-gh_sess=;.*Max-Age=0/.test(c)));
  assert.ok(cleared.some((c) => /^gh_sess=;.*Max-Age=0/.test(c)));
  assert.equal((await db.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n, 0);
});

test('GET /logout deletes session and redirects to /login', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await call(db, req({ email: 'ali@x.com', password: PW }));
  const ck = res.headers.get('Set-Cookie').split(';')[0];
  const out = await logoutPage({ request: new Request(ORIGIN + '/logout', { headers: { Cookie: ck, 'Sec-Fetch-Site': 'same-origin' } }), env: { DB: db } });
  assert.equal(out.status, 302);
  assert.equal(out.headers.get('Location'), '/login');
  assert.match(out.headers.get('Set-Cookie'), /Max-Age=0/);
  const cleared = out.headers.getSetCookie();
  assert.ok(cleared.some((c) => /^__Host-gh_sess=;.*Max-Age=0/.test(c)));
  assert.ok(cleared.some((c) => /^gh_sess=;.*Max-Age=0/.test(c)));
  assert.equal((await db.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n, 0);
});

// ---- L2: GET /logout لا يُخرج إلا بطلب من الموقع نفسه ----
async function sessionCookie(db) {
  await addUser(db);
  const res = await call(db, req({ email: 'ali@x.com', password: PW }));
  return res.headers.get('Set-Cookie').split(';')[0];
}
const sessions = async (db) => (await db.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n;
const getLogout = (db, headers) => logoutPage({ request: new Request(ORIGIN + '/logout', { headers }), env: { DB: db } });

for (const [label, h] of [
  ['Sec-Fetch-Site: cross-site', { 'Sec-Fetch-Site': 'cross-site' }],
  ['Sec-Fetch-Site: same-site', { 'Sec-Fetch-Site': 'same-site' }],
  ['Sec-Fetch-Site: cross-site even with a same-origin Referer', { 'Sec-Fetch-Site': 'cross-site', Referer: ORIGIN + '/' }],
  ['no Sec-Fetch-Site, foreign Referer', { Referer: 'https://evil.test/page' }],
  ['no Sec-Fetch-Site, look-alike Referer', { Referer: 'https://site.test.evil.test/' }],
  ['no Sec-Fetch-Site and no Referer', {}],
]) {
  test(`GET /logout cross-site (${label}) → 302 / and session untouched`, async () => {
    const db = createTestDb();
    const ck = await sessionCookie(db);
    const out = await getLogout(db, { Cookie: ck, ...h });
    assert.equal(out.status, 302);
    assert.equal(out.headers.get('Location'), '/');
    assert.equal(out.headers.get('Set-Cookie'), null);
    assert.equal(out.headers.get('Clear-Site-Data'), null);
    assert.equal(out.headers.get('X-Frame-Options'), 'SAMEORIGIN');
    assert.equal(await sessions(db), 1);
    assert.ok(await readSession(db, ck));
  });
}

for (const [label, h] of [
  ['Sec-Fetch-Site: same-origin', { 'Sec-Fetch-Site': 'same-origin' }],
  ['Sec-Fetch-Site: none (typed in the address bar)', { 'Sec-Fetch-Site': 'none' }],
  ['no Sec-Fetch-Site, same-origin Referer', { Referer: ORIGIN + '/guide.html?x=1' }],
]) {
  test(`GET /logout same-origin (${label}) → logs out with Clear-Site-Data cache`, async () => {
    const db = createTestDb();
    const ck = await sessionCookie(db);
    const out = await getLogout(db, { Cookie: ck, ...h });
    assert.equal(out.status, 302);
    assert.equal(out.headers.get('Location'), '/login');
    assert.equal(out.headers.get('Clear-Site-Data'), '"cache"');
    assert.equal(out.headers.get('X-Content-Type-Options'), 'nosniff');
    assert.equal(out.headers.get('X-Frame-Options'), 'SAMEORIGIN');
    assert.equal(await sessions(db), 0);
  });
}

test('POST /api/logout: Clear-Site-Data cache on success; cross-origin stays 403 and keeps the session', async () => {
  const db = createTestDb();
  const ck = await sessionCookie(db);
  const post = (origin) => logoutApi({
    request: new Request(ORIGIN + '/api/logout', { method: 'POST', headers: { Origin: origin, 'Content-Type': 'application/json', Cookie: ck }, body: '{}' }),
    env: { DB: db },
  });
  const bad = await post('https://evil.test');
  assert.equal(bad.status, 403);
  assert.equal(bad.headers.get('Clear-Site-Data'), null);
  assert.equal(await sessions(db), 1);
  const ok = await post(ORIGIN);
  assert.equal(ok.status, 200);
  assert.equal(ok.headers.get('Clear-Site-Data'), '"cache"');
  assert.equal(await sessions(db), 0);
});

test('guard: cross-site GET /logout through the middleware keeps the session', async () => {
  const db = createTestDb();
  const cookie = await qatarCookie(db);
  const res = await guarded(db, '/logout', { cookie, handler: logoutPage, extraHeaders: { 'Sec-Fetch-Site': 'cross-site' } });
  assert.equal(res.status, 302);
  assert.equal(res.headers.get('Location'), '/');
  assert.equal(await sessions(db), 1);
});

test('me returns packages', async () => {
  const user = { id: 1, email: 'ali@x.com', name: 'علي', packages: ['platform', 'ln'], isAdmin: false };
  const res = await me({ request: new Request(ORIGIN + '/api/me'), env: {}, data: { user } });
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { email: 'ali@x.com', name: 'علي', packages: ['platform', 'ln'], isAdmin: false });
});

// ---- عبر الحارس الحقيقيّ ----
import { onRequest } from '../../functions/_middleware.js';
import { createSession } from '../../server/session.js';

function guarded(db, path, { cookie, method = 'GET', handler, body, extraHeaders = {} } = {}) {
  const headers = { ...extraHeaders };
  if (cookie) headers.Cookie = cookie;
  if (method === 'POST') { headers.Origin = ORIGIN; headers['Content-Type'] = 'application/json'; }
  const request = new Request(ORIGIN + path, { method, headers, body: method === 'POST' ? (body ?? '{}') : undefined });
  const c = { request, env: { DB: db }, data: {}, waitUntil: () => {}, next: async () => handler({ request, env: { DB: db }, data: c.data }) };
  return onRequest(c);
}
async function qatarCookie(db) {
  const r = await db.prepare('INSERT INTO users (email,name,password_hash,packages,is_admin,disabled,created_at) VALUES (?,?,?,?,0,0,?)')
    .bind('q@x.com', 'قطر', 'h', '["platform","ln"]', Date.now()).run();
  return (await createSession(db, r.meta.last_row_id, {}, Date.now())).cookie.split(';')[0];
}

test('guard: /api/me works for a non-all user', async () => {
  const db = createTestDb();
  const cookie = await qatarCookie(db);
  const res = await guarded(db, '/api/me', { cookie, handler: me });
  assert.equal(res.status, 200);
  assert.deepEqual((await res.json()).packages, ['platform', 'ln']);
});

test('guard: POST /api/logout works and removes session', async () => {
  const db = createTestDb();
  const cookie = await qatarCookie(db);
  const res = await guarded(db, '/api/logout', { cookie, method: 'POST', handler: logoutApi });
  assert.equal(res.status, 200);
  assert.equal((await db.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n, 0);
});

test('guard: GET /logout with stale cookie → 302 /login, cleared, no loop', async () => {
  const db = createTestDb();
  const res = await guarded(db, '/logout', { cookie: 'gh_sess=stale', handler: logoutPage, extraHeaders: { 'Sec-Fetch-Site': 'same-origin' } });
  assert.equal(res.status, 302);
  assert.equal(res.headers.get('Location'), '/login');
  assert.match(res.headers.get('Set-Cookie'), /Max-Age=0/);
});

test('guard: anonymous /api/me → 401', async () => {
  const db = createTestDb();
  const res = await guarded(db, '/api/me', { handler: me });
  assert.equal(res.status, 401);
});

test('safeNext: /logout and /api/* → /', async () => {
  const db = createTestDb();
  await addUser(db);
  for (const n of ['/logout', '/api/me', '/logout?x=1']) {
    const res = await call(db, req({ email: 'ali@x.com', password: PW, next: n }));
    assert.equal((await res.json()).next, '/');
  }
});

test('length caps → 400 and nothing logged', async () => {
  const db = createTestDb();
  assert.equal((await call(db, req({ email: 'a'.repeat(255), password: 'x' }))).status, 400);
  assert.equal((await call(db, req({ email: 'a@x.com', password: 'x'.repeat(1025) }))).status, 400);
  assert.deepEqual(await logRows(db), []);
});

test('login destroys a presented old session', async () => {
  const db = createTestDb();
  await addUser(db);
  const first = await call(db, req({ email: 'ali@x.com', password: PW }));
  const ck = first.headers.get('Set-Cookie').split(';')[0];
  const r = req({ email: 'ali@x.com', password: PW });
  r.headers.set('Cookie', ck);
  await call(db, r);
  assert.equal((await db.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n, 1);
});

test('successful login purges old rows (in waitUntil); failed login without the 1/50 draw does not', async () => {
  const db = createTestDb();
  await addUser(db);
  const old = Date.now() - 100 * 24 * 3600 * 1000;
  await db.prepare('INSERT INTO page_views (at,user_id,path) VALUES (?,?,?)').bind(old, 1, '/old.html').run();
  const count = async () => (await db.prepare('SELECT COUNT(*) AS n FROM page_views').first()).n;
  const realRandom = Math.random;
  Math.random = () => 0.99;
  try { await call(db, req({ email: 'ali@x.com', password: 'wrong-pass' })); } finally { Math.random = realRandom; }
  assert.equal(await count(), 1);
  const pending = [];
  const res = await login({ request: req({ email: 'ali@x.com', password: PW }), env: { DB: db }, waitUntil: (p) => pending.push(p) });
  assert.equal(res.status, 200);
  assert.equal(pending.length, 1);
  await Promise.all(pending);
  assert.equal(await count(), 0);
});

test('round 3: a teacher who logged in before from this IP still gets in while her email is over the ceiling', async () => {
  const db = createTestDb();
  await addUser(db);
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '8.8.8.8' }))).status, 200);
  for (let i = 0; i < 50; i++) await call(db, req({ email: 'ali@x.com', password: 'x' }, { ip: `2001:db8:${i.toString(16)}:1::1` }));
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '9.9.9.9' }))).status, 429);
  assert.equal((await call(db, req({ email: 'ali@x.com', password: PW }, { ip: '8.8.8.8' }))).status, 200);
});
