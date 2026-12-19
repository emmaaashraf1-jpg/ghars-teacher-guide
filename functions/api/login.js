// POST /api/login — الدخول. الترتيب مقصود: لا كشف لوجود الحساب بالرسالة ولا بالزمن.
import { json, sameOrigin, safeNext, clientMeta } from '../../server/http.js';
import { verifyPassword, DUMMY_HASH } from '../../server/crypto.js';
import { normalizeEmail, createSession, destroySession } from '../../server/session.js';
import { logLogin, isLimited, purgeOld } from '../../server/log.js';

const fail = (status, error) => json({ ok: false, error }, status);

export async function onRequestPost(context) {
  const { request, env } = context;
  if (!sameOrigin(request)) return fail(403, 'forbidden');

  let body;
  try { body = await request.json(); } catch { return fail(400, 'bad'); }
  if (!body || typeof body.email !== 'string' || typeof body.password !== 'string') return fail(400, 'bad');
  if (body.email.length > 254 || body.password.length > 1024) return fail(400, 'bad');

  const db = env.DB;
  const email = normalizeEmail(body.email);
  const meta = clientMeta(request);
  const now = Date.now();
  const entry = (result, userId = null) => ({ at: now, userId, email, result, ip: meta.ip, country: meta.country, city: meta.city, device: meta.device });

  if (await isLimited(db, email, meta.ip, now)) {
    await logLogin(db, entry('limited'));
    return fail(429, 'limited');
  }

  const user = await db.prepare('SELECT id,password_hash,disabled,expires_at FROM users WHERE email = ?').bind(email).first();
  const ok = await verifyPassword(body.password, user ? user.password_hash : DUMMY_HASH);
  if (!user || !ok) {
    await logLogin(db, entry('bad', user ? user.id : null));
    return fail(401, 'bad');
  }
  if (user.disabled || (user.expires_at !== null && user.expires_at <= now)) {
    await logLogin(db, entry('inactive', user.id));
    return fail(403, 'inactive');
  }

  await destroySession(db, request.headers.get('Cookie'));
  const { cookie } = await createSession(db, user.id, meta, now);
  const where = [meta.city, meta.country].filter(Boolean).join('، ') || null;
  await db.prepare('UPDATE users SET last_login_at = ?, last_login_where = ? WHERE id = ?').bind(now, where, user.id).run();
  await logLogin(db, entry('ok', user.id));

  const purge = purgeOld(db, now).catch(() => {});
  if (typeof context.waitUntil === 'function') context.waitUntil(purge); else await purge;

  return json({ ok: true, next: safeNext(body.next) }, 200, { 'Set-Cookie': cookie });
}
