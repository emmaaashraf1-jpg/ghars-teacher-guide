-- فهارس التنظيف: purgeOld يحذف بـ at وexpires_at، وبلا فهرس يمسح الجداول كاملةً.
CREATE INDEX IF NOT EXISTS idx_page_views_at ON page_views(at);
CREATE INDEX IF NOT EXISTS idx_login_log_at ON login_log(at);
CREATE INDEX IF NOT EXISTS idx_sessions_expires ON sessions(expires_at);
