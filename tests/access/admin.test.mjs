// واجهة الإدارة: كلّ طلب يمرّ بالحارس الحقيقيّ (onRequest)، و next يوجّه إلى الدالّة.
import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import { hashPassword, verifyPassword, sha256Hex } from '../../server/crypto.js';
import { createSession, readSession } from '../../server/session.js';
import { onRequest as guard } from '../../functions/_middleware.js';
import * as usersApi from '../../functions/api/admin/users.js';
import * as userApi from '../../functions/api/admin/users/[id].js';
import * as actionApi from '../../functions/api/admin/users/[id]/[action].js';
import * as sessionApi from '../../functions/api/admin/sessions/[id].js';
import { onRequestGet as meApi } from '../../functions/api/me.js';

const ORIGIN = 'https://ghars-teacher-guide.pages.dev';

async function addUser(db, o = {}) {
  const r = await db.prepare(
    'INSERT INTO users (email,name,password_hash,packages,is_admin,disabled,expires_at,created_at) VALUES (?,?,?,?,?,?,?,?)'
  ).bind(o.email ?? 'q@x.com', o.name ?? 'قطر', o.hash ?? 'h', JSON.stringify(o.packages ?? ['platform', 'ln']),
    o.isAdmin ? 1 : 0, o.disabled ? 1 : 0, o.expiresAt ?? null, o.createdAt ?? Date.now()).run();
  return r.meta.last_row_id;
}

async function sessionFor(db, uid, meta = {}) {
  const { cookie } = await createSession(db, uid, meta, Date.now());
  return cookie.split(';')[0];
}

async function setup() {
  const db = createTestDb();
  const adminId = await addUser(db, { email: 'admin@x.com', name: 'المديرة', packages: ['all'], isAdmin: true, createdAt: 1 });
  const adminCookie = await sessionFor(db, adminId);
  return { db, adminId, adminCookie };
}

const handlerFor = (method) => 'onRequest' + method[0] + method.slice(1).toLowerCase();

// موجّه صغير يحاكي توجيه Pages Functions للملفّات الأربعة.
function route(pathname) {
  let m;
  if (pathname === '/api/admin/users') return { mod: usersApi, params: {} };
  if ((m = pathname.match(/^\/api\/admin\/users\/([^/]+)$/))) return { mod: userApi, params: { id: m[1] } };
  if ((m = pathname.match(/^\/api\/admin\/users\/([^/]+)\/([^/]+)$/))) return { mod: actionApi, params: { id: m[1], action: m[2] } };
  if ((m = pathname.match(/^\/api\/admin\/sessions\/([^/]+)$/))) return { mod: sessionApi, params: { id: m[1] } };
  return null;
}

async function call(db, method, path, { cookie, body, origin = ORIGIN, json = true } = {}) {
  const headers = { Accept: 'application/json' };
  if (cookie) headers.Cookie = cookie;
  if (origin) headers.Origin = origin;
  if (json && method !== 'GET') headers['Content-Type'] = 'application/json';
  const request = new Request(ORIGIN + path, {
    method,
    headers,
    body: body === undefined ? undefined : (typeof body === 'string' ? body : JSON.stringify(body)),
  });
  const pending = [];
  const context = {
    request,
    env: { DB: db },
    data: {},
    params: {},
    waitUntil: (p) => pending.push(p),
  };
  context.next = async () => {
    const r = route(new URL(request.url).pathname);
    if (!r) return new Response('{}', { status: 404, headers: { 'Content-Type': 'application/json' } });
    const fn = r.mod[handlerFor(method)];
    if (!fn) return new Response('{}', { status: 405, headers: { 'Content-Type': 'application/json' } });
    return fn({ ...context, params: r.params });
  };
  const res = await guard(context);
  await Promise.all(pending);
  const text = await res.text();
  let data = null;
  try { data = text ? JSON.parse(text) : null; } catch { data = text; }
  return { status: res.status, data, text };
}

const sessionCount = async (db, uid) =>
  db.prepare('SELECT COUNT(*) AS n FROM sessions WHERE user_id = ?').bind(uid).first('n');

