# خطّة تنفيذ: قفل موقع غرس القيم بالدخول والصلاحيّات (المرحلة ١)

> **للمنفّذ الآليّ:** مهارة لازمة: `superpowers:subagent-driven-development` أو `superpowers:executing-plans` لتنفيذ هذه الخطّة مهمّةً مهمّة. الخطوات مكتوبة بمربّعات (`- [ ]`) للمتابعة.

**الهدف:** لا يُفتح أيّ ملفّ من `ghars-teacher-guide.pages.dev` إلّا لحساب مسجّل الدخول، وكلّ حساب يرى حِزمه فقط، وللإدارة صفحة تنشئ فيها الحسابات وتوقفها وترى سجلّ دخولها.

**البنية:** حارس واحد في Cloudflare Pages Functions (`functions/_middleware.js`) يمرّ عليه كلّ طلب. يقرأ الجلسة من قاعدة D1، ثمّ يقرّر السماح من خريطة حِزم مولَّدة (`access/packages.js`). منطق الخادم كلّه في وحدات صغيرة داخل `server/`، ويُختبر على Node بمحاكٍ لـD1 مبنيّ على `node:sqlite`. الصفحات الثلاث (الدخول، و«غير متاح»، والإدارة) ملفّات ثابتة تتكلّم مع `/api/*`.

**التقنيات:**
- Cloudflare Pages Functions وD1.
- Web Crypto: PBKDF2-SHA256.
- Node 24 للاختبار (`node --test` و`node:sqlite`)، **بلا أيّ حزمة npm**.
- `npx wrangler@4` لأوامر Cloudflare وحدها.

**المواصفة:** `docs/superpowers/specs/2026-12-19-site-login-access-design.md`. اقرأها مع هذه الخطّة.

## القيود العامّة (تنطبق على كلّ مهمّة)

- **الردّ والنصوص بالعربيّة.** الواجهات من اليمين إلى اليسار، بخطّ AlAwwal (`/assets/AlAwwal-Regular.woff2` و`-Bold`)، وبلا إيموجي إطلاقًا. الرموز من رموز المنهج فقط (`brand/guide-icons.js`).
- **الألوان:** غابيّ `#1F4A39`، وحبر `#22332F`، وعاجيّ `#F4EEE1` و`#FBF9F2`، وذهبيّ `#C79A3B` إلى `#E0B860`.
- **ممنوع إضافة `package.json` بتبعيّات، وممنوع `node_modules`.** الموقع يُرفع من الجذر (`publish = "."`)، وأيّ `node_modules` يكسر حدّ الملفّات في Pages.
- **PBKDF2:** ‏SHA-256، وملح ١٦ بايت لكلّ حساب، و**١٠٠٠٠٠ تكرار بالضبط**، لأنّ Workers يرفض ما فوقها. صيغة التخزين: `pbkdf2$100000$<saltB64>$<hashB64>`.
- **الجلسة:**
  - رمز عشوائيّ ٣٢ بايت (base64url).
  - يُخزَّن في D1 مُجزَّأً بـSHA-256 (hex).
  - الكوكي `gh_sess`، بالخصائص `HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=1209600` (أي ١٤ يومًا).
- **الأصل هو المنع.** أيّ مسار لا تذكره خريطة الحِزم لا يُفتح إلّا لحزمة `all`.
- **الذاكرة المخبئيّة:**
  - كلّ استجابة محميّة: `Vary: Cookie`.
  - HTML: ‏`Cache-Control: private, no-store`.
  - غير HTML: ‏`Cache-Control: private, max-age=3600`.
- **الحِزم:** `shared`، `platform`، `ln`، `fam`، `mk`، `am`، `amn`، `all`. حساب قطر = `["platform","ln"]`.
- **التحديد والتسجيل:**
  - حدّ المحاولات: ١٠ محاولات فاشلة لبريد واحد، أو من IP واحد، خلال ١٥ دقيقة.
  - تُحذف السجلّات الأقدم من ٩٠ يومًا.
  - تنبيه المشاركة: أكثر من ٣ أجهزة، أو دولتان فأكثر، في دخولات ناجحة خلال ٢٤ ساعة.
  - سجلّ الصفحات لـHTML فقط.
- **البريد يُطبَّع دائمًا** (`trim` ثمّ `toLowerCase`) عند الإنشاء وعند الدخول.
- **النصوص الثابتة (حرفيًّا):**
  - خطأ الدخول: «البريد أو كلمة المرور غير صحيحة»
  - حساب موقوف أو منتهٍ: «هذا الحساب غير مفعّل الآن، تواصلي مع الإدارة»
  - كثرة المحاولات: «محاولات كثيرة. انتظري ربع ساعة ثمّ أعيدي المحاولة»
  - صفحة المنع: «هذا المحتوى غير متاح لحسابك»
  - شارة القفل: «قريبًا»
  - تحت النموذج: «نسيتِ كلمة المرور؟ تواصلي مع الإدارة»
- **لا رفع (`git push`) ولا دمج في `main` ولا أيّ تغيير في Cloudflare إلّا بموافقة المستخدمة في المحادثة.** العمل على فرع `auth-phase1`، والإيداعات محلّيّة.
- **لا حذف لأيّ نشر قديم على Cloudflare.**
- github.io يبقى مفتوحًا، وهذا مقصود ومؤقّت.

## محاور المراجعة (ما لا تغطّيه المواصفة صراحةً وقد يكسر الاستعمال)

1. **المسارات العربيّة والمرمَّزة، وتحويلات `_redirects`:** `/ملفات/...`، و`/%D9%85...`، و`/الدليل` و`/التعريفي` كلّها يجب أن تُحسم إلى ملفّها الحقيقيّ وتُفحص صلاحيّته، لا أن تُرفض 403. **الاختبار في المهمّة ٤.**
2. **روابط بمعامِلات:** `assets/unit-photo/layl-card.webp?v=1` و`index.html#units` تُعامَل كالملفّ نفسه. **المهمّة ٤.**
3. **روابط بلا امتداد أو مجلّدات:** `/` و`/guide` و`/trial/` تُحسم إلى `/index.html` و`/guide.html` و`/trial/index.html`. **المهمّة ٤.**
4. **التحويل بعد الدخول إلى خارج الموقع:** `next=//evil.com`، و`next=/\evil.com`، و`next=https://evil.com` تصير كلّها `/`. **المهمّة ٨.**
5. **البريد بحروف كبيرة أو مسافات:** ` Ali@X.com ` يدخل بحساب `ali@x.com`. **المهمّتان ٥ و٨.**

---

## خريطة الملفّات

