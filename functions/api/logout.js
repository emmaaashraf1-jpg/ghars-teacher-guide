// POST /api/logout — يحذف الجلسة ويمسح الكوكي.
import { json, sameOrigin } from '../../server/http.js';
import { destroySession, appendClearCookies } from '../../server/session.js';

export async function onRequestPost({ request, env }) {
  if (!sameOrigin(request)) return json({ ok: false, error: 'forbidden' }, 403);
  await destroySession(env.DB, request.headers.get('Cookie'));
  const res = json({ ok: true }, 200, { 'Clear-Site-Data': '"cache"' });
  appendClearCookies(res.headers);
  return res;
}