const PAST = 1_000_000_000_001; // مِلّي ثانية في الماضي (> 1e12)
const NEW_USER = { email: 'Qatar@X.com ', name: 'حساب قطر', packages: ['platform', 'ln'], expiresAt: null, isAdmin: false };

// ---- الاختبارات العشرة في الخطّة ----

test('create returns one-time password that verifies', async () => {
  const { db, adminCookie } = await setup();
  const r = await call(db, 'POST', '/api/admin/users', { cookie: adminCookie, body: NEW_USER });
  assert.equal(r.status, 201);
  assert.equal(typeof r.data.password, 'string');
  assert.equal(r.data.password.length, 16);
  assert.equal(r.data.user.email, 'qatar@x.com');
  assert.deepEqual(r.data.user.packages, ['platform', 'ln']);
  assert.equal(r.data.user.isAdmin, false);
  assert.equal(r.data.user.disabled, false);
  assert.equal(r.data.user.expiresAt, null);
  assert.equal('password_hash' in r.data.user, false);
  const row = await db.prepare('SELECT password_hash FROM users WHERE id = ?').bind(r.data.user.id).first();
  assert.notEqual(row.password_hash, r.data.password);
  assert.match(row.password_hash, /^pbkdf2\$100000\$/);
  assert.equal(await verifyPassword(r.data.password, row.password_hash), true);
  // لا تظهر كلمة المرور في القائمة.
  const list = await call(db, 'GET', '/api/admin/users', { cookie: adminCookie });
  assert.equal(list.text.includes(r.data.password), false);
});

test('invalid package → 400', async () => {
  const { db, adminCookie } = await setup();
  for (const packages of [['shared'], ['nope'], [], 'ln', ['ln', 'ln'], [1], null]) {
    const r = await call(db, 'POST', '/api/admin/users', { cookie: adminCookie, body: { ...NEW_USER, packages } });
    assert.equal(r.status, 400, JSON.stringify(packages));
  }
  assert.equal(await db.prepare('SELECT COUNT(*) AS n FROM users').first('n'), 1);
});

test('duplicate email (case) → 409', async () => {
  const { db, adminCookie } = await setup();
  const a = await call(db, 'POST', '/api/admin/users', { cookie: adminCookie, body: NEW_USER });
  assert.equal(a.status, 201);
  const b = await call(db, 'POST', '/api/admin/users', { cookie: adminCookie, body: { ...NEW_USER, email: ' QATAR@x.COM' } });
  assert.equal(b.status, 409);
  assert.equal(b.data.password, undefined);
});

test('disable kicks sessions', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  const c1 = await sessionFor(db, uid);
  await sessionFor(db, uid);
  const r = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, body: { disabled: true } });
  assert.equal(r.status, 200);
  assert.equal(r.data.user.disabled, true);
  assert.equal(await sessionCount(db, uid), 0);
  assert.equal(await readSession(db, c1), null);
});

test('self-disable → 400 self', async () => {
  const { db, adminId, adminCookie } = await setup();
  const r = await call(db, 'PATCH', `/api/admin/users/${adminId}`, { cookie: adminCookie, body: { disabled: true } });
  assert.equal(r.status, 400);
  assert.deepEqual(r.data, { error: 'self' });
  const r2 = await call(db, 'PATCH', `/api/admin/users/${adminId}`, { cookie: adminCookie, body: { isAdmin: false } });
  assert.equal(r2.status, 400);
  assert.deepEqual(r2.data, { error: 'self' });
  const row = await db.prepare('SELECT disabled,is_admin FROM users WHERE id = ?').bind(adminId).first();
  assert.deepEqual(row, { disabled: 0, is_admin: 1 });
  assert.equal(await sessionCount(db, adminId), 1);
});

test('reset password kicks sessions and old password fails', async () => {
  const { db, adminCookie } = await setup();
  const oldHash = await hashPassword('old-pass-123');
  const uid = await addUser(db, { hash: oldHash });
  await sessionFor(db, uid);
  const r = await call(db, 'POST', `/api/admin/users/${uid}/reset-password`, { cookie: adminCookie });
  assert.equal(r.status, 200);
  assert.equal(typeof r.data.password, 'string');
  assert.equal(r.data.password.length, 16);
  assert.equal(await sessionCount(db, uid), 0);
  const row = await db.prepare('SELECT password_hash FROM users WHERE id = ?').bind(uid).first();
  assert.equal(await verifyPassword('old-pass-123', row.password_hash), false);
  assert.equal(await verifyPassword(r.data.password, row.password_hash), true);
});

