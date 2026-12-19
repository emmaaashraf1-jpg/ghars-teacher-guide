// PATCH /api/admin/users/:id — {name?,packages?,expiresAt?,disabled?,isAdmin?}
// الإيقاف أو انتهاءٌ في الماضي يُخرج كلّ جلسات الحساب.
// الإدارة لا توقف حسابها ولا تنزع إدارتها ولا تجعل انتهاءه ماضيًا ← 400 {error:'self'}.
// ولا يُترك الموقع بلا مدير فعّال ← 409 {error:'last_admin'}.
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
  if (!me) return forbidden();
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
  // آخر مدير فعّال: نزع الإدارة أو الإيقاف أو انتهاء ماضٍ لا يمرّ إلّا إن بقي مدير فعّال آخر.
  // الشرط داخل WHERE نفسه فلا سباق بين الفحص والتحديث.
  const demotes = patch.isAdmin === false || patch.disabled === true || expiresPast;
  if (sets.length) {
    let where = 'id = ?';
    const whereArgs = [id];
    if (demotes) {
      where += ` AND (is_admin = 0 OR EXISTS (SELECT 1 FROM users o WHERE o.id != ? AND o.is_admin = 1
                 AND o.disabled = 0 AND (o.expires_at IS NULL OR o.expires_at > ?)))`;
      whereArgs.push(id, now);
    }
    const r = await db.prepare(`UPDATE users SET ${sets.join(', ')} WHERE ${where}`).bind(...args, ...whereArgs).run();
    if (demotes && !(r.meta && r.meta.changes)) return err(409, 'last_admin');
  }
  if (patch.disabled === true || expiresPast) await destroyUserSessions(db, id);

  return json({ user: await listedUser(db, await getUser(db, id), now) });
}

const notAllowed = () => methodNotAllowed(ALLOW);
export const onRequestGet = notAllowed;
export const onRequestPost = notAllowed;
export const onRequestPut = notAllowed;
export const onRequestDelete = notAllowed;
