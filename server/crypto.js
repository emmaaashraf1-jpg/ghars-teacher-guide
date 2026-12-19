// تجزئة كلمات المرور والرموز — Web Crypto فقط (يعمل على Workers وNode).
const ITERATIONS = 100000; // Workers يرفض ما فوق هذا
const ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789';

const enc = new TextEncoder();

function toB64(bytes) {
  let s = '';
  for (const b of bytes) s += String.fromCharCode(b);
  return btoa(s);
}

function fromB64(str) {
  const s = atob(str);
  const out = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i++) out[i] = s.charCodeAt(i);
  return out;
}

async function derive(pw, salt, iterations) {
  const key = await crypto.subtle.importKey('raw', enc.encode(pw), 'PBKDF2', false, ['deriveBits']);
  const bits = await crypto.subtle.deriveBits(
    { name: 'PBKDF2', hash: 'SHA-256', salt, iterations }, key, 256);
  return new Uint8Array(bits);
}

export async function hashPassword(pw) {
  const salt = crypto.getRandomValues(new Uint8Array(16));
  const hash = await derive(pw, salt, ITERATIONS);
  return `pbkdf2$${ITERATIONS}$${toB64(salt)}$${toB64(hash)}`;
}

export async function verifyPassword(pw, stored) {
  try {
    const parts = String(stored).split('$');
    if (parts.length !== 4 || parts[0] !== 'pbkdf2') return false;
    const iterations = Number(parts[1]);
    if (iterations !== ITERATIONS) return false;
    const salt = fromB64(parts[2]);
    const expected = fromB64(parts[3]);
    if (salt.length === 0 || expected.length !== 32) return false;
    const actual = await derive(pw, salt, iterations);
    let diff = 0;
    for (let i = 0; i < expected.length; i++) diff |= actual[i] ^ expected[i];
    return diff === 0;
  } catch {
    return false;
  }
}

export function randomToken(bytes = 32) {
  const b = crypto.getRandomValues(new Uint8Array(bytes));
  return toB64(b).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

export async function sha256Hex(s) {
  const d = new Uint8Array(await crypto.subtle.digest('SHA-256', enc.encode(s)));
  return Array.from(d, (b) => b.toString(16).padStart(2, '0')).join('');
}

export function generatePassword() {
  const limit = 256 - (256 % ALPHABET.length); // رفض القيم المنحازة
  let out = '';
  while (out.length < 16) {
    const buf = crypto.getRandomValues(new Uint8Array(32));
    for (const v of buf) {
      if (v < limit && out.length < 16) out += ALPHABET[v % ALPHABET.length];
    }
  }
  return out;
}

// تجزئة صالحة الصيغة ثابتة: يستعملها الدخول حين لا يوجد البريد ليتساوى الزمن.
export const DUMMY_HASH = 'pbkdf2$100000$kZyRYbR1YbZvuJZEJ10nzA==$+jUIWH6UXBmy3qQZN60hJ5dnvULEpTDvjzy4aYcouE0=';