test('activity never exposes raw token', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db, { hash: 'pbkdf2$100000$SECRETSALT$SECRETHASH' });
  const cookie = await sessionFor(db, uid, { ip: '1.2.3.4', country: 'QA', city: 'Doha', device: 'iPhone · Safari' });
  const token = cookie.split('=')[1];
  await db.prepare("INSERT INTO login_log (at,user_id,email,result,ip,country,city,device) VALUES (?,?,?,?,?,?,?,?)")
    .bind(Date.now(), uid, 'q@x.com', 'ok', '1.2.3.4', 'QA', 'Doha', 'iPhone · Safari').run();
  for (const p of ['/a.html', '/a.html', '/b.html']) {
    await db.prepare('INSERT INTO page_views (at,user_id,path) VALUES (?,?,?)').bind(Date.now(), uid, p).run();
  }
  const r = await call(db, 'GET', `/api/admin/users/${uid}/activity`, { cookie: adminCookie });
  assert.equal(r.status, 200);
  assert.equal(r.text.includes(token), false);
  assert.equal(r.text.includes('SECRETHASH'), false);
  assert.equal(r.text.includes('password_hash'), false);
  assert.equal(r.data.sessions.length, 1);
  const s = r.data.sessions[0];
  assert.equal(s.id, await sha256Hex(token));
  assert.deepEqual(Object.keys(s).sort(), ['city', 'country', 'createdAt', 'device', 'id', 'ip', 'lastSeenAt']);
  assert.equal(s.ip, '1.2.3.4');
  assert.equal(r.data.logins.length, 1);
  assert.equal(r.data.logins[0].result, 'ok');
  assert.deepEqual(r.data.pages.map((p) => [p.path, p.count]), [['/a.html', 2], ['/b.html', 1]]);
  assert.ok(r.data.pages[0].lastAt > 0);
});

test('delete one session leaves others', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  const c1 = await sessionFor(db, uid);
  const c2 = await sessionFor(db, uid);
  const id1 = await sha256Hex(c1.split('=')[1]);
  const r = await call(db, 'DELETE', `/api/admin/sessions/${id1}`, { cookie: adminCookie });
  assert.equal(r.status, 200);
  assert.deepEqual(r.data, { ok: true });
  assert.equal(await readSession(db, c1), null);
  assert.ok(await readSession(db, c2));
  assert.equal(await sessionCount(db, uid), 1);
});

test('non-admin → 403', async () => {
  const { db } = await setup();
  const uid = await addUser(db, { packages: ['all'] });
  const cookie = await sessionFor(db, uid);
  for (const [m, p, body] of [
    ['GET', '/api/admin/users'],
    ['POST', '/api/admin/users', NEW_USER],
    ['PATCH', `/api/admin/users/${uid}`, { isAdmin: true }],
    ['GET', `/api/admin/users/${uid}/activity`],
  ]) {
    const r = await call(db, m, p, { cookie, body });
    assert.equal(r.status, 403, `${m} ${p}`);
  }
  const row = await db.prepare('SELECT is_admin FROM users WHERE id = ?').bind(uid).first();
  assert.equal(row.is_admin, 0);
  // بلا جلسة: 401.
  const anon = await call(db, 'GET', '/api/admin/users');
  assert.equal(anon.status, 401);
});

test('cross-origin PATCH → 403', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  const r = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, origin: 'https://evil.com', body: { disabled: true } });
  assert.equal(r.status, 403);
  const r2 = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, origin: null, body: { disabled: true } });
  assert.equal(r2.status, 403);
  const r3 = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, json: false, body: '{"disabled":true}' });
  assert.equal(r3.status, 403);
  const row = await db.prepare('SELECT disabled FROM users WHERE id = ?').bind(uid).first();
  assert.equal(row.disabled, 0);
});

// ---- تحقّق إضافيّ ----