| الملفّ | مسؤوليّته |
|---|---|
| `wrangler.toml` | إعداد Pages: مجلّد الإخراج `.`، وربط D1 باسم `DB` |
| `migrations/0001_init.sql` | الجداول الأربعة |
| `server/crypto.js` | التجزئة، والرموز، وتوليد كلمات المرور |
| `server/access.js` | تطبيع المسار، والعامّ، والإدارة، وفحص الحِزم |
| `server/session.js` | إنشاء الجلسة وقراءتها وإنهاؤها، والكوكي |
| `server/log.js` | سجلّ الدخول، وسجلّ الصفحات، والحدّ، والتنظيف، واسم الجهاز |
| `server/http.js` | `json()`، وفحص المصدر (CSRF)، و`safeNext()`، و`clientMeta()` |
| `access/rules.json` | قواعد الحِزم اليدويّة (بذور وأنماط) |
| `access/packages.js` | **مولَّد:** `export default { "<path>": ["pkg",...] }` |
| `tools/access/build-packages.mjs` | يزحف الروابط ويولّد الخريطة؛ و`--check` يتحقّق |
| `tools/access/create-admin.mjs` | يولّد SQL أوّل حساب إدارة مرّة واحدة |
| `functions/_middleware.js` | الحارس |
| `functions/api/login.js` · `functions/api/logout.js` · `functions/logout.js` · `functions/api/me.js` | الدخول والخروج وهويّة المستخدم |
| `functions/api/admin/users.js` · `functions/api/admin/users/[id].js` · `functions/api/admin/users/[id]/[action].js` · `functions/api/admin/sessions/[id].js` | واجهة الإدارة |
| `login.html` · `assets/access/login.css` · `assets/access/login.js` | شاشة «جدار السنة» |
| `no-access.html` | صفحة «غير متاح لحسابك» |
| `admin.html` · `assets/access/admin.js` | صفحة الإدارة |
| `assets/access/locks.js` | قفل بطاقات الوحدات في الرئيسيّة |
| `sw.js` · `trial/sw.js` | نسخة «قاتلة» تمسح الذاكرة وتلغي نفسها |
| `tests/helpers/d1.mjs` | محاكٍ لـD1 على `node:sqlite` |
| `tests/access/*.test.mjs` · `tests/fixtures/site/` | الاختبارات |

**تشغيل كلّ الاختبارات:** `node --test tests/`

**قاعدة الاستيراد:** ملفّات `server/` و`functions/` بصيغة ESM بامتداد `.js`. يقرؤها Node 24 بالكشف التلقائيّ، وتحزمها Pages بـesbuild. وأيّ وحدة مساعدة تبقى في `server/` لا في `functions/`، لأنّ كلّ ملفّ في `functions/` يصير مسارًا.

---

### المهمّة ١: قاعدة البيانات ومحاكي D1

**الملفّات:**
- إنشاء: `migrations/0001_init.sql`، و`wrangler.toml`، و`tests/helpers/d1.mjs`، و`tests/access/schema.test.mjs`

**الواجهات:**
- تُنتج: `createTestDb(): D1Like`. فيه `prepare(sql).bind(...args)`، ومنه `.first()` و`.all()` (تُعيد `{results}`) و`.run()` (تُعيد `{meta:{changes,last_row_id}}`)، وفيه `db.batch([stmts])`. يطبّق `migrations/*.sql` بالترتيب على `new DatabaseSync(':memory:')`.

**المخطّط (حرفيًّا في الأسماء، والأوقات بالميلّي ثانية منذ epoch):**
- `users`:
  - `id INTEGER PRIMARY KEY`
  - `email TEXT NOT NULL UNIQUE COLLATE NOCASE`
  - `name TEXT NOT NULL`
  - `password_hash TEXT NOT NULL`
  - `packages TEXT NOT NULL DEFAULT '[]'` (مصفوفة JSON)
  - `is_admin INTEGER NOT NULL DEFAULT 0`
  - `disabled INTEGER NOT NULL DEFAULT 0`
  - `expires_at INTEGER`
  - `created_at INTEGER NOT NULL`
  - `last_login_at INTEGER`
  - `last_login_where TEXT`
- `sessions`:
  - `id TEXT PRIMARY KEY` (hex تجزئة الرمز)
  - `user_id INTEGER NOT NULL REFERENCES users(id)`
  - `created_at`، و`expires_at`، و`last_seen_at` (كلّها `INTEGER NOT NULL`)
  - `ip TEXT`، و`country TEXT`، و`city TEXT`، و`device TEXT`
  - فهرس على `user_id`
- `login_log`:
  - `id INTEGER PRIMARY KEY`
  - `at INTEGER NOT NULL`
  - `user_id INTEGER`
  - `email TEXT NOT NULL`
  - `result TEXT NOT NULL`، وقيمه: `ok`، `bad`، `limited`، `inactive`
  - `ip`، `country`، `city`، `device`
  - فهارس على `(email,at)`، و`(ip,at)`، و`(user_id,at)`
- `page_views`:
  - `id INTEGER PRIMARY KEY`
  - `at INTEGER NOT NULL`
  - `user_id INTEGER NOT NULL`
  - `path TEXT NOT NULL`
  - فهرس على `(user_id,at)`

**`wrangler.toml`:**
- `name = "ghars-teacher-guide"`
- `pages_build_output_dir = "."`
- `compatibility_date = "2026-12-01"`
- `[[d1_databases]]` فيه `binding = "DB"` و`database_name = "ghars-auth"` و`database_id = "TBD-TASK-14"`. والقيمة الأخيرة عمدًا، فهي تُملأ في المهمّة ١٤ قبل أيّ رفع.

- [ ] **الخطوة ١:** اكتب `tests/access/schema.test.mjs`:
  - `test('migration creates the four tables')`: تتحقّق أنّ `SELECT name FROM sqlite_master WHERE type='table'` يتضمّن الأربعة.
  - `test('email is unique case-insensitively')`: تُدخل `a@x.com` ثمّ `A@X.com`، فيُرمى خطأ UNIQUE.
- [ ] **الخطوة ٢:** شغّل `node --test tests/access/schema.test.mjs`. المتوقَّع: فشل، لأنّ `createTestDb` غير موجود.
- [ ] **الخطوة ٣:** اكتب الترحيل والمحاكي و`wrangler.toml`.
- [ ] **الخطوة ٤:** شغّل الاختبار نفسه. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** أودِع: `git add migrations wrangler.toml tests/helpers tests/access/schema.test.mjs && git commit -m "الدخول: مخطّط D1 ومحاكٍ له للاختبار"`

### المهمّة ٢: التجزئة والرموز

**الملفّات:**
- إنشاء: `server/crypto.js`، و`tests/access/crypto.test.mjs`

