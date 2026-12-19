import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const KILLER = `self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const k of await caches.keys())await caches.delete(k);
  await self.registration.unregister();
  for(const c of await self.clients.matchAll({type:'window'}))c.navigate(c.url);
})()));`;
const norm = (s) => s.replace(/\r\n/g, '\n').split('\n').map((l) => l.trimEnd()).join('\n').trim();

test('sw.js و trial/sw.js هما عامل القتل حرفيًّا', () => {
  for (const f of ['sw.js', 'trial/sw.js']) {
    assert.equal(norm(readFileSync(f, 'utf8')), norm(KILLER), f);
  }
});

test('لا serviceWorker.register في الملفّات المتتبَّعة (عدا _* و.claude/ و tests/)', () => {
  const files = execFileSync('git', ['ls-files', '-z', '--', '*.js', '*.html'], { encoding: 'utf8', maxBuffer: 1 << 28 })
    .split('\0').filter(Boolean)
    .filter((f) => !f.split('/').pop().startsWith('_') && !f.startsWith('.claude/') && !f.startsWith('tests/'));
  const hits = files.filter((f) => /serviceWorker\.register/.test(readFileSync(f, 'utf8')));
  assert.deepEqual(hits, []);
});

test('_headers: لا Cache-Control عامّ، وكتلتا sw.js بلا تخزين', () => {
  const h = readFileSync('_headers', 'utf8').replace(/\r\n/g, '\n');
  assert.ok(!/Cache-Control:\s*public/i.test(h));
  for (const p of ['/sw.js', '/trial/sw.js']) {
    const block = h.split(/\n\n+/).find((b) => b.split('\n')[0].trim() === p);
    assert.ok(block, p);
    assert.match(block, /^\s*Cache-Control: no-store$/m);
  }
});
