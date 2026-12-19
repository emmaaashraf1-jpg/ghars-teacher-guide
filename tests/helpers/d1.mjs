// D1-like test shim over node:sqlite (Node 24, no npm packages).
import { readdirSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join, dirname } from 'node:path';

// node:sqlite prints an ExperimentalWarning on import; swallow only that one.
const origEmit = process.emitWarning;
process.emitWarning = function (w, ...rest) {
  const type = typeof rest[0] === 'string' ? rest[0] : rest[0]?.type;
  const msg = typeof w === 'string' ? w : w?.message;
  if ((type === 'ExperimentalWarning' || w?.name === 'ExperimentalWarning') && /SQLite/i.test(msg)) return;
  return origEmit.call(this, w, ...rest);
};
const { DatabaseSync } = await import('node:sqlite');
process.emitWarning = origEmit;

const MIGRATIONS = join(dirname(fileURLToPath(import.meta.url)), '..', '..', 'migrations');

const plain = (row) => (row == null ? null : { ...row });

class Stmt {
  constructor(sqlite, sql, args = []) {
    this.sqlite = sqlite;
    this.sql = sql;
    this.args = args;
  }
  bind(...args) {
    return new Stmt(this.sqlite, this.sql, args);
  }
  _run() {
    const r = this.sqlite.prepare(this.sql).run(...this.args);
    return { success: true, results: [], meta: { changes: Number(r.changes), last_row_id: Number(r.lastInsertRowid) } };
  }
  _all() {
    const rows = this.sqlite.prepare(this.sql).all(...this.args).map(plain);
    return { success: true, results: rows, meta: {} };
  }
  async first(col) {
    const row = plain(this.sqlite.prepare(this.sql).get(...this.args));
    if (row == null) return null;
    return col === undefined ? row : row[col];
  }
  async all() {
    return this._all();
  }
  async run() {
    return this._run();
  }
}

class TestDb {
  constructor(sqlite) {
    this.sqlite = sqlite;
  }
  prepare(sql) {
    return new Stmt(this.sqlite, sql);
  }
  async batch(stmts) {
    const out = [];
    this.sqlite.exec('BEGIN');
    try {
      for (const s of stmts) out.push(/^\s*(select|with|pragma)\b/i.test(s.sql) ? s._all() : s._run());
      this.sqlite.exec('COMMIT');
    } catch (e) {
      this.sqlite.exec('ROLLBACK');
      throw e;
    }
    return out;
  }
}

export function createTestDb() {
  const sqlite = new DatabaseSync(':memory:');
  sqlite.exec('PRAGMA foreign_keys = ON');
  const files = readdirSync(MIGRATIONS).filter((f) => f.endsWith('.sql')).sort();
  for (const f of files) sqlite.exec(readFileSync(join(MIGRATIONS, f), 'utf8'));
  return new TestDb(sqlite);
}
