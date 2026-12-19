// HTTP response helpers and request guards.
import { deviceLabel } from './log.js';

export function json(data, status = 200, headers = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...headers },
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
