// الجلسات: رمز عشوائيّ في الكوكي، ومُجزَّأ SHA-256 في D1.
import { randomToken, sha256Hex } from './crypto.js';

// __Host-: يشترط Secure وPath=/ وبلا Domain، فلا يستطيع نطاق فرعيّ أن يزرع كوكي الجلسة.
export const SESSION_COOKIE = '__Host-gh_sess';
// الاسم القديم: يُقرأ حتى لا تسقط الجلسات القائمة، ويُمسح مع كلّ Set-Cookie.
export const LEGACY_COOKIE = 'gh_sess';
export const SESSION_MS = 14 * 24 * 3600 * 1000;
const TOUCH_AFTER_MS = 5 * 60 * 1000;

export function normalizeEmail(s) {
  return String(s ?? '').trim().toLowerCase();
}

function cookieValue(cookieHeader, name) {
  for (const part of String(cookieHeader).split(';')) {
    const i = part.indexOf('=');
    if (i < 0) continue;
    if (part.slice(0, i).trim() === name) {
      const v = part.slice(i + 1).trim();
      return v || null;
    }
  }
  return null;
}

function rawToken(cookieHeader) {
  if (!cookieHeader) return null;
  return cookieValue(cookieHeader, SESSION_COOKIE) ?? cookieValue(cookieHeader, LEGACY_COOKIE);
}

function parsePackages(s) {
  try {
    const v = JSON.parse(s);
    return Array.isArray(v) ? v.filter((x) => typeof x === 'string') : [];
  } catch {
    return [];
  }
}

export async function createSession(db, userId, meta = {}, now = Date.now()) {
  const token = randomToken(32);
  const id = await sha256Hex(token);
  await db.prepare(
    'INSERT INTO sessions (id,user_id,created_at,expires_at,last_seen_at,ip,country,city,device) VALUES (?,?,?,?,?,?,?,?,?)'
  ).bind(id, userId, now, now + SESSION_MS, now,
    meta.ip ?? null, meta.country ?? null, meta.city ?? null, meta.device ?? null).run();
  const cookie = `${SESSION_COOKIE}=${token}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=${SESSION_MS / 1000}`;
  return { cookie };
}

export async function readSession(db, cookieHeader, now = Date.now()) {
  const token = rawToken(cookieHeader);
  if (!token) return null;
  const id = await sha256Hex(token);
  const row = await db.prepare(
    `SELECT s.id AS sid, s.expires_at AS s_exp, s.last_seen_at AS last_seen,
            u.id AS uid, u.email, u.name, u.packages, u.is_admin, u.disabled, u.expires_at AS u_exp
       FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.id = ?`
  ).bind(id).first();
  if (!row) return null;
  if (row.s_exp <= now) return null;
  if (row.disabled) return null;
  if (row.u_exp !== null && row.u_exp <= now) return null;
  return {
    sessionId: row.sid,
    touch: now - row.last_seen > TOUCH_AFTER_MS,
    user: {
      id: row.uid,
      email: row.email,
      name: row.name,
      packages: parsePackages(row.packages),
      isAdmin: row.is_admin === 1,
    },
  };
}

export async function touchSession(db, sessionId, now = Date.now()) {
  await db.prepare('UPDATE sessions SET last_seen_at = ? WHERE id = ?').bind(now, sessionId).run();
}

export async function destroySession(db, cookieHeader) {
  const token = rawToken(cookieHeader);
  if (!token) return;
  await db.prepare('DELETE FROM sessions WHERE id = ?').bind(await sha256Hex(token)).run();
}

export async function destroyUserSessions(db, userId) {
  await db.prepare('DELETE FROM sessions WHERE user_id = ?').bind(userId).run();
}

export function clearCookie() {
  return `${SESSION_COOKIE}=; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=0`;
}

export function clearLegacyCookie() {
  return `${LEGACY_COOKIE}=; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=0`;
}

// يضيف إلى الترويسات مسح الاسمين (الجديد والقديم).
export function appendClearCookies(headers) {
  headers.append('Set-Cookie', clearCookie());
  headers.append('Set-Cookie', clearLegacyCookie());
  return headers;
}