**الواجهات (تُنتجها):**
- `hashPassword(pw: string): Promise<string>`
- `verifyPassword(pw: string, stored: string): Promise<boolean>`: المقارنة بزمن ثابت، وأيّ صيغة غير صحيحة تُعيد `false` ولا ترمي خطأ.
- `randomToken(bytes = 32): string`: ‏base64url بلا `=`.
- `sha256Hex(s: string): Promise<string>`
- `generatePassword(): string`: ١٦ حرفًا من `ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789`، باختيار غير منحاز (`crypto.getRandomValues` مع الرفض).
- `DUMMY_HASH: string`: تجزئة ثابتة يستعملها الدخول حين لا يوجد البريد، ليتساوى الزمن.

- [ ] **الخطوة ١:** اكتب الاختبارات:
  - `round trip`: صحيح ← `true`، وخاطئ ← `false`.
  - `format`: يطابق `/^pbkdf2\$100000\$[A-Za-z0-9+/=]+\$[A-Za-z0-9+/=]+$/`.
  - `same password different salts`: تجزئتان مختلفتان.
  - `verify malformed returns false`: لـ`'x'` ولـ`'pbkdf2$1$a$b'`.
  - `token length`: ‏`randomToken().length === 43`.
  - `generatePassword alphabet and length`.
- [ ] **الخطوة ٢:** شغّل الاختبارات. المتوقَّع: FAIL.
- [ ] **الخطوة ٣:** نفّذ `server/crypto.js` بـ`crypto.subtle`، أي `importKey('raw')` ثمّ `deriveBits` بطول ٢٥٦ بت.
- [ ] **الخطوة ٤:** شغّل الاختبارات. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** أودِع: «الدخول: تجزئة PBKDF2 والرموز».

### المهمّة ٣: خريطة الحِزم (الزاحف والتحقّق)

**الملفّات:**
- إنشاء:
  - `access/rules.json`
  - `tools/access/build-packages.mjs`
  - `access/packages.js` (مولَّد)
  - `tests/access/build-packages.test.mjs`
  - `tests/fixtures/site/`: موقع مصغّر فيه:
    - `index.html`
    - `unit-a.html` ← يربط `a-lesson.html` و`img/a.webp` و`shared.css`
    - `unit-b.html`
    - `orphan.html`
    - `x.js` فيه سلسلة نصّيّة `'img/fromjs.webp'`
    - `shared.css` فيه `url(img/bg.webp)`

**الواجهات (تُنتجها):**
- `extractRefs(text: string, fromPath: string): string[]`: مسارات مطلقة تبدأ بـ`/`، مفكوكة الترميز، بلا `?` ولا `#`.
  - تقرأ: `href`، و`src`، و`srcset` (كلّ عناصره)، و`poster`، و`data-src`، و`data-bg`، و`url(...)` في CSS.
  - وتقرأ السلاسل النصّيّة المنتهية بـ`.html|.css|.js|.webp|.png|.jpg|.jpeg|.svg|.gif|.mp3|.m4a|.mp4|.pdf|.woff2|.json`.
  - تتجاهل `http:`، و`https:`، و`data:`، و`mailto:`، و`#`.
- `buildMap({files: Set<string>, readFile: (p)=>string, rules}): Record<string,string[]>`
- `checkMap(map, {files, readFile, rules}): {unassigned: string[], breaks: Array<{pkg, page, ref}>}`
- **سطر الأوامر:**
  - `node tools/access/build-packages.mjs`: يكتب `access/packages.js`.
  - `node tools/access/build-packages.mjs --check`: يطبع التقريرين، ويخرج بـ1 إن كانت الخريطة المحفوظة قديمة، أو وُجد أيّ كسر في `breaks`.
  - قائمة الملفّات هي `git ls-files`.

**صيغة `access/rules.json`:**
```json
{ "packages": {
    "shared":   { "globs": ["/assets/*.woff2","/brand/**","/icons/**","/tab-icons/**","/favicon.*","/apple-touch-icon.png","/manifest.json","/app.css","/app.js","/gq-redesign-v7.*","/corner-cards-runtime.js","/materials-library.*","/assets/lesson-v2/*.css","/assets/lesson-v2/*.js","/assets/access/locks.js"] },
    "platform": { "seeds": ["/index.html","/intro-guide.html","/khizanat-almuallima.html","/namathij-almuallima.html","/fahras-ahadith.html","/fahras-ayat.html","/fahras-tarbawi.html","/adawat-*.html"],
                  "globs": ["/index.html","/intro-guide.html","/intro-assets/**","/khizanat-almuallima.html","/namathij-almuallima.html","/namathij-data.js","/fahras-*.html","/adawat-*.html"], "adoptHtml": false },
    "ln":  { "seeds": ["/unit-layl-nahar.html","/guide.html","/sijil-layl-nahar.html"], "globs": ["/ln-*","/unit-layl-nahar.html","/sijil-layl-nahar.html","/guide.html","/layl-manzuma.html"] },
    "fam": { "seeds": ["/unit-family.html","/sijil-family.html"], "globs": ["/fam-*","/family-*","/unit-family.html","/sijil-family.html"] },
    "mk":  { "seeds": ["/unit-maskan.html","/sijil-maskan.html"], "globs": ["/mk-*","/unit-maskan.html","/sijil-maskan.html"] },
    "am":  { "seeds": ["/unit-makhluq.html","/sijil-makhluq.html"], "globs": ["/am-*","/unit-makhluq.html","/sijil-makhluq.html"] },
    "amn": { "seeds": ["/unit-mumin.html","/sijil-amn.html"], "globs": ["/amn-*","/unit-mumin.html","/sijil-amn.html"] } },
  "allOnly": ["/_*","/_*/**","/trial/**","/tools/**","/docs/**","/demos/**","/tests/**","/server/**","/functions/**","/migrations/**","/access/**","/lumen-test/**","/units-source/**","/*.md","/*.txt","/*.json","/*.toml","/*.sha256","/admin.html","/assets/access/admin.js"] }
```
- `*` لا يعبر `/`، و`**` يعبره.
- **أنماط الحِزم تغلب `allOnly`.**
- `allOnly` تُستثنى من تقرير «بلا حزمة»، ولا تدخل الخريطة.
- `/manifest.json` في `shared`، والقاعدة الأخصّ تغلب `/*.json`.

**الخوارزميّة (هذا ما لا يحدّده التوقيع):**
1. لكلّ ملفّ: الحِزم التي تطابقه أنماطها.
2. لكلّ حزمة لها `seeds`: زحف بالعرض (BFS) من بذورها.
   - **الملفّ غير HTML** الذي تشير إليه صفحة أو ملفّ CSS/JS من الحزمة: يُضاف للحزمة. وملفّات CSS/JS تُزحف بدورها.
   - **صفحة HTML:** تُضاف ويُكمَل منها، بثلاثة شروط:
     - `adoptHtml !== false`
     - ولا تطابقها أنماط حزمة أخرى
     - ولا تقع في `allOnly`
