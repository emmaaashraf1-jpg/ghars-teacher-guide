// DELETE /api/admin/sessions/:id — يُخرج جهازًا واحدًا. :id تجزئة الجلسة (64 hex) لا الرمز.
// حذف الإدارة لجلستها الحاليّة مسموح: هو خروج فحسب.
import { json, sameOrigin } from '../../../../server/http.js';
import { isSessionId, badRequest, notFound, forbidden, err, methodNotAllowed, currentUser } from '../../../../server/admin.js';

const ALLOW = 'DELETE';

export async function onRequestDelete(context) {
  const { request, env, params } = context;
  if (!currentUser(context)) return err(401, 'unauthorized');
  if (!sameOrigin(request)) return forbidden();
  const id = params && params.id;
  if (!isSessionId(id)) return badRequest();
  const r = await env.DB.prepare('DELETE FROM sessions WHERE id = ?').bind(id).run();
  if (!r.meta || !r.meta.changes) return notFound();
  return json({ ok: true });
}

const notAllowed = () => methodNotAllowed(ALLOW);
export const onRequestGet = notAllowed;
export const onRequestPost = notAllowed;
export const onRequestPut = notAllowed;
export const onRequestPatch = notAllowed;
