import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import {
  deviceLabel, logLogin, isLimited, logPageView, purgeOld, shareAlert,
} from '../../server/log.js';

const NOW = 1_800_000_000_000;
const MIN = 60_000, H = 3_600_000, D = 24 * H;

test('deviceLabel on real UA strings', () => {
  assert.equal(deviceLabel('Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1'), 'iPhone · Safari');
  assert.equal(deviceLabel('Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36'), 'Android · Chrome');
  assert.equal(deviceLabel('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.0.0'), 'Windows · Edge');
  assert.equal(deviceLabel('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15'), 'Mac · Safari');
  assert.equal(deviceLabel('Mozilla/5.0 (iPad; CPU OS 17_4 like Mac OS X) AppleWebKit/605.1.15 Version/17.4 Mobile/15E148 Safari/604.1'), 'iPad · Safari');
  assert.equal(deviceLabel('Mozilla/5.0 (X11; Linux x86_64; rv:125.0) Gecko/20100101 Firefox/125.0'), 'Linux · Firefox');
  assert.equal(deviceLabel(''), 'جهاز آخر · متصفّح آخر');
  assert.equal(deviceLabel(undefined), 'جهاز آخر · متصفّح آخر');
});

const fail = (db, o) => logLogin(db, { at: NOW, userId: null, email: 'a@x.com', result: 'bad', ip: '1.1.1.1', country: 'SA', city: 'R', device: 'd', ...o });

// M2: القفل على الزوج (البريد، IP) بعد ١٠ فاشلة، وعلى IP عبر كلّ البُرُد بعد ٣٠.
test('isLimited by (email, ip) pair: true at 10, false at 9, false after 15 min', async () => {
  const db = createTestDb();
  for (let i = 0; i < 9; i++) await fail(db, { at: NOW - i * 1000 });
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW), false);
  await fail(db, {});
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW), true);
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW + 15 * MIN + 10_000), false);
});

test('pair lock does not lock the same email from another IP, nor another email from that IP', async () => {
  const db = createTestDb();
  for (let i = 0; i < 10; i++) await fail(db, { at: NOW - i * 1000 });
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW), true);
  assert.equal(await isLimited(db, 'a@x.com', '8.8.8.8', NOW), false);
  assert.equal(await isLimited(db, 'b@x.com', '1.1.1.1', NOW), false);
});

test('bad attempts on one email spread over many IPs do not lock the email', async () => {
  const db = createTestDb();
  for (let i = 0; i < 50; i++) await fail(db, { at: NOW - i * 1000, ip: `9.9.${i >> 8}.${i & 255}` });
  assert.equal(await isLimited(db, 'a@x.com', '8.8.8.8', NOW), false);
});

test('isLimited by ip across all emails: true at 30, false at 29, false after 15 min', async () => {
  const db = createTestDb();
  for (let i = 0; i < 29; i++) await fail(db, { email: `u${i}@x.com`, at: NOW - i * 1000 });
  assert.equal(await isLimited(db, 'new@x.com', '1.1.1.1', NOW), false);
  await fail(db, { email: 'u29@x.com' });
  assert.equal(await isLimited(db, 'new@x.com', '1.1.1.1', NOW), true);
  assert.equal(await isLimited(db, 'new@x.com', '1.1.1.1', NOW + 15 * MIN + 10_000), false);
  assert.equal(await isLimited(db, 'new@x.com', '2.2.2.2', NOW), false);
});

test('inactive results count like bad', async () => {
  const db = createTestDb();
  for (let i = 0; i < 10; i++) await fail(db, { result: 'inactive', at: NOW - i * 1000 });
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW), true);
});

test('limited rows do not count nor extend the lock', async () => {
  const db = createTestDb();
  for (let i = 0; i < 10; i++) await fail(db, { at: NOW - i * 1000 });
  for (let i = 1; i <= 40; i++) await fail(db, { result: 'limited', at: NOW + i * MIN });
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW + MIN), true);
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW + 15 * MIN + 10_000), false);
  const only = createTestDb();
  for (let i = 0; i < 40; i++) await fail(only, { result: 'limited' });
  assert.equal(await isLimited(only, 'a@x.com', '1.1.1.1', NOW), false);
});

test('email is normalized on log and on lookup', async () => {
  const db = createTestDb();
  for (let i = 0; i < 10; i++) await fail(db, { email: '  A@X.com ' });
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW), true);
  assert.equal(await isLimited(db, ' A@x.COM', '1.1.1.1', NOW), true);
});

