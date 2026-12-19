// POST /api/login — الدخول. الترتيب مقصود: لا كشف لوجود الحساب بالرسالة ولا بالزمن.
import { json, sameOrigin, safeNext, clientMeta } from '../../server/http.js';
import { verifyPassword, DUMMY_HASH } from '../../server/crypto.js';
import { normalizeEmail, createSession, destroySession, clearLegacyCookie } from '../../server/session.js';
import { logLogin, isLimited, purgeOld } from '../../server/log.js';
import { verifyTurnstile, TOKEN_MAX } from '../../server/turnstile.js';

const fail = (status, error) => json({ ok: false, error }, status);
// المحاولات الفاشلة تنظّف السجلّ أحيانًا، حتى لا يكبر بلا حدّ حين لا يدخل أحد.
export const PURGE_ON_FAIL_RATE = 1 / 50;

function purgeLater(context, db, now) {
  const p = purgeOld(db, now).catch(() => {});
  if (typeof context.waitUntil === 'function') context.waitUntil(p);
  return p;
}

export async function onRequestPost(context) {
  const { request, env } = context;
  if (!sameOrigin(request)) return fail(403, 'forbidden');

  let body;
  try { body = await request.json(); } catch { return fail(400, 'bad'); }
  if (!body || typeof body.email !== 'string' || typeof body.password !== 'string') return fail(400, 'bad');
  if (body.email.length > 254 || body.password.length > 1024) return fail(400, 'bad');

  // Turnstile أوّلًا: قبل الحدّ وقبل أيّ قراءة أو كتابة في D1. يُتجاوز حين لا يوجد السرّ (محلّيًّا).
  if (env.TURNSTILE_SECRET) {
    const t = body.turnstile;
    if (typeof t !== 'string' || !t || t.length > TOKEN_MAX) return fail(403, 'captcha');
    const verdict = await verifyTurnstile(t, {
      secret: env.TURNSTILE_SECRET,
      ip: request.headers.get('CF-Connecting-IP'),
      hostname: new URL(request.url).hostname,
    });
    if (verdict === 'unavailable') return fail(503, 'captcha_unavailable');
    if (verdict !== 'ok') return fail(403, 'captcha');
  }

  const db = env.DB;
  const email = normalizeEmail(body.email);
  const meta = clientMeta(request);
  const now = Date.now();
  const entry = (result, userId = null) => ({ at: now, userId, email, result, ip: meta.ip, country: meta.country, city: meta.city, device: meta.device });

  // المحظور لا يُكتب في السجلّ: لا كتابة في D1 لطلبٍ محظور أصلًا.
  if (await isLimited(db, email, meta.ip, now)) return fail(429, 'limited');

  const user = await db.prepare('SELECT id,password_hash,disabled,expires_at FROM users WHERE email = ?').bind(email).first();
  const ok = await verifyPassword(body.password, user ? user.password_hash : DUMMY_HASH);
  // الموقوف أو المنتهي يُجاب كالكلمة الخاطئة حرفًا بحرف (بعد تحقّق PBKDF2 نفسه)،
  // فلا يكشف الردّ صحّة كلمة مرور حساب موقوف. السجلّ وحده يميّز 'inactive' للإدارة.
  const inactive = !!user && (!!user.disabled || (user.expires_at !== null && user.expires_at <= now));
  if (!user || !ok || inactive) {
    await logLogin(db, entry(user && ok ? 'inactive' : 'bad', user ? user.id : null));
    if (Math.random() < PURGE_ON_FAIL_RATE) {
      const p = purgeLater(context, db, now);
      if (typeof context.waitUntil !== 'function') await p;
    }
    return fail(401, 'bad');
  }

  await destroySession(db, request.headers.get('Cookie'));
  const { cookie } = await createSession(db, user.id, meta, now);
  const where = [meta.city, meta.country].filter(Boolean).join('، ') || null;
  await db.prepare('UPDATE users SET last_login_at = ?, last_login_where = ? WHERE id = ?').bind(now, where, user.id).run();
  await logLogin(db, entry('ok', user.id));

  const purge = purgeLater(context, db, now);
  if (typeof context.waitUntil !== 'function') await purge;

  const res = json({ ok: true, next: safeNext(body.next) }, 200, { 'Set-Cookie': cookie });
  res.headers.append('Set-Cookie', clearLegacyCookie());
  return res;
}
