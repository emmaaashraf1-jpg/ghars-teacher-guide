import test from 'node:test';
import assert from 'node:assert/strict';
import { json, sameOrigin, safeNext, clientMeta } from '../../server/http.js';

test('json sets status, body and no-store', async () => {
  const r = json({ a: 1 }, 201, { 'X-T': 'y' });
  assert.equal(r.status, 201);
  assert.equal(r.headers.get('Cache-Control'), 'no-store');
  assert.equal(r.headers.get('X-T'), 'y');
  assert.match(r.headers.get('Content-Type'), /application\/json/);
  assert.deepEqual(await r.json(), { a: 1 });
  assert.equal(json({}).status, 200);
});

test('safeNext', () => {
  assert.equal(safeNext('/ln-program.html?x=1'), '/ln-program.html?x=1');
  for (const bad of ['//evil.com', '/\\evil.com', 'https://evil.com', null, undefined, 5, 'ln.html', '/a\r\nSet-Cookie: x', '/a\nb', '/\t/evil.com', '/\t\\evil', '/ /evil'])
    assert.equal(safeNext(bad), '/');
});

const req = (method, headers = {}) => new Request('https://site.test/api/login', { method, headers });

test('safeNext keeps encoded %09 as a literal on-site path', () => {
  assert.equal(safeNext('/%09/evil.com'), '/%09/evil.com');
});

test('sameOrigin', () => {
  assert.equal(sameOrigin(req('GET')), true);
  assert.equal(sameOrigin(req('HEAD', { Origin: 'https://evil.com' })), true);
  assert.equal(sameOrigin(req('POST', { Origin: 'https://site.test', 'Content-Type': 'application/json' })), true);
  assert.equal(sameOrigin(req('POST', { Origin: 'https://site.test', 'Content-Type': 'application/json; charset=utf-8' })), true);
  assert.equal(sameOrigin(req('POST', { Origin: 'https://evil.com', 'Content-Type': 'application/json' })), false);
  assert.equal(sameOrigin(req('POST', { Origin: 'https://site.test', 'Content-Type': 'text/plain' })), false);
  assert.equal(sameOrigin(req('POST', { 'Content-Type': 'application/json' })), false);
  assert.equal(sameOrigin(req('DELETE', { Origin: 'https://site.test' })), false);
});

test('clientMeta reads headers defensively', () => {
  const r = new Request('https://site.test/', { headers: { 'CF-Connecting-IP': '5.6.7.8', 'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) Version/17.4 Mobile Safari/604.1' } });
  r.cf = { country: 'SA', city: 'Riyadh' };
  assert.deepEqual(clientMeta(r), { ip: '5.6.7.8', country: 'SA', city: 'Riyadh', device: 'iPhone · Safari' });
  const bare = clientMeta(new Request('https://site.test/'));
  assert.equal(bare.ip, null); assert.equal(bare.country, null); assert.equal(bare.city, null);
  assert.equal(bare.device, 'جهاز آخر · متصفّح آخر');
});

// ---- L3: ترويسات الأمان على الردود التي تنشئها الدوالّ ----
import { readFileSync } from 'node:fs';
import { CSP, SECURITY_HEADERS, securityHeaders } from '../../server/http.js';

function headersFileCsp() {
  const text = readFileSync(new URL('../../_headers', import.meta.url), 'utf8');
  const lines = text.split(/\r?\n/);
  let inRoot = false;
  for (const line of lines) {
    if (/^\S/.test(line)) { inRoot = line.trim() === '/*'; continue; }
    const m = inRoot && line.match(/^\s+Content-Security-Policy:\s*(.+?)\s*$/);
    if (m) return m[1];
  }
  return null;
}

test('CSP in server/http.js equals the /* CSP in _headers (single source)', () => {
  const fromFile = headersFileCsp();
  assert.ok(fromFile, '_headers /* has a CSP');
  assert.equal(CSP, fromFile);
});

test('security header set and helper', () => {
  assert.deepEqual({ ...SECURITY_HEADERS }, {
    'X-Content-Type-Options': 'nosniff',
    'X-Frame-Options': 'SAMEORIGIN',
    'Referrer-Policy': 'strict-origin-when-cross-origin',
  });
  assert.equal(securityHeaders()['Content-Security-Policy'], undefined);
  assert.equal(securityHeaders({ html: true })['Content-Security-Policy'], CSP);
});

test('json responses carry the security headers (no CSP: not HTML)', () => {
  const r = json({ a: 1 }, 403);
  assert.equal(r.headers.get('X-Content-Type-Options'), 'nosniff');
  assert.equal(r.headers.get('X-Frame-Options'), 'SAMEORIGIN');
  assert.equal(r.headers.get('Referrer-Policy'), 'strict-origin-when-cross-origin');
  assert.equal(r.headers.get('Content-Security-Policy'), null);
});

test('CSP allows Turnstile in script-src, frame-src and connect-src only where needed', () => {
  const dir = (name) => (CSP.split(';').map((d) => d.trim()).find((d) => d.startsWith(name + ' ')) || '');
  for (const d of ['script-src', 'frame-src', 'connect-src']) {
    assert.ok(dir(d).split(/\s+/).includes('https://challenges.cloudflare.com'), d);
  }
  assert.ok(!dir('default-src').includes('challenges.cloudflare.com'));
});
