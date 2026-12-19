// GET /logout — خروج بالرابط، ثمّ إلى صفحة الدخول.
// لا يُخرج إلا بطلب من الموقع نفسه (لا CSRF): غير ذلك يُحوَّل إلى / والجلسة كما هي.
import { destroySession, appendClearCookies } from '../server/session.js';
import { sameOriginNavigation, securityHeaders } from '../server/http.js';

export async function onRequestGet({ request, env }) {
  if (!sameOriginNavigation(request)) {
    return new Response(null, { status: 302, headers: { ...securityHeaders(), Location: '/', 'Cache-Control': 'no-store' } });
  }
  await destroySession(env.DB, request.headers.get('Cookie'));
  // يمسح ذاكرة المتصفّح للموقع (صور الدروس وملفّاتها) على الأجهزة المشتركة.
  const headers = new Headers({ ...securityHeaders(), Location: '/login', 'Cache-Control': 'no-store', 'Clear-Site-Data': '"cache"' });
  appendClearCookies(headers);
  return new Response(null, { status: 302, headers });
}
