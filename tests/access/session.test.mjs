import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import { sha256Hex } from '../../server/crypto.js';
import {
  SESSION_COOKIE, SESSION_MS, normalizeEmail, createSession, readSession,
  touchSession, destroySession, destroyUserSessions, clearCookie,
  LEGACY_COOKIE, clearLegacyCookie,
} from '../../server/session.js';

const NOW = 1_800_000_000_000;
const META = { ip: '1.2.3.4', country: 'SA', city: 'Riyadh', device: 'Chrome' };

async function addUser(db, o = {}) {
  const r = await db.prepare(
    'INSERT INTO users (email,name,password_hash,packages,is_admin,disabled,expires_at,created_at) VALUES (?,?,?,?,?,?,?,?)'
  ).bind(o.email ?? 'a@x.com', o.name ?? 'أ', 'h', JSON.stringify(o.packages ?? ['platform', 'ln']),
    o.isAdmin ? 1 : 0, o.disabled ? 1 : 0, o.expiresAt ?? null, NOW).run();
  return r.meta.last_row_id;
}
const cookieHeader = (setCookie) => setCookie.split(';')[0];

test('create then read returns user with parsed packages', async () => {
  const db = createTestDb();
  const uid = await addUser(db, { isAdmin: true });
  const { cookie } = await createSession(db, uid, META, NOW);
  const s = await readSession(db, cookieHeader(cookie), NOW + 1000);
  assert.equal(s.user.id, uid);
  assert.equal(s.user.email, 'a@x.com');
  assert.deepEqual(s.user.packages, ['platform', 'ln']);
  assert.equal(s.user.isAdmin, true);
  assert.equal(s.touch, false);
  assert.ok(s.sessionId);
});

test('cookie attributes exact', async () => {
  const db = createTestDb();
  const uid = await addUser(db);
  const { cookie } = await createSession(db, uid, META, NOW);
  assert.ok(cookie.startsWith(SESSION_COOKIE + '='));
  for (const a of ['HttpOnly', 'Secure', 'SameSite=Lax', 'Path=/', 'Max-Age=1209600']) {
    assert.ok(cookie.includes(a), a);
  }
  assert.equal(SESSION_MS, 1209600000);
  // L5: بادئة __Host- تشترط Secure وPath=/ وبلا Domain.
  assert.equal(SESSION_COOKIE, '__Host-gh_sess');
  assert.ok(cookie.startsWith('__Host-gh_sess='));
  assert.doesNotMatch(cookie, /domain=/i);
});

test('legacy gh_sess cookie is still read, __Host- wins when both are sent', async () => {
  const db = createTestDb();
  const a = await addUser(db, { email: 'a@x.com' });
  const b = await addUser(db, { email: 'b@x.com' });
  const ta = cookieHeader((await createSession(db, a, META, NOW)).cookie).split('=')[1];
  const tb = cookieHeader((await createSession(db, b, META, NOW)).cookie).split('=')[1];
  assert.equal(LEGACY_COOKIE, 'gh_sess');
  assert.equal((await readSession(db, `gh_sess=${ta}`, NOW)).user.email, 'a@x.com');
  assert.equal((await readSession(db, `gh_sess=${ta}; __Host-gh_sess=${tb}`, NOW)).user.email, 'b@x.com');
  assert.equal((await readSession(db, `__Host-gh_sess=${tb}; gh_sess=${ta}`, NOW)).user.email, 'b@x.com');
  await destroySession(db, `gh_sess=${ta}`);
  assert.equal(await readSession(db, `gh_sess=${ta}`, NOW), null);
});

test('stored id is hash not raw token', async () => {
  const db = createTestDb();
  const uid = await addUser(db);
  const { cookie } = await createSession(db, uid, META, NOW);
  const raw = cookieHeader(cookie).split('=')[1];
  const row = await db.prepare('SELECT id FROM sessions').first();
  assert.notEqual(row.id, raw);
  assert.equal(row.id, await sha256Hex(raw));
});

test('expired session → null', async () => {
  const db = createTestDb();
  const uid = await addUser(db);
  const { cookie } = await createSession(db, uid, META, NOW);
  assert.equal(await readSession(db, cookieHeader(cookie), NOW + SESSION_MS), null);
  assert.ok(await readSession(db, cookieHeader(cookie), NOW + SESSION_MS - 1));
});

test('disabled user → null', async () => {
  const db = createTestDb();
  const uid = await addUser(db, { disabled: true });
  const { cookie } = await createSession(db, uid, META, NOW);
  assert.equal(await readSession(db, cookieHeader(cookie), NOW), null);
});

test('account expires_at in past → null', async () => {
  const db = createTestDb();
  const uid = await addUser(db, { expiresAt: NOW - 1 });
  const { cookie } = await createSession(db, uid, META, NOW);
  assert.equal(await readSession(db, cookieHeader(cookie), NOW), null);
  const uid2 = await addUser(db, { email: 'b@x.com', expiresAt: NOW + 10000 });
  const c2 = await createSession(db, uid2, META, NOW);
  assert.ok(await readSession(db, cookieHeader(c2.cookie), NOW));
});

test('touch flag and touchSession', async () => {
  const db = createTestDb();
  const uid = await addUser(db);
  const { cookie } = await createSession(db, uid, META, NOW);
  const later = NOW + 5 * 60 * 1000 + 1;
  const s = await readSession(db, cookieHeader(cookie), later);
  assert.equal(s.touch, true);
  await touchSession(db, s.sessionId, later);
  const s2 = await readSession(db, cookieHeader(cookie), later + 1000);
  assert.equal(s2.touch, false);
});

test('destroySession removes one', async () => {
  const db = createTestDb();
  const uid = await addUser(db);
  const { cookie } = await createSession(db, uid, META, NOW);
  await destroySession(db, 'x=1; ' + cookieHeader(cookie));
  assert.equal(await readSession(db, cookieHeader(cookie), NOW), null);
});

test('destroyUserSessions logs out all devices', async () => {
  const db = createTestDb();
  const uid = await addUser(db);
  const a = await createSession(db, uid, META, NOW);
  const b = await createSession(db, uid, META, NOW);
  await destroyUserSessions(db, uid);
  assert.equal(await readSession(db, cookieHeader(a.cookie), NOW), null);
  assert.equal(await readSession(db, cookieHeader(b.cookie), NOW), null);
});

test('garbage cookie → null', async () => {
  const db = createTestDb();
  assert.equal(await readSession(db, null, NOW), null);
  assert.equal(await readSession(db, '', NOW), null);
  assert.equal(await readSession(db, 'gh_sess=nope', NOW), null);
  assert.equal(await readSession(db, 'other=1', NOW), null);
});

test('clearCookie expires it', () => {
  const c = clearCookie();
  assert.ok(c.startsWith('__Host-gh_sess=;'));
  assert.ok(c.includes('Max-Age=0'));
  const l = clearLegacyCookie();
  assert.ok(l.startsWith('gh_sess=;'));
  assert.ok(l.includes('Max-Age=0'));
});

test('normalizeEmail', () => {
  assert.equal(normalizeEmail(' Ali@X.com '), 'ali@x.com');
});
