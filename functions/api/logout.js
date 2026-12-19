// POST /api/logout — يحذف الجلسة ويمسح الكوكي.
import { json, sameOrigin } from '../../server/http.js';
import { destroySession, clearCookie } from '../../server/session.js';

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false, error: 'forbidden' }, 403);
  await destroySession(env.DB, request.headers.get('Cookie'));
  return json({ ok: true }, 200, { 'Set-Cookie': clearCookie() });
}
