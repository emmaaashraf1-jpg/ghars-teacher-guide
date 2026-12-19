CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  email TEXT NOT NULL UNIQUE COLLATE NOCASE,
  name TEXT NOT NULL,
  password_hash TEXT NOT NULL,
  packages TEXT NOT NULL DEFAULT '[]',
  is_admin INTEGER NOT NULL DEFAULT 0,
  disabled INTEGER NOT NULL DEFAULT 0,
  expires_at INTEGER,
  created_at INTEGER NOT NULL,
  last_login_at INTEGER,
  last_login_where TEXT
);

CREATE TABLE sessions (
  id TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  created_at INTEGER NOT NULL,
  expires_at INTEGER NOT NULL,
  last_seen_at INTEGER NOT NULL,
  ip TEXT,
  country TEXT,
  city TEXT,
  device TEXT
);
CREATE INDEX idx_sessions_user ON sessions(user_id);

CREATE TABLE login_log (
  id INTEGER PRIMARY KEY,
  at INTEGER NOT NULL,
  user_id INTEGER,
  email TEXT NOT NULL,
  result TEXT NOT NULL,
  ip TEXT,
  country TEXT,
  city TEXT,
  device TEXT
);
CREATE INDEX idx_login_log_email_at ON login_log(email, at);
CREATE INDEX idx_login_log_ip_at ON login_log(ip, at);
CREATE INDEX idx_login_log_user_at ON login_log(user_id, at);

CREATE TABLE page_views (
  id INTEGER PRIMARY KEY,
  at INTEGER NOT NULL,
  user_id INTEGER NOT NULL,
  path TEXT NOT NULL
);
CREATE INDEX idx_page_views_user_at ON page_views(user_id, at);