test('list: fields, order created_at DESC, sessions and share alert', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db, { createdAt: 5, expiresAt: 9e12 });
  await sessionFor(db, uid);
  await sessionFor(db, uid);
  const now = Date.now();
  for (const d of ['a', 'b', 'c', 'd']) {
    await db.prepare("INSERT INTO login_log (at,user_id,email,result,device,country) VALUES (?,?,?,?,?,?)")
      .bind(now, uid, 'q@x.com', 'ok', d, 'QA').run();
  }
  const r = await call(db, 'GET', '/api/admin/users', { cookie: adminCookie });
  assert.equal(r.status, 200);
  assert.deepEqual(r.data.map((u) => u.email), ['q@x.com', 'admin@x.com']);
  const u = r.data[0];
  assert.deepEqual(Object.keys(u).sort(), ['activeSessions', 'createdAt', 'disabled', 'email', 'expiresAt', 'id', 'isAdmin',
    'lastLoginAt', 'lastLoginWhere', 'name', 'packages', 'shareAlert'].sort());
  assert.equal(u.activeSessions, 2);
  assert.equal(u.shareAlert, true);
  assert.equal(u.expiresAt, 9e12);
  assert.equal(r.data[1].isAdmin, true);
  assert.equal(r.data[1].shareAlert, false);
  assert.equal(r.text.includes('password_hash'), false);
});

test('create: strict validation → 400', async () => {
  const { db, adminCookie } = await setup();
  const bad = [
    { ...NEW_USER, email: 'no-at-sign' },
    { ...NEW_USER, email: 'a b@x.com' },
    { ...NEW_USER, email: 5 },
    { ...NEW_USER, name: 'ا'.repeat(101) },
    { ...NEW_USER, name: '   ' },
    { ...NEW_USER, name: undefined },
    { ...NEW_USER, expiresAt: 1.5 },
    { ...NEW_USER, expiresAt: '123' },
    JSON.stringify({ ...NEW_USER, expiresAt: 0 }).replace('"expiresAt":0', '"expiresAt":1e400'),
    { ...NEW_USER, isAdmin: 'true' },
    { ...NEW_USER, isAdmin: 1 },
    { ...NEW_USER, extra: 1 },
  ];
  for (const body of bad) {
    const r = await call(db, 'POST', '/api/admin/users', { cookie: adminCookie, body });
    assert.equal(r.status, 400, JSON.stringify(body));
  }
  for (const raw of ['not json', '[]', 'null']) {
    const r = await call(db, 'POST', '/api/admin/users', { cookie: adminCookie, body: raw });
    assert.equal(r.status, 400, raw);
  }
  assert.equal(await db.prepare('SELECT COUNT(*) AS n FROM users').first('n'), 1);
  const ok = await call(db, 'POST', '/api/admin/users', { cookie: adminCookie, body: { ...NEW_USER, name: 'ا'.repeat(100), expiresAt: 2000000000000, isAdmin: true } });
  assert.equal(ok.status, 201);
  assert.equal(ok.data.user.isAdmin, true);
  assert.equal(ok.data.user.expiresAt, 2000000000000);
});

test('patch: updates fields; bad id → 400; unknown id → 404; bad body → 400', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  const c = await sessionFor(db, uid);
  const r = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, body: { name: 'جديد', packages: ['fam'], expiresAt: 9e12 } });
  assert.equal(r.status, 200);
  assert.equal(r.data.user.name, 'جديد');
  assert.deepEqual(r.data.user.packages, ['fam']);
  assert.equal(r.data.user.expiresAt, 9e12);
  assert.ok(await readSession(db, c), 'future expiry keeps sessions');
  for (const id of ['0', '-1', 'abc', '1.5', '01x']) {
    const x = await call(db, 'PATCH', `/api/admin/users/${id}`, { cookie: adminCookie, body: { name: 'x' } });
    assert.equal(x.status, 400, id);
  }
  const nf = await call(db, 'PATCH', '/api/admin/users/9999', { cookie: adminCookie, body: { name: 'x' } });
  assert.equal(nf.status, 404);
  for (const body of [{ disabled: 'yes' }, { packages: ['shared'] }, { name: 'ا'.repeat(101) }, { expiresAt: 'x' }, { email: 'a@b.co' }]) {
    const x = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, body });
    assert.equal(x.status, 400, JSON.stringify(body));
  }
});

