// GET /logout — خروج بالرابط، ثمّ إلى صفحة الدخول.
import { destroySession, appendClearCookies } from '../server/session.js';

export async function onRequestGet({ request, env }) {
  await destroySession(env.DB, request.headers.get('Cookie'));
  const headers = new Headers({ Location: '/login', 'Cache-Control': 'no-store' });
  appendClearCookies(headers);
  return new Response(null, { status: 302, headers });
}
