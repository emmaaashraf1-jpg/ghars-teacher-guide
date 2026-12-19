-- إعفاء سقف البريد: هل دخل هذا البريد بنجاح من هذا ipKey خلال ٩٠ يومًا؟
-- فهرس جزئيّ على صفوف 'ok' وحدها، فلا يمرّ البحث على آلاف المحاولات الفاشلة لبريدٍ تحت الهجوم.
CREATE INDEX IF NOT EXISTS idx_login_log_ok_email_ip_at ON login_log(email, ip, at) WHERE result = 'ok';
