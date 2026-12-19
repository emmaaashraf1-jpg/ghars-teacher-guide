// GET /logout — خروج بالرابط، ثمّ إلى صفحة الدخول.
import { destroySession, clearCookie } from '../server/session.js';

export async function onRequestGet({ request, env }) {
  await destroySession(env.DB, request.headers.get('Cookie'));
  return new Response(null, {
    status: 302,
    headers: { Location: '/login', 'Cache-Control': 'no-store', 'Set-Cookie': clearCookie() },
  });
}
