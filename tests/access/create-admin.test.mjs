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

test('buildAdminSql: resetting an existing admin password logs out all its sessions', async () => {
  const db = createTestDb();
  db.sqlite.exec(buildAdminSql({ email: 'a@x.com', name: 'أ', hash: 'h1', now: 1 }));
  const other = await db.prepare("INSERT INTO users (email,name,password_hash,created_at) VALUES ('b@x.com','ب','h',1)").run();
  const ins = 'INSERT INTO sessions (id,user_id,created_at,expires_at,last_seen_at) VALUES (?,?,1,9999999999999,1)';
  await db.prepare(ins).bind('s1', 1).run();
  await db.prepare(ins).bind('s2', 1).run();
  await db.prepare(ins).bind('s3', other.meta.last_row_id).run();
  const sql = buildAdminSql({ email: 'A@X.com', name: 'أ', hash: 'h2', now: 2 });
  assert.match(sql, /DELETE FROM sessions WHERE user_id=\(SELECT id FROM users WHERE email='a@x\.com'\);/);
  db.sqlite.exec(sql);
  const left = (await db.prepare('SELECT id FROM sessions ORDER BY id').all()).results.map((r) => r.id);
  assert.deepEqual(left, ['s3']);
});
