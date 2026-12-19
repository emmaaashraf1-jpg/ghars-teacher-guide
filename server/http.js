// HTTP response helpers and request guards.
import { deviceLabel } from './log.js';

// Pages لا يطبّق _headers على ردود تنشئها الدوالّ، فتُضاف هذه الترويسات هنا.
// CSP يجب أن يطابق حرفيًّا سطر /* في _headers (يُختبر في tests/access/http.test.mjs).
export const CSP = "default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'self'; form-action 'self'; script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com https://cdn.jsdelivr.net https://challenges.cloudflare.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdnjs.cloudflare.com https://cdn.jsdelivr.net; font-src 'self' data: https://fonts.gstatic.com https://cdnjs.cloudflare.com; img-src 'self' data: blob: https:; media-src 'self' https:; connect-src 'self' https://cdn.jsdelivr.net https://challenges.cloudflare.com; frame-src 'self' https://www.youtube.com https://www.youtube-nocookie.com https://challenges.cloudflare.com; upgrade-insecure-requests";
export const SECURITY_HEADERS = Object.freeze({
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'SAMEORIGIN',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
});
export function securityHeaders({ html = false } = {}) {
  return html ? { ...SECURITY_HEADERS, 'Content-Security-Policy': CSP } : { ...SECURITY_HEADERS };
}

export function json(data, status = 200, headers = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { ...SECURITY_HEADERS, 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...headers },
  });
}

export function sameOrigin(request) {
  const m = request.method.toUpperCase();
  if (m === 'GET' || m === 'HEAD') return true;
  if (request.headers.get('Origin') !== new URL(request.url).origin) return false;
  return (request.headers.get('Content-Type') || '').toLowerCase().startsWith('application/json');
}

// طلب تنقّل (GET) من الموقع نفسه: Sec-Fetch-Site هو same-origin أو none (عنوان مكتوب)،
// وحين تغيب الترويسة (متصفّح قديم) يجب أن يطابق أصلُ Referer أصلَ الطلب.
export function sameOriginNavigation(request) {
  const site = request.headers.get('Sec-Fetch-Site');
  if (site !== null) return site === 'same-origin' || site === 'none';
  const ref = request.headers.get('Referer');
  if (!ref) return false;
  try { return new URL(ref).origin === new URL(request.url).origin; } catch { return false; }
}

export function safeNext(next) {
  if (typeof next !== 'string') return '/';
  if (!next.startsWith('/') || next.startsWith('//') || next.startsWith('/\\')) return '/';
  // Browsers strip tab/CR/LF, so '/\t/evil.com' acts like '//evil.com'. Reject any
  // control char, space or backslash. A literal '%09' stays as a harmless on-site path.
  if (/[\u0000- \u007f\\]/.test(next)) return '/';
  const p = next.split(/[?#]/)[0];
  if (p === '/logout' || p.startsWith('/logout/') || p === '/api' || p.startsWith('/api/')) return '/';
  return next;
}

export function clientMeta(request) {
  return {
    ip: request.headers.get('CF-Connecting-IP') || null,
    country: request.cf?.country ?? null,
    city: request.cf?.city ?? null,
    device: deviceLabel(request.headers.get('User-Agent') || ''),
  };
}
