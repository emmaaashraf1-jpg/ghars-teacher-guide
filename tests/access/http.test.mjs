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