test('patch: past expiresAt kicks sessions; re-enable works', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  await sessionFor(db, uid);
  const r = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, body: { expiresAt: PAST } });
  assert.equal(r.status, 200);
  assert.equal(await sessionCount(db, uid), 0);
  await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, body: { disabled: true } });
  const en = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, body: { disabled: false, expiresAt: null } });
  assert.equal(en.status, 200);
  assert.equal(en.data.user.disabled, false);
  assert.equal(en.data.user.expiresAt, null);
});

test('self: past expiresAt → 400 self; own name edit allowed', async () => {
  const { db, adminId, adminCookie } = await setup();
  const r = await call(db, 'PATCH', `/api/admin/users/${adminId}`, { cookie: adminCookie, body: { expiresAt: PAST } });
  assert.equal(r.status, 400);
  assert.deepEqual(r.data, { error: 'self' });
  const ok = await call(db, 'PATCH', `/api/admin/users/${adminId}`, { cookie: adminCookie, body: { name: 'اسم', isAdmin: true, disabled: false } });
  assert.equal(ok.status, 200);
});

test('delete all user sessions; unknown user → 404', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  await sessionFor(db, uid);
  await sessionFor(db, uid);
  const r = await call(db, 'DELETE', `/api/admin/users/${uid}/sessions`, { cookie: adminCookie });
  assert.equal(r.status, 200);
  assert.deepEqual(r.data, { ok: true });
  assert.equal(await sessionCount(db, uid), 0);
  assert.equal((await call(db, 'DELETE', '/api/admin/users/9999/sessions', { cookie: adminCookie })).status, 404);
  assert.equal((await call(db, 'GET', '/api/admin/users/9999/activity', { cookie: adminCookie })).status, 404);
  assert.equal((await call(db, 'POST', '/api/admin/users/9999/reset-password', { cookie: adminCookie })).status, 404);
});

test('session id must be 64 hex; unknown → 404; own session delete is allowed', async () => {
  const { db, adminCookie } = await setup();
  for (const id of ['abc', 'z'.repeat(64), 'a'.repeat(63), 'g'.repeat(64)]) {
    const r = await call(db, 'DELETE', `/api/admin/sessions/${id}`, { cookie: adminCookie });
    assert.equal(r.status, 400, id);
  }
  // حروف كبيرة: يوقفها الحارس (مسارات الواجهة بحروف صغيرة فقط).
  assert.equal((await call(db, 'DELETE', `/api/admin/sessions/${'A'.repeat(64)}`, { cookie: adminCookie })).status, 404);
  assert.equal((await call(db, 'DELETE', `/api/admin/sessions/${'a'.repeat(64)}`, { cookie: adminCookie })).status, 404);
  const own = await sha256Hex(adminCookie.split('=')[1]);
  const r = await call(db, 'DELETE', `/api/admin/sessions/${own}`, { cookie: adminCookie });
  assert.equal(r.status, 200);
  assert.equal(await readSession(db, adminCookie), null);
});

test('DELETE needs same origin and JSON content type', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  await sessionFor(db, uid);
  const a = await call(db, 'DELETE', `/api/admin/users/${uid}/sessions`, { cookie: adminCookie, origin: 'https://evil.com' });
  assert.equal(a.status, 403);
  const b = await call(db, 'DELETE', `/api/admin/users/${uid}/sessions`, { cookie: adminCookie, json: false });
  assert.equal(b.status, 403);
  assert.equal(await sessionCount(db, uid), 1);
});

