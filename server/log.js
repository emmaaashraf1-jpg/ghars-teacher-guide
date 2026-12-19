// Login / page-view logging, rate limiting, sharing alerts, purge.
import { normalizeEmail } from './session.js';

const WINDOW_MS = 15 * 60 * 1000;
const PAIR_LIMIT = 10; // (البريد، IP): لا يقفل الحساب من عناوين أخرى
const IP_LIMIT = 30;   // IP عبر كلّ البُرُد: يوقف رشّ كلمات المرور، ويحتمل مدرسة خلف NAT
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

// Only real failures ('bad', and 'inactive' which answers exactly like 'bad') count:
// blocked ('limited') attempts are not even logged, so they cannot extend the lock.
// The hard lock is keyed on the (email, ip) pair, so a stranger cannot lock a known
// account (the shared guest account, the admin) out from everywhere; a second,
// higher per-IP ceiling across all emails stops password spraying.
const FAILED = "result IN ('bad','inactive')";
export async function isLimited(db, email, ip, now) {
  const since = now - WINDOW_MS;
  const e = normalizeEmail(email ?? '');
  const ipv = ip || null;
  const byPair = await db.prepare(
    `SELECT COUNT(*) AS n FROM login_log WHERE email = ? AND ip IS ? AND at > ? AND ${FAILED}`
  ).bind(e, ipv, since).first('n');
  if (byPair >= PAIR_LIMIT) return true;
  if (!ipv) return false;
  const byIp = await db.prepare(
    `SELECT COUNT(*) AS n FROM login_log WHERE ip = ? AND at > ? AND ${FAILED}`
  ).bind(ipv, since).first('n');
  return byIp >= IP_LIMIT;
}

export async function logPageView(db, userId, path, now) {
  await db.prepare('INSERT INTO page_views (at,user_id,path) VALUES (?,?,?)').bind(now, userId ?? null, path).run();
}

// يُستدعى بعد الدخول الناجح، وبعد المحاولة الفاشلة باحتمال 1/50 (في waitUntil). كلّ حذف محدود بـPURGE_LIMIT صفًّا،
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