3. الملفّ قد يكون في أكثر من حزمة، والمصفوفة مرتّبة.
4. **الإخراج:** `export default {...}`، مفاتيحه مرتّبة، بلا ملفّات `shared` (هذه تُفحص بالأنماط في `server/access.js` لتصغير الملفّ). وتُصدَّر الأنماط أيضًا: `export const rules = {...}`.

**`checkMap`:**
- `unassigned`: ملفّ متتبَّع لا حزمة له ولا يقع في `allOnly`.
- `breaks`: صفحة في الحزمة P تشير إلى ملفّ موجود، لا يملكه P ولا `shared`.

- [ ] **الخطوة ١:** اكتب الاختبارات على الموقع المصغّر:
  - `extractRefs resolves relative and strips query`: ‏`src="img/a.webp?v=1"` من `/x/p.html` تصير `/x/img/a.webp`.
  - `extractRefs reads srcset, css url(), and js string literals`
  - `extractRefs decodes arabic`: ‏`href="%D9%85%D9%84%D9%81%D8%A7%D8%AA/a.pdf"` تصير `/ملفات/a.pdf`.
  - `unit crawl adopts linked lesson page and its image`: ‏`/a-lesson.html` و`/img/a.webp` في `a`.
  - `platform does not adopt html`: ‏`index.html` يربط `orphan.html`، فلا يدخل `platform`.
  - `page owned by another package's globs is not adopted`
  - `check reports unassigned orphan and cross-package break`
- [ ] **الخطوة ٢:** شغّل الاختبارات. المتوقَّع: FAIL.
- [ ] **الخطوة ٣:** نفّذ الأداة.
- [ ] **الخطوة ٤:** شغّل الاختبارات. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** شغّل الأداة على الموقع الحقيقيّ، ثمّ `--check`. وعدّل `rules.json` (الأنماط والبذور فقط) حتى:
  - تصير `breaks` لـ`ln` و`platform` **صفرًا**.
  - تخلو `unassigned` من أيّ ملفّ يحتاجه حساب قطر.

  ثمّ اكتب في رسالة الإيداع عدد `unassigned` وأمثلة منها. **قيد:** ممنوع إدخال `/assets/**` كلّه أو `/units-art/**` كلّه في `shared`.
- [ ] **الخطوة ٦:** أودِع «الدخول: خريطة الحِزم وأداة التحقّق».

### المهمّة ٤: قرار الوصول للمسار

**الملفّات:**
- إنشاء: `server/access.js`، و`tests/access/access.test.mjs`

**الواجهات:**
- تستهلك: `access/packages.js` (الافتراضيّ + `rules`).
- تُنتج:
  - `normalizePath(pathname: string, map?): string`:
    - فكّ الترميز.
    - `'/'` ← `'/index.html'`
    - ما ينتهي بـ`/` ← `+ 'index.html'`
    - مسار بلا امتداد، إن كان `p + '.html'` في الخريطة أو في الأنماط ← `p + '.html'`
  - `ALIASES = {'/الدليل':'/guide.html','/التعريفي':'/intro-guide.html'}`، وتُفحص بعد التطبيع.
  - `isPublic(path): boolean`. المسارات العامّة بالضبط:
    - `/login`، و`/login.html`، و`/api/login`
    - `/assets/access/login.css`، و`/assets/access/login.js`
    - `/brand/logo-ghars.webp`
    - `/assets/AlAwwal-Regular.woff2`، و`/assets/AlAwwal-Bold.woff2`
    - ما يطابق `/^\/assets\/unit-photo\/[a-z]+-card\.webp$/`
    - `/favicon.ico`، و`/favicon.svg`
    - `/sw.js`، و`/trial/sw.js`
  - `isAdminPath(path): boolean`: ‏`/admin`، و`/admin.html`، و`/assets/access/admin.js`، و`/api/admin/` وما تحته.
  - `packagesFor(path): string[]`: الخريطة، ثمّ `'shared'` إن طابق أنماطها.
  - `canAccess(userPackages: string[], path): boolean`: ‏`all` ← `true`؛ وإلّا التقاطع مع `packagesFor` (و`shared` متاحة لكلّ مسجَّل).

*قرار المنفّذ الموثَّق:* صور البطاقات تُفتح بنمط دقيق في مكانها، ولا تُنسخ إلى `/_auth-assets/`. فالمواصفة تشترط ألّا يُفتح `assets/unit-photo/` كلّه، والنمط يحقّق ذلك بلا ملفّات مكرّرة.

- [ ] **الخطوة ١:** اكتب الاختبارات. أمثلتها من الخريطة الحقيقيّة، وكلّها بقيم مثبَّتة:
  - `root and dirs and extensionless`: ‏`'/'`، و`'/trial/'`، و`'/guide'`.
  - `arabic encoded path`
  - `aliases resolve to guide`: ‏`canAccess(['platform','ln'], normalize('/الدليل'))` ← `true`؛ و`canAccess(['fam'], …)` ← `false`.
  - `query strings ignored`: يحدث ذلك قبل access في الحارس عبر `URL.pathname`، فاختبره هنا بـ`normalizePath(new URL('https://h/a.webp?v=1').pathname)`.
  - `qatar sees ln and platform not mk or drafts`: ‏`/ln-allamni-lesson1.html` ← `true`؛ و`/mk-allamni-lesson1.html`، و`/_home-a.html`، و`/admin.html` ← `false`.
  - `unknown file is all-only`: ‏`/new-page.html` ← `false` لـ`['platform','ln']`، و`true` لـ`['all']`.
  - `shared font open to any package`
  - `public list exact`: ‏`/assets/unit-photo/layl-card.webp` عامّ؛ و`/assets/unit-photo/layl-lake.webp` غير عامّ.
- [ ] **الخطوة ٢:** شغّل. المتوقَّع: FAIL.
- [ ] **الخطوة ٣:** نفّذ. مطابقة الأنماط بتحويل glob إلى RegExp، مرّة واحدة عند التحميل.
- [ ] **الخطوة ٤:** شغّل. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** أودِع.

### المهمّة ٥: الجلسات

**الملفّات:**
- إنشاء: `server/session.js`، و`tests/access/session.test.mjs`

**الواجهات:**
- تستهلك: `randomToken`، و`sha256Hex`.
- تُنتج:
  - `SESSION_COOKIE = 'gh_sess'`، و`SESSION_MS = 14*24*3600*1000`
  - `normalizeEmail(s): string`
  - `createSession(db, userId, meta:{ip,country,city,device}, now=Date.now()): Promise<{cookie: string}>`
  - `readSession(db, cookieHeader: string|null, now=Date.now()): Promise<null | {sessionId, touch: boolean, user:{id,email,name,packages:string[],isAdmin:boolean}}>`:
    - `null` إن انتهت الجلسة، أو كان الحساب `disabled=1`، أو كان `expires_at` ليس null وهو ≤ `now`.
    - `touch = now - last_seen_at > 5*60*1000`.
  - `touchSession(db, sessionId, now)`
  - `destroySession(db, cookieHeader)`
  - `destroyUserSessions(db, userId)`
  - `clearCookie(): string`

