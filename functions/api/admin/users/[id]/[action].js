// /api/admin/users/:id/:action
//   POST   reset-password ← {password} مرّة واحدة، وتُخرج كلّ الجلسات.
//   GET    activity       ← {logins, sessions, pages}؛ الجلسة تُعرَّف بتجزئتها، والرمز لا يُعاد أبدًا.
//   DELETE sessions       ← {ok:true}، تُخرج كلّ أجهزة الحساب.
import { json, sameOrigin } from '../../../../../server/http.js';
import { hashPassword, generatePassword } from '../../../../../server/crypto.js';
import { destroyUserSessions } from '../../../../../server/session.js';
import { parseId, badRequest, notFound, forbidden, err, methodNotAllowed, currentUser } from '../../../../../server/admin.js';

async function userExists(db, id) {
  return !!(await db.prepare('SELECT id FROM users WHERE id = ?').bind(id).first());
}

async function resetPassword(db, id) {
  const password = generatePassword();
  await db.prepare('UPDATE users SET password_hash = ? WHERE id = ?').bind(await hashPassword(password), id).run();
  await destroyUserSessions(db, id);
  return json({ password });
}

async function activity(db, id) {
  const now = Date.now();
  const logins = (await db.prepare(
    'SELECT at,email,result,ip,country,city,device FROM login_log WHERE user_id = ? ORDER BY at DESC, id DESC LIMIT 50'
  ).bind(id).all()).results;
  const sessions = (await db.prepare(
    `SELECT id, device, country, city, ip, created_at AS createdAt, last_seen_at AS lastSeenAt
       FROM sessions WHERE user_id = ? AND expires_at > ? ORDER BY last_seen_at DESC`
  ).bind(id, now).all()).results;
  const pages = (await db.prepare(
    `SELECT path, COUNT(*) AS count, MAX(at) AS lastAt FROM page_views WHERE user_id = ?
      GROUP BY path ORDER BY count DESC, lastAt DESC LIMIT 100`
  ).bind(id).all()).results;
  return json({ logins, sessions, pages });
}

async function killAll(db, id) {
  await destroyUserSessions(db, id);
  return json({ ok: true });
}

const ACTIONS = {
  'reset-password': { method: 'POST', run: resetPassword },
  activity: { method: 'GET', run: activity },
  sessions: { method: 'DELETE', run: killAll },
};

async function dispatch(context) {
  const { request, env, params } = context;
  if (!currentUser(context)) return err(401, 'unauthorized');
  const action = params && Object.prototype.hasOwnProperty.call(ACTIONS, params.action) ? ACTIONS[params.action] : null;
  if (!action) return err(404, 'not_found');
  const method = request.method.toUpperCase();
  if (method !== action.method) return methodNotAllowed(action.method);
  if (!sameOrigin(request)) return forbidden();
  const id = parseId(params.id);
  if (id === null) return badRequest();
  if (!(await userExists(env.DB, id))) return notFound();
  return action.run(env.DB, id);
}

export const onRequestGet = dispatch;
export const onRequestPost = dispatch;
export const onRequestDelete = dispatch;
export const onRequestPatch = dispatch;
export const onRequestPut = dispatch;