test('unknown action → 404, wrong method → 405 (JSON)', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  const a = await call(db, 'GET', `/api/admin/users/${uid}/nope`, { cookie: adminCookie });
  assert.equal(a.status, 404);
  assert.equal(typeof a.data.error, 'string');
  const b = await call(db, 'GET', `/api/admin/users/${uid}/reset-password`, { cookie: adminCookie });
  assert.equal(b.status, 405);
  assert.equal(typeof b.data.error, 'string');
  const c = await call(db, 'POST', `/api/admin/users/${uid}/activity`, { cookie: adminCookie });
  assert.equal(c.status, 405);
  const d = await call(db, 'GET', `/api/admin/users/${uid}`, { cookie: adminCookie });
  assert.equal(d.status, 405);
  assert.equal(typeof d.data.error, 'string');
  const e = await call(db, 'DELETE', '/api/admin/users', { cookie: adminCookie });
  assert.equal(e.status, 405);
  const f = await call(db, 'GET', `/api/admin/sessions/${'a'.repeat(64)}`, { cookie: adminCookie });
  assert.equal(f.status, 405);
});

// ---- جولة الإصلاح ١ ----

test('case variants of /api/admin never reach handlers for an all non-admin', async () => {
  const { db } = await setup();
  const uid = await addUser(db, { packages: ['all'] });
  const cookie = await sessionFor(db, uid);
  const cases = [
    ['GET', '/API/admin/users'],
    ['POST', '/api/ADMIN/users', { ...NEW_USER, isAdmin: true }],
    ['PATCH', `/Api/admin/users/${uid}`, { isAdmin: true }],
    ['PATCH', `/api/admin/Users/${uid}`, { isAdmin: true }],
    ['GET', `/api/admin/users/${uid}/ACTIVITY`],
  ];
  for (const [m, p, body] of cases) {
    const r = await call(db, m, p, { cookie, body });
    assert.ok(r.status === 404 || r.status === 403, `${m} ${p} → ${r.status}`);
    assert.equal(Array.isArray(r.data), false);
  }
  assert.equal(await db.prepare('SELECT COUNT(*) AS n FROM users').first('n'), 2);
  assert.equal(await db.prepare('SELECT is_admin FROM users WHERE id = ?').bind(uid).first('is_admin'), 0);
});

test('uppercase API path → 404 JSON no-store, even for admin', async () => {
  const { db, adminCookie } = await setup();
  const r = await call(db, 'GET', '/API/admin/users', { cookie: adminCookie });
  assert.equal(r.status, 404);
  assert.deepEqual(r.data, { error: 'not_found' });
});

test('handlers called directly with a non-admin user → 403', async () => {
  const db = createTestDb();
  const uid = await addUser(db, { packages: ['all'] });
  const mk = (method, path, params, body) => ({
    request: new Request(ORIGIN + path, {
      method,
      headers: { Origin: ORIGIN, 'Content-Type': 'application/json' },
      body: body === undefined ? undefined : JSON.stringify(body),
    }),
    env: { DB: db },
    data: { user: { id: uid, isAdmin: false, packages: ['all'] } },
    params,
  });
  const calls = [
    usersApi.onRequestGet(mk('GET', '/api/admin/users', {})),
    usersApi.onRequestPost(mk('POST', '/api/admin/users', {}, NEW_USER)),
    userApi.onRequestPatch(mk('PATCH', `/api/admin/users/${uid}`, { id: String(uid) }, { isAdmin: true })),
    actionApi.onRequestGet(mk('GET', `/api/admin/users/${uid}/activity`, { id: String(uid), action: 'activity' })),
    actionApi.onRequestPost(mk('POST', `/api/admin/users/${uid}/reset-password`, { id: String(uid), action: 'reset-password' })),
    sessionApi.onRequestDelete(mk('DELETE', `/api/admin/sessions/${'a'.repeat(64)}`, { id: 'a'.repeat(64) })),
  ];
  for (const res of await Promise.all(calls)) {
    assert.equal(res.status, 403);
    assert.deepEqual(await res.json(), { error: 'forbidden' });
  }
  // isAdmin غير true حرفيًّا لا يكفي.
  const c = mk('GET', '/api/admin/users', {});
  c.data.user.isAdmin = 1;
  assert.equal((await usersApi.onRequestGet(c)).status, 403);
  assert.equal(await db.prepare('SELECT COUNT(*) AS n FROM users').first('n'), 1);
});

async function rawGuard(db, path, cookie, handler) {
  const request = new Request(ORIGIN + path, { headers: { Cookie: cookie, Accept: 'application/json' } });
  const context = { request, env: { DB: db }, data: {}, params: {}, waitUntil: () => {} };
  context.next = () => handler(context);
  return guard(context);
}