- [ ] **الخطوة ١:** اكتب الاختبارات (على `createTestDb` ومستخدم مُدرَج مباشرة):
  - `create then read returns user with parsed packages`
  - `cookie attributes exact`: يحتوي `HttpOnly`، و`Secure`، و`SameSite=Lax`، و`Path=/`، و`Max-Age=1209600`.
  - `stored id is hash not raw token`
  - `expired session → null`
  - `disabled user → null`
  - `account expires_at in past → null`
  - `destroyUserSessions logs out all devices`
  - `garbage cookie → null`
  - `normalizeEmail(' Ali@X.com ') === 'ali@x.com'`
- [ ] **الخطوة ٢:** شغّل. المتوقَّع: FAIL.
- [ ] **الخطوة ٣:** نفّذ. القراءة باستعلام واحد بـJOIN بين `sessions` و`users`.
- [ ] **الخطوة ٤:** شغّل. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** أودِع.

### المهمّة ٦: السجلّات والحدّ وأدوات HTTP

**الملفّات:**
- إنشاء: `server/log.js`، و`server/http.js`، و`tests/access/log.test.mjs`، و`tests/access/http.test.mjs`

**الواجهات (تُنتجها):**
- `deviceLabel(ua: string): string`: من نوعين (النظام · المتصفّح).
  - النظام: `iPhone`، `iPad`، `Android`، `Windows`، `Mac`، `Linux`، وإلّا `جهاز آخر`.
  - المتصفّح: `Edge`، `Chrome`، `Safari`، `Firefox`، وإلّا `متصفّح آخر`.
  - مثال: `"iPhone · Safari"`.
- `logLogin(db, {at,userId,email,result,ip,country,city,device})`
- `isLimited(db, email, ip, now): Promise<boolean>`: ≥١٠ صفوف `result IN ('bad','limited')` للبريد أو للـIP في آخر ٩٠٠٠٠٠ ms.
- `logPageView(db, userId, path, now)`
- `purgeOld(db, now)`: يحذف `login_log` و`page_views` الأقدم من ٩٠ يومًا، والجلسات المنتهية.
- `shareAlert(db, userId, now): Promise<boolean>`: في دخولات `ok` خلال ٢٤ ساعة، `COUNT(DISTINCT device) > 3` أو `COUNT(DISTINCT country) >= 2`.
- `json(data, status=200, headers={}): Response`: مع `Cache-Control: no-store`.
- `sameOrigin(request): boolean`: الطلبات غير GET/HEAD تتطلّب `Origin === new URL(request.url).origin`، و`Content-Type` يبدأ بـ`application/json`.
- `safeNext(next: unknown): string`: يقبل فقط ما يبدأ بـ`/` ولا يبدأ بـ`//` ولا بـ`/\`، ولا يحتوي `\r` ولا `\n`. وإلّا `'/'`.
- `clientMeta(request): {ip, country, city, device}`: من `CF-Connecting-IP`، و`request.cf?.country`، و`request.cf?.city`، و`deviceLabel(User-Agent)`.

- [ ] **الخطوة ١:** اكتب الاختبارات:
  - `deviceLabel` على ٤ سلاسل UA حقيقيّة: iPhone Safari، وAndroid Chrome، وWindows Edge، وMac Safari.
  - `isLimited true at 10 failures by email, false at 9, false after 15 min`، ومثله `by ip`.
  - `purgeOld keeps 89-day row and deletes 91-day row`
  - `shareAlert true for 4 devices, true for 2 countries, false for 3 devices same country`
  - `safeNext`: ‏`'/ln-program.html?x=1'` تبقى كما هي؛ و`'//evil.com'`، و`'/\\evil.com'`، و`'https://evil.com'`، و`null`، و`'ln.html'` تصير كلّها `'/'`.
  - `sameOrigin`: يرفض Origin مختلفًا، ويرفض `text/plain`، ويقبل GET دائمًا.
- [ ] **الخطوة ٢:** شغّل. المتوقَّع: FAIL.
- [ ] **الخطوة ٣:** نفّذ.
- [ ] **الخطوة ٤:** شغّل. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** أودِع.

### المهمّة ٧: الحارس

**الملفّات:**
- إنشاء: `functions/_middleware.js`، و`tests/access/middleware.test.mjs`

**الواجهات:**
- تستهلك: المهامّ ٤ و٥ و٦.
- تُنتج: `onRequest(context)`، و`context.data.user` للدوالّ اللاحقة.

**التسلسل:**
1. `path = normalizePath(new URL(request.url).pathname)`، ثمّ `target = ALIASES[path] ?? path`.
2. إن كان `path` هو `/login` أو `/login.html` ومعه جلسة صالحة ← 302 إلى `/`.
3. `isPublic(path)` ← `next()`. ولصفحة الدخول تُضاف `Cache-Control: no-store`.
4. `readSession`:
   - إن كان `null` والطلب «صفحة» (`Accept` يحتوي `text/html`، أو `target` ينتهي بـ`.html`) ← 302 إلى `/login?next=` + `encodeURIComponent(pathname+search)`.
   - إن كان `null` وغير صفحة ← 401 فارغ.
5. إن كان `touch` ← `waitUntil(touchSession)`.
6. `isAdminPath(path) && !user.isAdmin`، أو `!canAccess(user.packages, target)`:
   - طلب صفحة ← محتوى `env.ASSETS.fetch(new URL('/no-access.html', request.url))` بحالة 403.
   - غير ذلك ← 403 فارغ.
7. `res = await next()`. ثمّ يُنسخ كـ`new Response(res.body, res)`، وتُضبط `Cache-Control` و`Vary: Cookie` حسب القيود العامّة.
8. إن كان `target` ينتهي بـ`.html` و`res.status === 200` ← `waitUntil(logPageView)`.

**الاختبار:** يُستدعى `onRequest` بسياق مصنوع:
- `request`
- `env.DB = createTestDb()`
- `env.ASSETS.fetch` تُعيد `Response('NOACCESS')`
- `next` تُعيد `Response('OK',{headers:{'Cache-Control':'public, max-age=604800'}})`
- `waitUntil` تجمع الوعود.

- [ ] **الخطوة ١:** اكتب الاختبارات:
  - `anonymous page → 302 to /login?next=%2Fln-program.html%3Fa%3D1`
  - `anonymous image → 401`
  - `public login and card image pass without session`
  - `qatar session: ln page 200 with private no-store and Vary Cookie`
  - `qatar session: mk page → 403 body NOACCESS`
  - `qatar session: /admin.html → 403`
  - `disabled mid-session → next request redirected to login`
  - `alias /الدليل allowed for ln`
  - `html view logged once; image view not logged`
  - `logged-in user opening /login → 302 /`
- [ ] **الخطوة ٢:** شغّل. المتوقَّع: FAIL.
- [ ] **الخطوة ٣:** نفّذ.
- [ ] **الخطوة ٤:** شغّل. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** أودِع.

### المهمّة ٨: الدخول والخروج و`/api/me`

**الملفّات:**
- إنشاء: `functions/api/login.js` (`onRequestPost`)، و`functions/api/logout.js` (`onRequestPost`)، و`functions/logout.js` (`onRequestGet`)، و`functions/api/me.js` (`onRequestGet`)، و`tools/access/create-admin.mjs` (واجهته في المهمّة ١٤، وتُكتب هنا لأنّ المهمّة ٩ تحتاجه محلّيًّا)، و`tests/access/login.test.mjs`

**الواجهات:**
- `POST /api/login`، والجسم JSON `{email, password, next}`. الردود:
  - `200 {ok:true, next: safeNext(next)}` مع `Set-Cookie`.
  - `401 {ok:false, error:'bad'}`
  - `403 {ok:false, error:'inactive'}`: فقط إن صحّت كلمة المرور والحساب موقوف أو منتهٍ.
  - `429 {ok:false, error:'limited'}`
  - `400 {ok:false, error:'bad'}` لجسم غير صالح.
  - ويُرفض بـ`403` إن فشل `sameOrigin`.
- **الترتيب:**
  1. `sameOrigin`.
  2. `isLimited` ← تسجيل `limited`، ثمّ 429.
  3. جلب المستخدم بالبريد المطبَّع.
  4. `verifyPassword`، مع `DUMMY_HASH` إن لم يوجد المستخدم.
  5. إن فشل ← تسجيل `bad`، ثمّ 401.
  6. إن كان موقوفًا أو منتهيًا ← تسجيل `inactive`، ثمّ 403.
  7. وإلّا:
     - `createSession`
     - تحديث `last_login_at` و`last_login_where` (`"<المدينة>، <الدولة>"`)
     - تسجيل `ok`
     - `waitUntil(purgeOld)`
     - ثمّ 200.
- **الخروج:**
  - `POST /api/logout`: `destroySession` + `clearCookie` ← `{ok:true}`.
  - `GET /logout`: الشيء نفسه، ثمّ 302 إلى `/login`.
- `GET /api/me` ← `{email, name, packages, isAdmin}` من `context.data.user`.

- [ ] **الخطوة ١:** اكتب الاختبارات:
  - `correct login sets cookie and returns safe next`
  - `next=//evil.com → '/'`
  - `wrong password → 401 bad and logged`
  - `unknown email → 401 bad`
  - `uppercase email with spaces logs in`
  - `11th attempt → 429 limited`
  - `disabled with right password → 403 inactive`
  - `cross-origin POST → 403`
  - `logout deletes session row`
  - `me returns packages`