test('isLimited ignores ok rows', async () => {
  const db = createTestDb();
  for (let i = 0; i < 12; i++) await fail(db, { result: 'ok' });
  assert.equal(await isLimited(db, 'a@x.com', '1.1.1.1', NOW), false);
});

test('purgeOld keeps 89-day row and deletes 91-day row', async () => {
  const db = createTestDb();
  await fail(db, { at: NOW - 89 * D, email: 'keep@x.com' });
  await fail(db, { at: NOW - 91 * D, email: 'drop@x.com' });
  await logPageView(db, 1, '/a.html', NOW - 89 * D);
  await logPageView(db, 1, '/b.html', NOW - 91 * D);
  await db.prepare('INSERT INTO users (email,name,password_hash,created_at) VALUES (?,?,?,?)').bind('u@x.com', 'u', 'h', NOW).run();
  await db.prepare('INSERT INTO sessions (id,user_id,created_at,expires_at,last_seen_at) VALUES (?,?,?,?,?)').bind('old', 1, NOW - D, NOW - 1, NOW - D).run();
  await db.prepare('INSERT INTO sessions (id,user_id,created_at,expires_at,last_seen_at) VALUES (?,?,?,?,?)').bind('live', 1, NOW - D, NOW + D, NOW - D).run();
  await purgeOld(db, NOW);
  const logs = (await db.prepare('SELECT email FROM login_log').all()).results.map(r => r.email);
  assert.deepEqual(logs, ['keep@x.com']);
  const pv = (await db.prepare('SELECT path FROM page_views').all()).results.map(r => r.path);
  assert.deepEqual(pv, ['/a.html']);
  const ss = (await db.prepare('SELECT id FROM sessions').all()).results.map(r => r.id);
  assert.deepEqual(ss, ['live']);
});

test('shareAlert: 4 devices true, 2 countries true, 3 devices same country false', async () => {
  const ok = (db, o) => logLogin(db, { at: NOW - H, userId: 5, email: 'a@x.com', result: 'ok', ip: '1.1.1.1', country: 'SA', city: 'R', device: 'd1', ...o });
  let db = createTestDb();
  for (const d of ['d1', 'd2', 'd3', 'd4']) await ok(db, { device: d });
  assert.equal(await shareAlert(db, 5, NOW), true);
  db = createTestDb();
  await ok(db, { country: 'SA' }); await ok(db, { country: 'TR' });
  assert.equal(await shareAlert(db, 5, NOW), true);
  db = createTestDb();
  for (const d of ['d1', 'd2', 'd3']) await ok(db, { device: d });
  assert.equal(await shareAlert(db, 5, NOW), false);
  // outside 24h window or failed logins do not count
  db = createTestDb();
  for (const d of ['d1', 'd2', 'd3']) await ok(db, { device: d });
  await ok(db, { device: 'd4', at: NOW - 25 * H });
  await ok(db, { device: 'd5', result: 'bad' });
  assert.equal(await shareAlert(db, 5, NOW), false);
});

test('purgeOld is bounded: one call deletes at most PURGE_LIMIT rows per table', async () => {
  const { PURGE_LIMIT } = await import('../../server/log.js');
  const db = createTestDb();
  for (let i = 0; i < PURGE_LIMIT + 100; i++) await logPageView(db, 1, '/old.html', NOW - 100 * D);
  await logPageView(db, 1, '/new.html', NOW);
  await purgeOld(db, NOW);
  const n = async () => (await db.prepare('SELECT COUNT(*) AS n FROM page_views').first()).n;
  assert.equal(await n(), 101);
  await purgeOld(db, NOW);
  assert.equal(await n(), 1);
});

test('purge statements use the purge indexes (no full-table scan)', async () => {
  const db = createTestDb();
  const plan = (sql) => db.sqlite.prepare('EXPLAIN QUERY PLAN ' + sql).all(1).map((r) => r.detail).join(' | ');
  assert.match(plan('SELECT rowid FROM page_views WHERE at < ? LIMIT 500'), /idx_page_views_at/);
  assert.match(plan('SELECT rowid FROM login_log WHERE at < ? LIMIT 500'), /idx_login_log_at/);
  assert.match(plan('SELECT rowid FROM sessions WHERE expires_at < ? LIMIT 500'), /idx_sessions_expires/);
});
