import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import {
  deviceLabel, logLogin, isLimited, logPageView, purgeOld, shareAlert, ipKey,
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

test('bad attempts on one email spread over many IPs do not lock the email (under the ceiling)', async () => {
  const db = createTestDb();
  for (let i = 0; i < 49; i++) await fail(db, { at: NOW - i * 1000, ip: `9.9.${i >> 8}.${i & 255}` });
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

// ---- Round 2: IPv6 بمفتاح /64، وسقف لكلّ بريد عبر كلّ المصادر ----
test('ipKey: IPv4 unchanged, IPv6 → /64 prefix, "::" expanded, mapped IPv4 → IPv4', () => {
  assert.equal(ipKey('1.2.3.4'), '1.2.3.4');
  assert.equal(ipKey(null), null);
  assert.equal(ipKey(''), null);
  assert.equal(ipKey('2001:db8:1:2:aaaa:bbbb:cccc:dddd'), '2001:db8:1:2::/64');
  assert.equal(ipKey('2001:0DB8:0001:0002:0:0:0:1'), '2001:db8:1:2::/64');
  assert.equal(ipKey('2001:db8::1'), '2001:db8:0:0::/64');
  assert.equal(ipKey('2001:db8:1::'), '2001:db8:1:0::/64');
  assert.equal(ipKey('::1'), '0:0:0:0::/64');
  assert.equal(ipKey('2001:db8:1:2::5'), ipKey('2001:db8:1:2:ffff:ffff:ffff:ffff'));
  assert.notEqual(ipKey('2001:db8:1:2::5'), ipKey('2001:db8:1:3::5'));
  assert.equal(ipKey('::ffff:1.2.3.4'), '1.2.3.4');
  assert.equal(ipKey('::FFFF:1.2.3.4'), '1.2.3.4');
  assert.equal(ipKey('::ffff:0102:0304'), '1.2.3.4');
});

test('two IPv6 addresses in the same /64 share the pair lock; another /64 does not', async () => {
  const db = createTestDb();
  for (let i = 0; i < 10; i++) await fail(db, { ip: `2001:db8:1:2::${(i + 1).toString(16)}` });
  assert.equal(await isLimited(db, 'a@x.com', '2001:db8:1:2:dead:beef:0:1', NOW), true);
  assert.equal(await isLimited(db, 'a@x.com', '2001:db8:1:3::1', NOW), false);
});

test('per-IP lock across emails uses the /64 key', async () => {
  const db = createTestDb();
  for (let i = 0; i < 30; i++) await fail(db, { email: `u${i}@x.com`, ip: `2001:db8:5:6:${i.toString(16)}::1` });
  assert.equal(await isLimited(db, 'new@x.com', '2001:db8:5:6::99', NOW), true);
  assert.equal(await isLimited(db, 'new@x.com', '2001:db8:5:7::99', NOW), false);
});

test('mapped IPv4 and plain IPv4 share a lock', async () => {
  const db = createTestDb();
  for (let i = 0; i < 10; i++) await fail(db, { ip: '::ffff:5.6.7.8' });
  assert.equal(await isLimited(db, 'a@x.com', '5.6.7.8', NOW), true);
  const row = await db.prepare('SELECT ip FROM login_log LIMIT 1').first();
  assert.equal(row.ip, '5.6.7.8');
});

test('per-email ceiling: 50 bad from 50 sources → limited from anywhere; 49 → not', async () => {
  const db = createTestDb();
  for (let i = 0; i < 49; i++) await fail(db, { at: NOW - i * 1000, ip: `10.0.${i}.1` });
  assert.equal(await isLimited(db, 'a@x.com', '8.8.8.8', NOW), false);
  await fail(db, { ip: '10.9.9.9' });
  assert.equal(await isLimited(db, 'a@x.com', '8.8.8.8', NOW), true);
  assert.equal(await isLimited(db, ' A@X.com', '2001:db8::1', NOW), true);
  assert.equal(await isLimited(db, 'b@x.com', '8.8.8.8', NOW), false);
  assert.equal(await isLimited(db, 'a@x.com', '8.8.8.8', NOW + 15 * MIN + 10_000), false);
});

// ---- Round 3: سقف البريد لا يقفل جهازًا دخل بهذا البريد من قبل (نفس ipKey، خلال ٩٠ يومًا) ----
async function overCeiling(db) {
  for (let i = 0; i < 50; i++) await fail(db, { at: NOW - i * 1000, ip: `10.0.${i}.1` });
}

test('ceiling exemption: prior ok for this email from the same IP → not limited', async () => {
  const db = createTestDb();
  await overCeiling(db);
  await fail(db, { result: 'ok', ip: '8.8.8.8', at: NOW - 80 * D });
  assert.equal(await isLimited(db, 'a@x.com', '8.8.8.8', NOW), false);
  assert.equal(await isLimited(db, ' A@X.com', '8.8.8.8', NOW), false);
});

test('ceiling exemption: IP with no prior success → limited; old (>90d) success or other email does not count', async () => {
  const db = createTestDb();
  await overCeiling(db);
  await fail(db, { result: 'ok', ip: '7.7.7.7', at: NOW - 91 * D });
  await fail(db, { result: 'ok', ip: '6.6.6.6', email: 'b@x.com' });
  for (const ip of ['9.9.9.9', '7.7.7.7', '6.6.6.6']) assert.equal(await isLimited(db, 'a@x.com', ip, NOW), true, ip);
});

test('ceiling exemption is per /64: same /64 exempt, different /64 not', async () => {
  const db = createTestDb();
  await overCeiling(db);
  await fail(db, { result: 'ok', ip: '2001:db8:1:2::10' });
  assert.equal(await isLimited(db, 'a@x.com', '2001:db8:1:2:abcd::1', NOW), false);
  assert.equal(await isLimited(db, 'a@x.com', '2001:db8:1:3::10', NOW), true);
});

test('ceiling exemption does not lift the pair or per-IP locks', async () => {
  const db = createTestDb();
  await fail(db, { result: 'ok', ip: '8.8.8.8', at: NOW - D });
  for (let i = 0; i < 10; i++) await fail(db, { ip: '8.8.8.8' });
  assert.equal(await isLimited(db, 'a@x.com', '8.8.8.8', NOW), true);
  const db2 = createTestDb();
  await fail(db2, { result: 'ok', ip: '8.8.8.8', at: NOW - D });
  for (let i = 0; i < 30; i++) await fail(db2, { email: `s${i}@x.com`, ip: '8.8.8.8' });
  assert.equal(await isLimited(db2, 'a@x.com', '8.8.8.8', NOW), true);
});

test('exemption lookup uses an index on (email, ip, at) for ok rows', () => {
  const db = createTestDb();
  const plan = db.sqlite.prepare("EXPLAIN QUERY PLAN SELECT 1 FROM login_log WHERE email = ? AND ip = ? AND result = 'ok' AND at > ? LIMIT 1")
    .all('a', 'b', 1).map((r) => r.detail).join(' | ');
  assert.match(plan, /idx_login_log_ok_email_ip_at/);
});
