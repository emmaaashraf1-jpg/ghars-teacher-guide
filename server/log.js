// Login / page-view logging, rate limiting, sharing alerts, purge.
import { normalizeEmail } from './session.js';

const WINDOW_MS = 15 * 60 * 1000;
const PAIR_LIMIT = 10; // (البريد، IP): لا يقفل الحساب من عناوين أخرى
const IP_LIMIT = 30;   // IP عبر كلّ البُرُد: يوقف رشّ كلمات المرور، ويحتمل مدرسة خلف NAT
const EMAIL_LIMIT = 50; // سقف البريد عبر كلّ المصادر: يحدّ التخمين على حساب واحد من عناوين كثيرة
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

// مفتاح IP للحدّ وللسجلّ: IPv4 كما هو؛ IPv6 ← بادئة /64 (المشترك يملك /64 كاملة فيدوّر
// العناوين داخلها)؛ IPv4 المغلَّف (::ffff:a.b.c.d) ← IPv4. غير المفهوم يبقى كما هو بحروف صغيرة.
export function ipKey(ip) {
  if (ip == null) return null;
  let s = String(ip).trim().toLowerCase();
  if (s.startsWith('[') && s.endsWith(']')) s = s.slice(1, -1);
  const zone = s.indexOf('%');
  if (zone >= 0) s = s.slice(0, zone);
  if (!s) return null;
  if (!s.includes(':')) return s;
  let v4 = null;
  const last = s.slice(s.lastIndexOf(':') + 1);
  if (last.includes('.')) {
    const m = last.match(/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/);
    if (!m || m.slice(1).some((x) => Number(x) > 255)) return s;
    v4 = m.slice(1).map(Number);
    s = s.slice(0, s.length - last.length) + ((v4[0] << 8) | v4[1]).toString(16) + ':' + ((v4[2] << 8) | v4[3]).toString(16);
  }
  const halves = s.split('::');
  if (halves.length > 2) return s;
  const head = halves[0] ? halves[0].split(':') : [];
  const tail = halves.length === 2 && halves[1] ? halves[1].split(':') : [];
  let groups;
  if (halves.length === 1) groups = head;
  else {
    const fill = 8 - head.length - tail.length;
    if (fill < 1) return s;
    groups = [...head, ...Array(fill).fill('0'), ...tail];
  }
  if (groups.length !== 8 || !groups.every((g) => /^[0-9a-f]{1,4}$/.test(g))) return s;
  const n = groups.map((g) => parseInt(g, 16));
  if (n.slice(0, 5).every((x) => x === 0) && n[5] === 0xffff) {
    return [n[6] >> 8, n[6] & 255, n[7] >> 8, n[7] & 255].join('.');
  }
  return n.slice(0, 4).map((x) => x.toString(16)).join(':') + '::/64';
}

export async function logLogin(db, e) {
  await db.prepare(
    'INSERT INTO login_log (at,user_id,email,result,ip,country,city,device) VALUES (?,?,?,?,?,?,?,?)'
  ).bind(e.at, e.userId ?? null, normalizeEmail(e.email ?? ''), e.result, ipKey(e.ip), e.country ?? null, e.city ?? null, e.device ?? null).run();
}

// Only real failures ('bad', and 'inactive' which answers exactly like 'bad') count:
// blocked ('limited') attempts are not even logged, so they cannot extend the lock.
// The hard lock is keyed on the (email, ip) pair, so a stranger cannot lock a known
// account (the shared guest account, the admin) out from everywhere; a second,
// higher per-IP ceiling across all emails stops password spraying, and a per-email
// ceiling across all sources (EMAIL_LIMIT) bounds guesses against one account.
// IPs are compared by ipKey (IPv6 /64), so rotating inside one /64 does not help.
const FAILED = "result IN ('bad','inactive')";
export async function isLimited(db, email, ip, now) {
  const since = now - WINDOW_MS;
  const e = normalizeEmail(email ?? '');
  const ipv = ipKey(ip);
  const byPair = await db.prepare(
    `SELECT COUNT(*) AS n FROM login_log WHERE email = ? AND ip IS ? AND at > ? AND ${FAILED}`
  ).bind(e, ipv, since).first('n');
  if (byPair >= PAIR_LIMIT) return true;
  if (ipv) {
    const byIp = await db.prepare(
      `SELECT COUNT(*) AS n FROM login_log WHERE ip = ? AND at > ? AND ${FAILED}`
    ).bind(ipv, since).first('n');
    if (byIp >= IP_LIMIT) return true;
  }
  const byEmail = await db.prepare(
    `SELECT COUNT(*) AS n FROM login_log WHERE email = ? AND at > ? AND ${FAILED}`
  ).bind(e, since).first('n');
  if (byEmail < EMAIL_LIMIT) return false;
  // السقف وحده يُعفى منه جهازٌ (نفس ipKey) دخل بهذا البريد بنجاح خلال RETAIN_MS،
  // فلا يقفل المهاجم المعلّمةَ عن جهازها المعتاد. القفلان السابقان يبقيان على الجميع.
  if (!ipv) return true;
  const known = await db.prepare(
    "SELECT 1 AS k FROM login_log WHERE email = ? AND ip = ? AND result = 'ok' AND at > ? LIMIT 1"
  ).bind(e, ipv, now - RETAIN_MS).first('k');
  return !known;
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
