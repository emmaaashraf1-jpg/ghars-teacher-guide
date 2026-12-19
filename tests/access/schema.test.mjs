import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createTestDb } from '../helpers/d1.mjs';

test('migration creates the four tables', async () => {
  const db = await createTestDb();
  const { results } = await db.prepare("SELECT name FROM sqlite_master WHERE type='table'").all();
  const names = results.map((r) => r.name);
  for (const t of ['users', 'sessions', 'login_log', 'page_views']) {
    assert.ok(names.includes(t), `missing table ${t}`);
  }
});

test('email is unique case-insensitively', async () => {
  const db = await createTestDb();
  const ins = 'INSERT INTO users (email, name, password_hash, created_at) VALUES (?, ?, ?, ?)';
  await db.prepare(ins).bind('a@x.com', 'A', 'h', 1).run();
  await assert.rejects(() => db.prepare(ins).bind('A@X.com', 'B', 'h', 2).run(), /UNIQUE/);
});

test('0002 adds the three purge indexes', async () => {
  const db = await createTestDb();
  const { results } = await db.prepare("SELECT name FROM sqlite_master WHERE type='index'").all();
  const names = results.map((r) => r.name);
  for (const i of ['idx_page_views_at', 'idx_login_log_at', 'idx_sessions_expires']) assert.ok(names.includes(i), i);
});

test('0003 adds the partial index for the ceiling exemption', async () => {
  const db = await createTestDb();
  const row = await db.prepare("SELECT sql FROM sqlite_master WHERE type='index' AND name='idx_login_log_ok_email_ip_at'").first();
  assert.ok(row, 'idx_login_log_ok_email_ip_at');
  assert.match(row.sql, /WHERE result = 'ok'/);
});