test('guard keeps API JSON no-store: /api/me and /api/admin/users', async () => {
  const { db, adminCookie } = await setup();
  const a = await rawGuard(db, '/api/admin/users', adminCookie, usersApi.onRequestGet);
  assert.equal(a.status, 200);
  assert.equal(a.headers.get('Cache-Control'), 'private, no-store');
  assert.match(a.headers.get('Vary'), /Cookie/);
  const m = await rawGuard(db, '/api/me', adminCookie, meApi);
  assert.equal(m.status, 200);
  assert.equal(m.headers.get('Cache-Control'), 'private, no-store');
  assert.match(m.headers.get('Vary'), /Cookie/);
});

test('last active admin: demotion → 409 last_admin, atomic in UPDATE', async () => {
  const db = createTestDb();
  const onlyAdmin = await addUser(db, { email: 'boss@x.com', packages: ['all'], isAdmin: true });
  // مدير آخر موقوف، وآخر منتهٍ: لا يُحسبان.
  await addUser(db, { email: 'off@x.com', packages: ['all'], isAdmin: true, disabled: true });
  await addUser(db, { email: 'old@x.com', packages: ['all'], isAdmin: true, expiresAt: PAST });
  // الطالب مدير لم يَعُد في القاعدة (سباق): الدالّة تُستدعى مباشرةً.
  const mk = (body) => ({
    request: new Request(ORIGIN + `/api/admin/users/${onlyAdmin}`, {
      method: 'PATCH', headers: { Origin: ORIGIN, 'Content-Type': 'application/json' }, body: JSON.stringify(body),
    }),
    env: { DB: db },
    data: { user: { id: 99999, isAdmin: true } },
    params: { id: String(onlyAdmin) },
  });
  for (const body of [{ isAdmin: false }, { disabled: true }, { expiresAt: PAST }, { disabled: true, name: 'x' }]) {
    const r = await userApi.onRequestPatch(mk(body));
    assert.equal(r.status, 409, JSON.stringify(body));
    assert.deepEqual(await r.json(), { error: 'last_admin' });
  }
  const row = await db.prepare('SELECT name,is_admin,disabled,expires_at FROM users WHERE id = ?').bind(onlyAdmin).first();
  assert.deepEqual(row, { name: 'قطر', is_admin: 1, disabled: 0, expires_at: null });
  // تعديل لا ينزع الإدارة يمرّ.
  assert.equal((await userApi.onRequestPatch(mk({ name: 'الرئيسة' }))).status, 200);
});

test('demoting one of two active admins is allowed', async () => {
  const { db, adminCookie } = await setup();
  const other = await addUser(db, { email: 'b@x.com', packages: ['all'], isAdmin: true });
  const r = await call(db, 'PATCH', `/api/admin/users/${other}`, { cookie: adminCookie, body: { isAdmin: false } });
  assert.equal(r.status, 200);
  assert.equal(r.data.user.isAdmin, false);
  // والحساب العاديّ يُوقف مع وجود مدير واحد فقط (المديرة الحاليّة).
  const t = await addUser(db, { email: 't@x.com' });
  assert.equal((await call(db, 'PATCH', `/api/admin/users/${t}`, { cookie: adminCookie, body: { disabled: true } })).status, 200);
});

test('expiresAt must be null or milliseconds (> 1e12)', async () => {
  const { db, adminCookie } = await setup();
  const uid = await addUser(db);
  for (const expiresAt of [0, 1000, 1735689600, 1e12, -5]) {
    const a = await call(db, 'POST', '/api/admin/users', { cookie: adminCookie, body: { ...NEW_USER, expiresAt } });
    assert.equal(a.status, 400, `POST ${expiresAt}`);
    const b = await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, body: { expiresAt } });
    assert.equal(b.status, 400, `PATCH ${expiresAt}`);
  }
  assert.equal((await call(db, 'PATCH', `/api/admin/users/${uid}`, { cookie: adminCookie, body: { expiresAt: 1e12 + 1 } })).status, 200);
});
