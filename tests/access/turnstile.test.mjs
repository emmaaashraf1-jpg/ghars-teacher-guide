// Round 4: Turnstile على /api/login. يُتحقّق منه أوّلًا (قبل الحدّ وقبل أيّ قراءة/كتابة D1)
// حين يكون TURNSTILE_SECRET مضبوطًا، ويُتجاوز حين لا يكون (محلّيًّا والاختبارات).
import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import { hashPassword } from '../../server/crypto.js';
import { verifyTurnstile, SITEVERIFY_URL } from '../../server/turnstile.js';
import { onRequestPost as login } from '../../functions/api/login.js';

const ORIGIN = 'https://site.test';
const PW = 'correct-horse-9';
const SECRET = 'test-secret-not-real';
let HASH;

async function addUser(db) {
  HASH ??= await hashPassword(PW);
  await db.prepare('INSERT INTO users (email,name,password_hash,packages,is_admin,disabled,expires_at,created_at) VALUES (?,?,?,?,0,0,NULL,?)')
    .bind('ali@x.com', 'علي', HASH, '["ln"]', Date.now()).run();
}
function req(body, ip = '9.9.9.9') {
  return new Request(ORIGIN + '/api/login', {
    method: 'POST',
    headers: { Origin: ORIGIN, 'Content-Type': 'application/json', 'CF-Connecting-IP': ip },
    body: JSON.stringify(body),
  });
}
const rows = async (db) => (await db.prepare('SELECT COUNT(*) AS n FROM login_log').first()).n;

// fetch وهميّ يسجّل الطلبات ويعيد ما يُعطى.
function mockFetch(reply) {
  const calls = [];
  const f = async (url, init) => {
    calls.push({ url: String(url), init, form: new URLSearchParams(init.body) });
    if (typeof reply === 'function') return reply(url, init);
    return new Response(JSON.stringify(reply), { status: 200, headers: { 'Content-Type': 'application/json' } });
  };
  f.calls = calls;
  return f;
}
async function withFetch(f, fn) {
  const real = globalThis.fetch;
  globalThis.fetch = f;
  try { return await fn(); } finally { globalThis.fetch = real; }
}
const GOOD = { success: true, action: 'login', hostname: 'site.test' };
const callWith = (db, body, ip) => login({ request: req(body, ip), env: { DB: db, TURNSTILE_SECRET: SECRET } });

test('verifyTurnstile posts secret, response, remoteip, idempotency_key form-encoded with a timeout', async () => {
  const f = mockFetch(GOOD);
  const r = await verifyTurnstile('tok', { secret: SECRET, ip: '1.2.3.4', hostname: 'site.test', fetchImpl: f });
  assert.equal(r, 'ok');
  assert.equal(f.calls.length, 1);
  const c = f.calls[0];
  assert.equal(c.url, SITEVERIFY_URL);
  assert.equal(SITEVERIFY_URL, 'https://challenges.cloudflare.com/turnstile/v0/siteverify');
  assert.equal(c.init.method, 'POST');
  assert.equal(c.form.get('secret'), SECRET);
  assert.equal(c.form.get('response'), 'tok');
  assert.equal(c.form.get('remoteip'), '1.2.3.4');
  assert.match(c.form.get('idempotency_key'), /^[0-9a-f-]{36}$/);
  assert.ok(c.init.signal, 'has an abort signal');
});

test('verifyTurnstile: only success + action login + matching hostname is ok', async () => {
  const cases = [
    [{ success: false, action: 'login', hostname: 'site.test' }, 'captcha'],
    [{ success: true, action: 'other', hostname: 'site.test' }, 'captcha'],
    [{ success: true, hostname: 'site.test' }, 'captcha'],
    [{ success: true, action: 'login', hostname: 'evil.test' }, 'captcha'],
    [{ success: 'true', action: 'login', hostname: 'site.test' }, 'captcha'],
    [GOOD, 'ok'],
  ];
  for (const [reply, want] of cases) {
    assert.equal(await verifyTurnstile('t', { secret: SECRET, ip: null, hostname: 'site.test', fetchImpl: mockFetch(reply) }), want, JSON.stringify(reply));
  }
});