- [ ] **الخطوة ٢:** شغّل. المتوقَّع: FAIL.
- [ ] **الخطوة ٣:** نفّذ.
- [ ] **الخطوة ٤:** شغّل. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** أودِع.

### المهمّة ٩: شاشة الدخول وصفحة «غير متاح»

**الملفّات:**
- إنشاء: `login.html`، و`assets/access/login.css`، و`assets/access/login.js`، و`no-access.html`
- المرجع: `_login/h2-jidar.html`، و`_login/shared.css`، و`_login/units.js`، و`_login/form.js`

**المطلوب:**
- **مطابقة `_login/h2-jidar.html` بصريًّا كما اعتُمد:**
  - الشعار مع «دليل المعلّمة».
  - «غرس القيم» و«القيم» بتدرّج ذهبيّ.
  - «من هدايات الوحي إلى حياة الطفل».
  - الجدار بأربعة صفوف، مدد دورتها ٣٠٠ و٣٤٠ و٢٨٠ و٣٦٠ ثانية، ويتوقّف عند المرور.
  - السلوك على الجوال كما في المرجع.
- **كلّ الروابط مطلقة** (`/assets/...`، `/brand/...`)، ولا يُستعمل إلّا ما في `isPublic`.
- **أسماء الوحدات الثماني عشرة وترتيبها** تُنسخ حرفيًّا من عناوين `h4` في بطاقات `index.html` وأرقامها في `card-num`، لا من `_login/units.js`.
- **`login.js`:**
  - يرسل `fetch('/api/login', {method:'POST', headers:{'Content-Type':'application/json'}, body})`.
  - `next` من `location.search`.
  - النجاح: علامة الصحّ، ثمّ `location.replace(res.next)` بعد ٤٥٠ms.
  - `bad`: هزّة + النصّ الثابت.
  - `inactive` و`limited`: نصّاهما الثابتان.
  - خطأ الشبكة: «تعذّر الاتصال، أعيدي المحاولة».
  - إظهار كلمة المرور يبقى كما في `form.js`.
- **`no-access.html`:**
  - عاجيّ، والشعار، والعنوان الثابت.
  - سطر: «إن احتجتِ هذا المحتوى فتواصلي مع الإدارة».
  - زرّ غابيّ «العودة إلى الرئيسيّة» (`/`)، ورابط «خروج» (`/logout`).
  - يعتمد `login.css` فقط.
- `prefers-reduced-motion`: الجدار ساكن.

- [ ] **الخطوة ١:** جهّز القاعدة المحلّيّة: `npx wrangler@4 d1 migrations apply ghars-auth --local`، ثمّ حساب اختبار بـ`node tools/access/create-admin.mjs <email> <name> --local`. شغّل بعدها `npx wrangler@4 pages dev . --port 8788` (يقرأ `wrangler.toml`، والمحلّيّة لا تحتاج `database_id` حقيقيًّا).
- [ ] **الخطوة ٢:** تحقّق في المتصفّح:
  - `/ln-program.html` ← يحوّل إلى `/login?next=…`.
  - الشكل يطابق المرجع على ١٤٤٠×٩٠٠ وعلى الجوال.
  - الدخول الخاطئ يهزّ النموذج، والصحيح يعيد إلى `next`.
  - `/mk-program.html` لحساب `ln` يعرض «غير متاح» بحالة 403.
  - لا أخطاء في الكونسول، ولا طلب ممنوع في الشبكة على صفحة الدخول.
- [ ] **الخطوة ٣:** أودِع مع لقطتين.

### المهمّة ١٠: الوحدات المقفلة في الرئيسيّة

**الملفّات:**
- إنشاء: `assets/access/locks.js`
- تعديل: `index.html` (سطر `<script src="assets/access/locks.js" defer>` قبل `</body>`)، و`brand/guide-icons.js` (رمز `lock`)

