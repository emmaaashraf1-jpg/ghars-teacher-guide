// PATCH /api/admin/users/:id — {name?,packages?,expiresAt?,disabled?,isAdmin?}
// الإيقاف أو انتهاءٌ في الماضي يُخرج كلّ جلسات الحساب.
// الإدارة لا توقف حسابها ولا تنزع إدارتها ولا تجعل انتهاءه ماضيًا ← 400 {error:'self'}.
import { json, sameOrigin } from '../../../../server/http.js';
import { destroyUserSessions } from '../../../../server/session.js';
import {
  parseId, readObject, validate, checkName, checkPackages, checkExpires, checkFlag,
  getUser, listedUser, badRequest, notFound, forbidden, err, methodNotAllowed, currentUser,
} from '../../../../server/admin.js';

const ALLOW = 'PATCH';
const COLUMNS = { name: 'name', packages: 'packages', expiresAt: 'expires_at', disabled: 'disabled', isAdmin: 'is_admin' };

export async function onRequestPatch(context) {
  const { request, env, params } = context;
  const me = currentUser(context);
  if (!me) return err(401, 'unauthorized');
  if (!sameOrigin(request)) return forbidden();
  const id = parseId(params && params.id);
  if (id === null) return badRequest();
  const body = await readObject(request);
  if (!body) return badRequest();
  const v = validate(body,
    { name: checkName, packages: checkPackages, expiresAt: checkExpires, disabled: checkFlag, isAdmin: checkFlag });
  if (!v.ok) return badRequest();
  const patch = v.value;

  const db = env.DB;
  if (!(await getUser(db, id))) return notFound();

  const now = Date.now();
  const expiresPast = Object.prototype.hasOwnProperty.call(patch, 'expiresAt') && patch.expiresAt !== null && patch.expiresAt <= now;
  if (id === me.id && (patch.disabled === true || patch.isAdmin === false || expiresPast)) return err(400, 'self');

  const sets = [];
  const args = [];
  for (const [k, col] of Object.entries(COLUMNS)) {
    if (!Object.prototype.hasOwnProperty.call(patch, k)) continue;
    let val = patch[k];
    if (k === 'packages') val = JSON.stringify(val);
    else if (typeof val === 'boolean') val = val ? 1 : 0;
    sets.push(`${col} = ?`);
    args.push(val);
  }
  if (sets.length) {
    await db.prepare(`UPDATE users SET ${sets.join(', ')} WHERE id = ?`).bind(...args, id).run();
  }
  if (patch.disabled === true || expiresPast) await destroyUserSessions(db, id);

  return json({ user: await listedUser(db, await getUser(db, id), now) });
}

const notAllowed = () => methodNotAllowed(ALLOW);
export const onRequestGet = notAllowed;
export const onRequestPost = notAllowed;
export const onRequestPut = notAllowed;
export const onRequestDelete = notAllowed;