test('verifyTurnstile: network error, abort/timeout, non-200 and bad JSON → unavailable', async () => {
  const opts = (fetchImpl) => ({ secret: SECRET, ip: '1.1.1.1', hostname: 'site.test', fetchImpl });
  assert.equal(await verifyTurnstile('t', opts(async () => { throw new TypeError('network'); })), 'unavailable');
  assert.equal(await verifyTurnstile('t', opts(async () => { throw new DOMException('timed out', 'TimeoutError'); })), 'unavailable');
  assert.equal(await verifyTurnstile('t', opts(async () => new Response('x', { status: 500 }))), 'unavailable');
  assert.equal(await verifyTurnstile('t', opts(async () => new Response('not json', { status: 200 }))), 'unavailable');
});

test('login with secret: valid token → logs in; token sent to siteverify', async () => {
  const db = createTestDb();
  await addUser(db);
  const f = mockFetch(GOOD);
  const res = await withFetch(f, () => callWith(db, { email: 'ali@x.com', password: PW, turnstile: 'tok-1' }));
  assert.equal(res.status, 200);
  assert.equal(f.calls.length, 1);
  assert.equal(f.calls[0].form.get('response'), 'tok-1');
  assert.equal(f.calls[0].form.get('remoteip'), '9.9.9.9');
});

test('login with secret: missing / non-string / too long token → 403 captcha, no fetch, no D1 write', async () => {
  const db = createTestDb();
  await addUser(db);
  const f = mockFetch(GOOD);
  for (const t of [undefined, 5, '', 'x'.repeat(2049)]) {
    const res = await withFetch(f, () => callWith(db, { email: 'ali@x.com', password: PW, turnstile: t }));
    assert.equal(res.status, 403, String(t).slice(0, 10));
    assert.deepEqual(await res.json(), { ok: false, error: 'captcha' });
  }
  assert.equal(f.calls.length, 0);
  assert.equal(await rows(db), 0);
});

test('login with secret: rejected token → 403 captcha, no D1 write, password never checked', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await withFetch(mockFetch({ success: false }), () => callWith(db, { email: 'ali@x.com', password: PW, turnstile: 'bad' }));
  assert.equal(res.status, 403);
  assert.deepEqual(await res.json(), { ok: false, error: 'captcha' });
  assert.equal(res.headers.get('Set-Cookie'), null);
  assert.equal(await rows(db), 0);
});

test('login with secret: siteverify down → 503 captcha_unavailable, no D1 write; secret never in the body', async () => {
  const db = createTestDb();
  await addUser(db);
  const res = await withFetch(async () => { throw new TypeError('down'); }, () => callWith(db, { email: 'ali@x.com', password: PW, turnstile: 't' }));
  assert.equal(res.status, 503);
  const text = await res.text();
  assert.deepEqual(JSON.parse(text), { ok: false, error: 'captcha_unavailable' });
  assert.ok(!text.includes(SECRET));
  assert.equal(await rows(db), 0);
});

test('login with secret: captcha is checked before the rate limit (a limited IP with a bad token gets captcha)', async () => {
  const db = createTestDb();
  await addUser(db);
  for (let i = 0; i < 10; i++) {
    await db.prepare("INSERT INTO login_log (at,email,result,ip) VALUES (?,?,'bad',?)").bind(Date.now(), 'ali@x.com', '5.5.5.5').run();
  }
  const bad = await withFetch(mockFetch({ success: false }), () => callWith(db, { email: 'ali@x.com', password: PW, turnstile: 't' }, '5.5.5.5'));
  assert.equal(bad.status, 403);
  assert.equal((await bad.json()).error, 'captcha');
  const good = await withFetch(mockFetch(GOOD), () => callWith(db, { email: 'ali@x.com', password: PW, turnstile: 't' }, '5.5.5.5'));
  assert.equal(good.status, 429);
});

test('login without secret: no token needed and siteverify is never called', async () => {
  const db = createTestDb();
  await addUser(db);
  const f = mockFetch(GOOD);
  const res = await withFetch(f, () => login({ request: req({ email: 'ali@x.com', password: PW }), env: { DB: db } }));
  assert.equal(res.status, 200);
  assert.equal(f.calls.length, 0);
});