**الواجهات:**
- تستهلك: `GET /api/me`.
- خريطة ثابتة في `locks.js`:
  ```
  UNIT_PKG = {'unit-layl-nahar.html':'ln','unit-family.html':'fam','unit-maskan.html':'mk','unit-makhluq.html':'am','unit-mumin.html':'amn'}
  ```

**المطلوب:**
- إن لم يملك المستخدم `all` ولا حزمة الوحدة، فلكلّ `a.card[href]` تلك وحدتها:
  - تُضاف `is-locked`، و`aria-disabled="true"`، و`tabindex="-1"`.
  - يُمنع النقر.
  - تُضاف شارة بنمط `soon-badge` القائم: رمز القفل + «قريبًا».
  - تُستبدل «افتحي الدليل» بـ«قريبًا».
- كلّ رابط آخر في الصفحة إلى تلك الصفحات (القائمة والفوتر) يُعطَّل بالطريقة نفسها، بلا شارة.
- **الصورة تبقى بألوانها كاملة:** ممنوع `filter: grayscale` وممنوع تعتيم الصورة. ويُتحقَّق أنّ `.card.upcoming` القائمة لا تفعل ذلك. فإن كانت تفعل فلا تُستعمل لـ`is-locked`.
- **رمز `lock`:**
  - يُرسم بأسلوب رموز الملفّ القائمة نفسه، بالسماكة والأطراف والإطار نفسها.
  - لا قفل كرتونيّ.
  - يُعرض عبر `ghIconSVG('lock')`.
  - يُعرض على المستخدمة في لقطة قبل الإيداع، لأنّ الرموز تُعتمد بعيّنة.
- إن فشل `/api/me` لا يُقفل شيء، فالحماية الفعليّة في الحارس.

- [ ] **الخطوة ١:** نفّذ.
- [ ] **الخطوة ٢:** تحقّق محلّيًّا بحساب `["platform","ln"]`:
  - أربع بطاقات مقفلة ملوّنة، والليل والنهار مفتوحة.
  - النقر على المقفلة لا يفعل شيئًا.
  - فتح `/unit-family.html` مباشرة ← 403.
  - بحساب `all` لا قفل إطلاقًا.
  - لقطة.
- [ ] **الخطوة ٣:** أودِع.

### المهمّة ١١: واجهة الإدارة (API)

**الملفّات:**
- إنشاء:
  - `functions/api/admin/users.js` (GET، POST)
  - `functions/api/admin/users/[id].js` (PATCH)
  - `functions/api/admin/users/[id]/[action].js`، وفيه:
    - POST `reset-password`
    - GET `activity`
    - DELETE `sessions`
  - `functions/api/admin/sessions/[id].js` (DELETE)
  - `tests/access/admin.test.mjs`
- الحارس يفرض `isAdmin` على `/api/admin/`. وكلّ دالّة تفحص `sameOrigin` لغير GET.

**الواجهات (بالضبط):**
- `GET /api/admin/users` ← `[{id,email,name,packages,isAdmin,disabled,expiresAt,createdAt,lastLoginAt,lastLoginWhere,activeSessions,shareAlert}]`، مرتّبة بـ`created_at DESC`.
- `POST /api/admin/users`:
  - الجسم: `{email,name,packages,expiresAt:null|number,isAdmin:false}`.
  - يُعيد `{user, password}`، وكلمة المرور من `generatePassword()` تُعاد هنا فقط.
  - الحِزم تُقبل فقط من `platform`، `ln`، `fam`، `mk`، `am`، `amn`، `all`، وإلّا 400.
  - البريد المكرّر ← 409.
- `PATCH /api/admin/users/:id`:
  - الحقول: `{name?,packages?,expiresAt?,disabled?,isAdmin?}`.
  - تغيير `disabled` إلى `true`، أو تغيير `expiresAt` إلى ماضٍ ← `destroyUserSessions`.
  - **الإدارة لا توقف حسابها، ولا تنزع إدارتها** ← 400 `{error:'self'}`.
- `POST /api/admin/users/:id/reset-password` ← `{password}` + `destroyUserSessions`.
- `GET /api/admin/users/:id/activity` ← ثلاثة أجزاء:
  - `logins`: آخر ٥٠ من `login_log`.
  - `sessions`: النشطة، كلّ منها `{id,device,country,city,ip,createdAt,lastSeenAt}`. و`id` هنا هو تجزئة الجلسة، ولا يُعاد الرمز أبدًا.
  - `pages`: ‏`{path,count,lastAt}`، مرتّبة بالعدد، حدّها ١٠٠.
- `DELETE /api/admin/users/:id/sessions` و`DELETE /api/admin/sessions/:id` ← `{ok:true}`.

- [ ] **الخطوة ١:** اكتب الاختبارات:
  - `create returns one-time password that verifies`
  - `invalid package → 400`
  - `duplicate email (case) → 409`
  - `disable kicks sessions`
  - `self-disable → 400 self`
  - `reset password kicks sessions and old password fails`
  - `activity never exposes raw token`
  - `delete one session leaves others`
  - `non-admin → 403` (عبر الحارس)
  - `cross-origin PATCH → 403`
- [ ] **الخطوة ٢:** شغّل. المتوقَّع: FAIL.
- [ ] **الخطوة ٣:** نفّذ.
- [ ] **الخطوة ٤:** شغّل. المتوقَّع: PASS.
- [ ] **الخطوة ٥:** أودِع.

### المهمّة ١٢: صفحة الإدارة

**الملفّات:**
- إنشاء: `admin.html`، و`assets/access/admin.js`

**المطلوب (وظيفيّة بسيطة، بهويّة غرس):**
- **جدول الحسابات:** الاسم، والبريد، والحِزم بأسمائها العربيّة، والانتهاء، والحالة، وآخر دخول ومكانه. وشارة «تحقّقي» إن كان `shareAlert`.
- **نموذج «حساب جديد»:**
  - الاسم، والبريد، ومربّعات اختيار الحِزم، وتاريخ انتهاء اختياريّ.
  - التاريخ يتحوّل إلى `Date.parse(d+'T23:59:59+03:00')`.
  - بعد الإنشاء تظهر كلمة المرور مرّة واحدة، مع زرّ «نسخ» وتنبيه «لن تظهر مرّة أخرى».
- **أسماء الحِزم:**
  - `platform`: «المنصّة: الرئيسيّة والدليل التعريفيّ والخزانة والفهارس والأدوات»
  - `ln`: «الليل والنهار»
  - `fam`: «نعمة العائلة»
  - `mk`: «نعمة المسكن»
  - `am`: «أنا مخلوق»
  - `amn`: «أنا مؤمن»
  - `all`: «كلّ شيء (للإدارة والمراجِعات)»
