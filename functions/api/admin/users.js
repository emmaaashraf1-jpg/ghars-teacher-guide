// GET /api/admin/users — كلّ الحسابات، الأحدث أوّلًا.
// POST /api/admin/users — حساب جديد؛ كلمة المرور تُعاد هنا مرّة واحدة ولا تُخزَّن إلّا مُجزَّأة.
// الحارس فرض isAdmin؛ وهنا sameOrigin لغير GET.
import { json, sameOrigin } from '../../../server/http.js';
import { hashPassword, generatePassword } from '../../../server/crypto.js';
import {
  USER_COLUMNS, readObject, validate, checkEmail, checkName, checkPackages, checkExpires, checkFlag,
  getUser, listedUser, badRequest, forbidden, err, methodNotAllowed, currentUser,
} from '../../../server/admin.js';

const ALLOW = 'GET, POST';

export async function onRequestGet(context) {
  if (!currentUser(context)) return err(401, 'unauthorized');
  const db = context.env.DB;
  const now = Date.now();
  const { results } = await db.prepare(`SELECT ${USER_COLUMNS} FROM users ORDER BY created_at DESC, id DESC`).all();
  const users = [];
  for (const row of results) users.push(await listedUser(db, row, now));
  return json(users);
}

export async function onRequestPost(context) {
  const { request, env } = context;
  if (!currentUser(context)) return err(401, 'unauthorized');
  if (!sameOrigin(request)) return forbidden();
  const body = await readObject(request);
  if (!body) return badRequest();
  const v = validate(body,
    { email: checkEmail, name: checkName, packages: checkPackages, expiresAt: checkExpires, isAdmin: checkFlag },
    ['email', 'name', 'packages']);
  if (!v.ok) return badRequest();
  const { email, name, packages } = v.value;
  const expiresAt = v.value.expiresAt ?? null;
  const isAdmin = v.value.isAdmin === true;

  const db = env.DB;
  if (await db.prepare('SELECT id FROM users WHERE email = ?').bind(email).first()) return err(409, 'exists');

  const password = generatePassword();
  const hash = await hashPassword(password);
  let id;
  try {
    const r = await db.prepare(
      'INSERT INTO users (email,name,password_hash,packages,is_admin,disabled,expires_at,created_at) VALUES (?,?,?,?,?,?,?,?)'
    ).bind(email, name, hash, JSON.stringify(packages), isAdmin ? 1 : 0, 0, expiresAt, Date.now()).run();
    id = r.meta.last_row_id;
  } catch (e) {
    if (/UNIQUE/i.test(String(e && e.message))) return err(409, 'exists');
    throw e;
  }
  const row = await getUser(db, id);
  return json({ user: await listedUser(db, row, Date.now()), password }, 201);
}

const notAllowed = () => methodNotAllowed(ALLOW);
export const onRequestPatch = notAllowed;
export const onRequestPut = notAllowed;
export const onRequestDelete = notAllowed;
