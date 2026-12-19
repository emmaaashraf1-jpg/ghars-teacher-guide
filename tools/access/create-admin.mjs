#!/usr/bin/env node
// ينشئ ملفّ SQL لحساب مدير (كلّ الحِزم) ويطبع كلمة المرور في الطرفيّة فقط.
// لا يتّصل بـCloudflare ولا يشغّل wrangler: يطبع الأمر لتشغّليه بنفسك.
// الاستعمال: node tools/access/create-admin.mjs <email> [الاسم]
import { writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { hashPassword, generatePassword } from '../../server/crypto.js';
import { normalizeEmail } from '../../server/session.js';

const q = (s) => `'${String(s).replace(/'/g, "''")}'`;

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

export function buildAdminSql({ email, name, hash, now }) {
  if (!EMAIL_RE.test(normalizeEmail(email))) throw new Error('بريد غير صالح');
  if (!Number.isFinite(Number(now))) throw new Error('now غير صالح');
  return `INSERT INTO users (email,name,password_hash,packages,is_admin,disabled,expires_at,created_at)
VALUES (${q(normalizeEmail(email))},${q(name)},${q(hash)},'["all"]',1,0,NULL,${Number(now)})
ON CONFLICT(email) DO UPDATE SET name=excluded.name, password_hash=excluded.password_hash,
  packages='["all"]', is_admin=1, disabled=0, expires_at=NULL;
DELETE FROM sessions WHERE user_id=(SELECT id FROM users WHERE email=${q(normalizeEmail(email))});
`;
}

async function main() {
  const [emailArg, ...nameParts] = process.argv.slice(2);
  const email = normalizeEmail(emailArg);
  if (!EMAIL_RE.test(email)) {
    console.error('الاستعمال: node tools/access/create-admin.mjs <email> [الاسم]');
    process.exit(1);
  }
  const name = nameParts.join(' ').trim() || 'المدير';
  const password = generatePassword();
  const sql = buildAdminSql({ email, name, hash: await hashPassword(password), now: Date.now() });
  const file = join(tmpdir(), `ghars-admin-${Date.now()}.sql`);
  writeFileSync(file, sql, { encoding: 'utf8', mode: 0o600 });
  console.log(`البريد: ${email}`);
  console.log(`كلمة المرور (تظهر مرّة واحدة هنا فقط): ${password}`);
  console.log('\nشغّلي هذا الأمر بنفسك:');
  console.log(`npx wrangler@4 d1 execute ghars-auth --remote --file "${file}"`);
  console.log('\nتذكير: احذفي الملفّ بعد التنفيذ.');
  console.log(`del "${file}"   (أو rm "${file}")`);
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) main();
