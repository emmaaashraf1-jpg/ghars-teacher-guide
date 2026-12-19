import test from 'node:test';
import assert from 'node:assert/strict';
import {
  hashPassword, verifyPassword, randomToken, sha256Hex, generatePassword, DUMMY_HASH,
} from '../../server/crypto.js';

test('round trip', async () => {
  const h = await hashPassword('كلمة-سر 123');
  assert.equal(await verifyPassword('كلمة-سر 123', h), true);
  assert.equal(await verifyPassword('wrong', h), false);
});

test('format', async () => {
  const h = await hashPassword('abc');
  assert.match(h, /^pbkdf2\$100000\$[A-Za-z0-9+/=]+\$[A-Za-z0-9+/=]+$/);
});

test('same password different salts', async () => {
  assert.notEqual(await hashPassword('abc'), await hashPassword('abc'));
});

test('verify malformed returns false', async () => {
  assert.equal(await verifyPassword('abc', 'x'), false);
  assert.equal(await verifyPassword('abc', 'pbkdf2$1$a$b'), false);
  assert.equal(await verifyPassword('abc', 'pbkdf2$100000$!!$@@'), false);
});

test('DUMMY_HASH is valid format and rejects', async () => {
  assert.match(DUMMY_HASH, /^pbkdf2\$100000\$[A-Za-z0-9+/=]+\$[A-Za-z0-9+/=]+$/);
  assert.equal(await verifyPassword('abc', DUMMY_HASH), false);
});

test('token length', () => {
  const t = randomToken();
  assert.equal(t.length, 43);
  assert.match(t, /^[A-Za-z0-9_-]+$/);
  assert.notEqual(randomToken(), t);
});

test('sha256Hex', async () => {
  assert.equal(await sha256Hex('abc'),
    'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
});

test('generatePassword alphabet and length', () => {
  const alpha = /^[ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789]{16}$/;
  for (let i = 0; i < 50; i++) assert.match(generatePassword(), alpha);
  assert.notEqual(generatePassword(), generatePassword());
});
