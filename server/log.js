// Login / page-view logging, rate limiting, sharing alerts, purge.
import { normalizeEmail } from './session.js';

const WINDOW_MS = 15 * 60 * 1000;
const LIMIT = 10;
const RETAIN_MS = 90 * 24 * 3600 * 1000;
const SHARE_MS = 24 * 3600 * 1000;

export function deviceLabel(ua) {
  const s = typeof ua === 'string' ? ua : '';
  let os = 'جهاز آخر';
  if (/iPhone/i.test(s)) os = 'iPhone';
  else if (/iPad/i.test(s)) os = 'iPad';
  else if (/Android/i.test(s)) os = 'Android';
  else if (/Windows/i.test(s)) os = 'Windows';
  else if (/Macintosh|Mac OS X/i.test(s)) os = 'Mac';
  else if (/Linux|X11/i.test(s)) os = 'Linux';
  let br = 'متصفّح آخر';
  if (/Edg(e|A|iOS)?\//i.test(s)) br = 'Edge';
  else if (/Firefox|FxiOS/i.test(s)) br = 'Firefox';
  else if (/Chrome|CriOS/i.test(s)) br = 'Chrome';
  else if (/Safari/i.test(s)) br = 'Safari';
  return `${os} · ${br}`;
}

export async function logLogin(db, e) {
  await db.prepare(
    'INSERT INTO login_log (at,user_id,email,result,ip,country,city,device) VALUES (?,?,?,?,?,?,?,?)'
  ).bind(e.at, e.userId ?? null, normalizeEmail(e.email ?? ''), e.result, e.ip ?? null, e.country ?? null, e.city ?? null, e.device ?? null).run();
}

// Only real failures ('bad') count: blocked ('limited') attempts are logged but must
// not extend the lock, or anyone could lock a teacher out indefinitely.
export async function isLimited(db, email, ip, now) {
  const since = now - WINDOW_MS;
  const e = normalizeEmail(email ?? '');
  const byEmail = await db.prepare(
    "SELECT COUNT(*) AS n FROM login_log WHERE email = ? AND at > ? AND result = 'bad'"
  ).bind(e, since).first('n');
  if (byEmail >= LIMIT) return true;
  if (!ip) return false;
  const byIp = await db.prepare(
    "SELECT COUNT(*) AS n FROM login_log WHERE ip = ? AND at > ? AND result = 'bad'"
  ).bind(ip, since).first('n');
  return byIp >= LIMIT;
}

export async function logPageView(db, userId, path, now) {
  await db.prepare('INSERT INTO page_views (at,user_id,path) VALUES (?,?,?)').bind(now, userId ?? null, path).run();
}

// يُستدعى بعد الدخول الناجح وحده (في waitUntil). كلّ حذف محدود بـPURGE_LIMIT صفًّا،
// ويمشي على فهارس 0002_purge_indexes، فلا يمسح جدولًا كاملًا ولا يحذف بلا حدّ.
export const PURGE_LIMIT = 500;
const bounded = (table, col) =>
  `DELETE FROM ${table} WHERE rowid IN (SELECT rowid FROM ${table} WHERE ${col} < ? LIMIT ${PURGE_LIMIT})`;

export async function purgeOld(db, now) {
  const cut = now - RETAIN_MS;
  await db.batch([
    db.prepare(bounded('login_log', 'at')).bind(cut),
    db.prepare(bounded('page_views', 'at')).bind(cut),
    db.prepare(bounded('sessions', 'expires_at')).bind(now),
  ]);
}

export async function shareAlert(db, userId, now) {
  const row = await db.prepare(
    "SELECT COUNT(DISTINCT device) AS d, COUNT(DISTINCT country) AS c FROM login_log WHERE user_id = ? AND result = 'ok' AND at > ?"
  ).bind(userId, now - SHARE_MS).first();
  return !!row && (row.d > 3 || row.c >= 2);
}