- **لوحة كلّ حساب** (تفتح بالنقر):
  - تعديل الحِزم والانتهاء.
  - «إيقاف» و«تفعيل».
  - «إعادة تعيين كلمة المرور» (تُعرض مرّة واحدة).
  - «الأجهزة الداخلة الآن»: لكلّ جهاز «إخراج هذا الجهاز»، ومعها «إخراج الكلّ».
  - سجلّ الدخول: آخر ٥٠.
  - الصفحات المفتوحة مع عددها.
- **التأكيد:** كلّ إيقاف أو إخراج أو إعادة تعيين يمرّ بـ`confirm()` بنصّ عربيّ.

- [ ] **الخطوة ١:** نفّذ.
- [ ] **الخطوة ٢:** تحقّق محلّيًّا بحساب إدارة:
  1. إنشاء حساب قطر.
  2. الدخول به في نافذة خاصّة.
  3. ظهور جهازه في «الأجهزة الداخلة الآن».
  4. إيقافه، فتُحوِّل نافذته الخاصّة إلى الدخول في طلبها التالي.
  5. لقطة.
- [ ] **الخطوة ٣:** أودِع.

### المهمّة ١٣: إيقاف العمل بلا إنترنت وتعديل `_headers`

**الملفّات:**
- تعديل: `sw.js`، و`trial/sw.js`، و`app.js:263`، و`assets/lesson-v2/unit.js:46`، و`trial/app.js:242`، و`trial/index.html:120`، و`_headers`

**المطلوب:**
- `sw.js` و`trial/sw.js` يصيران حرفيًّا:
```js
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const k of await caches.keys())await caches.delete(k);
  await self.registration.unregister();
  for(const c of await self.clients.matchAll({type:'window'}))c.navigate(c.url);
})()));
```
- **تُحذف أسطر `serviceWorker.register` الأربعة،** بعد التحقّق أوّلًا بـ`grep -rn "serviceWorker.register" --include=*.html --include=*.js . | grep -v "/_" | grep -v ".claude/"` ألّا مواضع غيرها.
  - إن وُجدت في مولِّد (`tools/`)، فيُعدَّل المولِّد كذلك.
- **في `_headers`:** كلّ `Cache-Control: public` يصير `private` بالقيم نفسها، ويُضاف:
  ```
  /sw.js
    Cache-Control: no-store
  ```
  ومثله `/trial/sw.js`.
  - CSP لا يتغيّر.

- [ ] **الخطوة ١:** نفّذ.
- [ ] **الخطوة ٢:** شغّل `grep -rn "serviceWorker.register" . --include=*.js --include=*.html | grep -v "/_\|.claude/\|tests/"`. المتوقَّع: لا نتيجة.
- [ ] **الخطوة ٣:** تحقّق محلّيًّا: افتح الموقع والـSW القديم مسجَّل، ثمّ أعد التحميل. المتوقَّع: `navigator.serviceWorker.getRegistrations()` فارغة، و`caches.keys()` فارغة.
- [ ] **الخطوة ٤:** أودِع.

### المهمّة ١٤: إعداد Cloudflare وأوّل حساب إدارة (تحتاج المستخدمة)

**الملفّات:**
- يُستعمل: `tools/access/create-admin.mjs` (كُتب في المهمّة ٨)
- تعديل: `wrangler.toml` (`database_id`)

**الواجهات:**
- `node tools/access/create-admin.mjs <email> <name> [--local]`:
  - يطبع كلمة المرور مرّة واحدة على الطرفيّة.
  - يكتب ملفّ SQL مؤقّتًا **في مجلّد scratchpad للجلسة، لا في المستودع**، فيه `INSERT` بحزم `["all"]` و`is_admin=1`.
  - يطبع أمر التنفيذ: `npx wrangler@4 d1 execute ghars-auth --remote --file <path>`.
  - يحذف الملفّ بعد التنفيذ.

- [ ] **الخطوة ١:** اطلب من المستخدمة تشغيل `npx wrangler@4 login` (يفتح متصفّحها). ولا تُدخِل أيّ بيانات اعتماد بنفسك.
- [ ] **الخطوة ٢:** `npx wrangler@4 d1 create ghars-auth`، ثمّ ضع `database_id` في `wrangler.toml`.
- [ ] **الخطوة ٣:** `npx wrangler@4 d1 migrations apply ghars-auth --remote`. المتوقَّع: ‏`0001_init.sql` ✅.
- [ ] **الخطوة ٤:** أنشئ حساب إدارة المستخدمة ببريدها. وتأخذ هي كلمة المرور من الطرفيّة، ولا تُكتب في المحادثة ولا في ملفّ.
- [ ] **الخطوة ٥:** أودِع `wrangler.toml`.

### المهمّة ١٥: التحقّق على المعاينة ثمّ الإطلاق (بموافقة المستخدمة في كلّ رفع)

- [ ] **الخطوة ١:** شغّل `node --test tests/` و`node tools/access/build-packages.mjs --check`. المتوقَّع: كلّها PASS، وصفر كسور.
- [ ] **الخطوة ٢: بعد موافقتها:** `git push -u origin auth-phase1`. فتبني Pages معاينة على `auth-phase1.ghars-teacher-guide.pages.dev`.
- [ ] **الخطوة ٣:** على المعاينة:
  - تحقّق بـcurl بلا كوكي على ١٠ مسارات (صفحات وصور وصوت وPDF من `ملفات/`):
    - الصفحات ← 302 إلى `/login`.
    - غيرها ← 401.
    - صفحة الدخول وصور البطاقات ← 200.
  - ثمّ في المتصفّح بحساب قطر:
    - تصفّح وحدة الليل والنهار كلّها (كلّ صفحات `ln-*` المرتبطة بـ`unit-layl-nahar.html`)، وتحقّق أنّ الشبكة تخلو من 403 و404.
    - المسوّدات و`mk-*` ← «غير متاح».
- [ ] **الخطوة ٤:** قِس عدد الطلبات لصفحة درس نموذجيّة، واكتبه للمستخدمة مع تقدير اليوم (حدّ الخطّة المجّانيّة ١٠٠ ألف).
- [ ] **الخطوة ٥: بعد موافقتها:** ادمج في `main` وارفع. ثمّ أعد خطوة curl على `ghars-teacher-guide.pages.dev`، وتأكّد أنّ github.io لم يتغيّر.
- [ ] **الخطوة ٦: بعد موافقتها:** فعّل قفل روابط المعاينة (Cloudflare Access على `*.ghars-teacher-guide.pages.dev`) من إعدادات المشروع، ثمّ تحقّق بـcurl:
  - رابط نشر قديم `<hash>.ghars-teacher-guide.pages.dev` ← صفحة Access.
  - الرابط الرئيسيّ ← لم يتأثّر.

  **إن لم يُغطِّ القفل روابط الإنتاج القديمة، فتوقّف وارجع إلى المستخدمة. لا حذف.**
- [ ] **الخطوة ٧:** حدّث الذاكرة (`backend-auth-plan.md`) بما اكتمل.
