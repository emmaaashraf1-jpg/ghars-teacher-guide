// أدوات واجهة الإدارة: التحقّق الصارم، وتمثيل الحساب بلا تجزئة كلمة المرور.
// الحارس فرض isAdmin على /api/admin/ ووضع المستخدم في context.data.user.
//
// قرار DELETE: يبقى sameOrigin كما هو (Origin مطابق + Content-Type: application/json)
// لكلّ طلب غير GET، ومنه DELETE بلا جسم. على صفحة الإدارة أن ترسل
// 'Content-Type: application/json' مع DELETE وPOST reset-password.
import { json } from './http.js';
import { normalizeEmail } from './session.js';
import { shareAlert } from './log.js';

export const ALLOWED_PACKAGES = new Set(['platform', 'ln', 'fam', 'mk', 'am', 'amn', 'all']);
export const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const NAME_MAX = 100;
const EMAIL_MAX = 254;

export const err = (status, error) => json({ error }, status);
export const badRequest = (error = 'bad') => err(400, error);
export const notFound = () => err(404, 'not_found');
export const forbidden = () => err(403, 'forbidden');

export function methodNotAllowed(allow) {
  return json({ error: 'method_not_allowed' }, 405, { Allow: allow });
}

// :id عدد صحيح موجب بصيغة عشريّة نظيفة، وإلّا null.
export function parseId(raw) {
  if (typeof raw !== 'string' || !/^[1-9][0-9]{0,15}$/.test(raw)) return null;
  const n = Number(raw);
  return Number.isSafeInteger(n) ? n : null;
}

export const isSessionId = (raw) => typeof raw === 'string' && /^[0-9a-f]{64}$/.test(raw);

// يقرأ جسم JSON كائنًا عاديًّا، وإلّا null.
export async function readObject(request) {
  let body;
  try { body = await request.json(); } catch { return null; }
  if (!body || typeof body !== 'object' || Array.isArray(body)) return null;
  return body;
}

// كلّ مُحقِّق يعيد { ok, value }.
const ok = (value) => ({ ok: true, value });
const no = { ok: false };

export function checkEmail(v) {
  if (typeof v !== 'string') return no;
  const e = normalizeEmail(v);
  if (e.length > EMAIL_MAX || !EMAIL_RE.test(e)) return no;
  return ok(e);
}

export function checkName(v) {
  if (typeof v !== 'string') return no;
  const n = v.trim();
  if (n.length === 0 || n.length > NAME_MAX) return no;
  return ok(n);
}

export function checkPackages(v) {
  if (!Array.isArray(v) || v.length === 0) return no;
  if (!v.every((p) => typeof p === 'string' && ALLOWED_PACKAGES.has(p))) return no;
  if (new Set(v).size !== v.length) return no;
  return ok([...v]);
}

// null أو مِلّي ثانية (عدد صحيح > 1e12)؛ الثواني تُرفض حتى لا يُنشأ حساب منتهٍ خطأً.
export function checkExpires(v) {
  if (v === null) return ok(null);
  if (typeof v !== 'number' || !Number.isSafeInteger(v) || v <= 1e12) return no;
  return ok(v);
}

export function checkFlag(v) {
  return typeof v === 'boolean' ? ok(v) : no;
}

// يرفض أيّ مفتاح غير معروف، ويطبّق المحقِّقات على الموجود فقط.
// يعيد { ok:true, value:{...} } أو { ok:false }.
export function validate(body, spec, required = []) {
  for (const k of Object.keys(body)) if (!Object.prototype.hasOwnProperty.call(spec, k)) return no;
  for (const k of required) if (!Object.prototype.hasOwnProperty.call(body, k)) return no;
  const out = {};
  for (const [k, check] of Object.entries(spec)) {
    if (!Object.prototype.hasOwnProperty.call(body, k)) continue;
    const r = check(body[k]);
    if (!r.ok) return no;
    out[k] = r.value;
  }
  return ok(out);
}

function parsePackages(s) {
  try {
    const v = JSON.parse(s);
    return Array.isArray(v) ? v.filter((x) => typeof x === 'string') : [];
  } catch {
    return [];
  }
}

export const USER_COLUMNS = 'id,email,name,packages,is_admin,disabled,expires_at,created_at,last_login_at,last_login_where';

// صفّ users ← شكل الواجهة. لا password_hash أبدًا.
export function publicUser(row) {
  return {
    id: row.id,
    email: row.email,
    name: row.name,
    packages: parsePackages(row.packages),
    isAdmin: row.is_admin === 1,
    disabled: row.disabled === 1,
    expiresAt: row.expires_at ?? null,
    createdAt: row.created_at,
    lastLoginAt: row.last_login_at ?? null,
    lastLoginWhere: row.last_login_where ?? null,
  };
}

export async function getUser(db, id) {
  return db.prepare(`SELECT ${USER_COLUMNS} FROM users WHERE id = ?`).bind(id).first();
}

// الحساب كما في قائمة الإدارة: مع عدد الجلسات النشطة وتنبيه المشاركة.
export async function listedUser(db, row, now) {
  const activeSessions = await db.prepare(
    'SELECT COUNT(*) AS n FROM sessions WHERE user_id = ? AND expires_at > ?'
  ).bind(row.id, now).first('n');
  return { ...publicUser(row), activeSessions: Number(activeSessions) || 0, shareAlert: await shareAlert(db, row.id, now) };
}

// المدير الحاليّ، وإلّا null. الدوالّ لا تعتمد على الحارس وحده.
export function currentUser(context) {
  const u = context && context.data && context.data.user;
  return u && u.isAdmin === true ? u : null;
}
