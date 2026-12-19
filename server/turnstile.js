// Cloudflare Turnstile: التحقّق من رمز الويدجت على الخادم (siteverify).
// يعيد 'ok' أو 'captcha' (رمز مرفوض) أو 'unavailable' (الخدمة لا تجيب). لا يرمي أبدًا.
export const SITEVERIFY_URL = 'https://challenges.cloudflare.com/turnstile/v0/siteverify';
export const TOKEN_MAX = 2048;
const TIMEOUT_MS = 5000;

export async function verifyTurnstile(token, { secret, ip, hostname, fetchImpl, timeoutMs = TIMEOUT_MS } = {}) {
  const form = new URLSearchParams();
  form.set('secret', secret);
  form.set('response', token);
  if (ip) form.set('remoteip', ip);
  form.set('idempotency_key', crypto.randomUUID());
  let data;
  try {
    const res = await (fetchImpl || globalThis.fetch)(SITEVERIFY_URL, {
      method: 'POST',
      body: form,
      signal: AbortSignal.timeout(timeoutMs),
    });
    if (res.status !== 200) return 'unavailable';
    data = await res.json();
  } catch {
    return 'unavailable';
  }
  if (!data || typeof data !== 'object') return 'unavailable';
  const ok = data.success === true && data.action === 'login' && data.hostname === hostname;
  return ok ? 'ok' : 'captcha';
}
