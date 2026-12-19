import test from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';
import { verifyPassword } from '../../server/crypto.js';
import { buildAdminSql } from '../../tools/access/create-admin.mjs';

test('buildAdminSql inserts a normalized admin with all packages, escaping quotes', async () => {
  const sql = buildAdminSql({ email: "  O'Neil@X.com ", name: "إيمان 'م'", hash: 'pbkdf2$100000$a$b', now: 1700000000000 });
  const db = createTestDb();
  db.sqlite.exec(sql);
  const u = await db.prepare('SELECT * FROM users').first();
  assert.equal(u.email, "o'neil@x.com");
  assert.equal(u.name, "إيمان 'م'");
  assert.equal(u.is_admin, 1);
  assert.deepEqual(JSON.parse(u.packages), ['all']);
  assert.equal(u.disabled, 0);
  assert.equal(u.password_hash, 'pbkdf2$100000$a$b');
});

test('buildAdminSql upserts on an existing email', async () => {
  const db = createTestDb();
  db.sqlite.exec(buildAdminSql({ email: 'a@x.com', name: 'أ', hash: 'h1', now: 1 }));
  db.sqlite.exec(buildAdminSql({ email: 'A@x.com', name: 'ب', hash: 'h2', now: 2 }));
  const rows = (await db.prepare('SELECT * FROM users').all()).results;
  assert.equal(rows.length, 1);
  assert.equal(rows[0].password_hash, 'h2');
  assert.equal(rows[0].is_admin, 1);
});

test('buildAdminSql rejects invalid email and non-finite now', () => {
  assert.throws(() => buildAdminSql({ email: 'a@b', name: 'x', hash: 'h', now: 1 }));
  assert.throws(() => buildAdminSql({ email: 'a b@x.com', name: 'x', hash: 'h', now: 1 }));
  assert.throws(() => buildAdminSql({ email: 'a@x.com', name: 'x', hash: 'h', now: NaN }));
});
