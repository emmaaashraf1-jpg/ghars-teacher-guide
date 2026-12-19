// فحص ثابت لشاشة الدخول وصفحة «غير متاح»: كلّ ما تحمّله عامّ (isPublic)،
// ولا طلب خارجيّ ولا مسار نسبيّ، وأسماء الوحدات وترتيبها مطابقة لبطاقات index.html.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import map from '../../access/packages.js';
import { normalizePath, isPublic } from '../../server/access.js';

const root = fileURLToPath(new URL('../../', import.meta.url));
const read = (p) => readFileSync(root + p, 'utf8');

const FILES = {
  'login.html': read('login.html'),
  'no-access.html': read('no-access.html'),
  'assets/access/login.css': read('assets/access/login.css'),
  'assets/access/login.js': read('assets/access/login.js'),
};

// الاستثناء الخارجيّ الوحيد: سكربت Turnstile في login.html (Round 4).
const TURNSTILE_SRC = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=ghTsReady';
const SITEKEY = '0x4AAAAAAG3327AsVhsfGOLq';
const external = (name, u) => name === 'login.html' && u === TURNSTILE_SRC;

// روابط تنقّل (لا تُحمَّل مع الصفحة): مسموحة وإن لم تكن عامّة.
const NAV_OK = new Set(['/', '/logout']);

// يستخرج كلّ مرجع يحمّله الملفّ: src/href في HTML، وurl() في CSS،
// وكلّ نصّ حرفيّ يبدأ بـ / في JS (fetch والصور).
function refs(name, text) {
  const loads = [];
  const navs = [];
  if (name.endsWith('.html')) {
    for (const m of text.matchAll(/<a\b[^>]*\bhref\s*=\s*"([^"]*)"/gi)) navs.push(m[1]);
    for (const m of text.matchAll(/<(?:link|script|img|source|iframe|video|audio)\b[^>]*\b(?:src|href)\s*=\s*"([^"]*)"/gi)) loads.push(m[1]);
    for (const m of text.matchAll(/<form\b[^>]*\baction\s*=\s*"([^"]*)"/gi)) loads.push(m[1]);
    for (const m of text.matchAll(/url\(\s*['"]?([^'")]+)['"]?\s*\)/gi)) loads.push(m[1]);
  } else if (name.endsWith('.css')) {
    for (const m of text.matchAll(/url\(\s*['"]?([^'")]+)['"]?\s*\)/gi)) loads.push(m[1]);
    for (const m of text.matchAll(/@import\s+['"]([^'"]+)['"]/gi)) loads.push(m[1]);
  } else {
    // '/' وحده وجهة تنقّل بعد الدخول، لا ملفّ يُحمَّل.
    for (const m of text.matchAll(/['"`](\/[^'"`\s]*)['"`]/g)) (m[1] === '/' ? navs : loads).push(m[1]);
  }
  return { loads, navs };
}

const pathOf = (u) => u.split(/[?#]/)[0];

test('every loaded URL on the login and no-access pages is public', () => {
  let count = 0;
  for (const [name, text] of Object.entries(FILES)) {
    const { loads, navs } = refs(name, text);
    for (const u of loads) {
      if (external(name, u)) continue;
      count++;
      assert.ok(u.startsWith('/') && !u.startsWith('//'), `${name}: not an absolute same-site path: ${u}`);
      const p = normalizePath(pathOf(u), map);
      assert.ok(isPublic(p), `${name}: loads a non-public path: ${u} -> ${p}`);
    }
    for (const u of navs) {
      assert.ok(u.startsWith('/') && !u.startsWith('//'), `${name}: link is not absolute: ${u}`);
      const p = normalizePath(pathOf(u), map);
      assert.ok(NAV_OK.has(u) || isPublic(p), `${name}: unexpected link: ${u}`);
    }
  }
  assert.ok(count >= 25, 'the scan found too few URLs; the extractor is likely broken');
});

test('no external or protocol-relative references anywhere (except the Turnstile script)', () => {
  for (const [name, text] of Object.entries(FILES)) {
    const rest = name === 'login.html' ? text.split(TURNSTILE_SRC).join('') : text;
    assert.ok(!/https?:\/\//i.test(rest), `${name}: has an http(s) URL`);
    assert.ok(!/['"(]\/\/[a-z]/i.test(text), `${name}: has a protocol-relative URL`);
  }
});

test('no-access.html uses login.css only, and has its fixed texts and links', () => {
  const html = FILES['no-access.html'];
  const sheets = [...html.matchAll(/<link\b[^>]*rel="stylesheet"[^>]*href="([^"]*)"/gi)].map((m) => m[1]);
  assert.deepEqual(sheets, ['/assets/access/login.css']);
  assert.ok(!/<script\b/i.test(html), 'no scripts on the no-access page');
  assert.ok(html.includes('هذا المحتوى غير متاح لحسابك'));
  assert.ok(html.includes('إن احتجتِ هذا المحتوى فتواصلي مع الإدارة'));
  assert.match(html, /<a class="btn" href="\/">العودة إلى الرئيسيّة<\/a>/);
  assert.match(html, /<a [^>]*href="\/logout">خروج<\/a>/);
});

test('login.js carries the fixed messages and the API contract', () => {
  const js = FILES['assets/access/login.js'];
  for (const s of [
    'البريد أو كلمة المرور غير صحيحة',
    'محاولات كثيرة. انتظري ربع ساعة ثمّ أعيدي المحاولة',
    'تعذّر الاتصال، أعيدي المحاولة',
    'تعذّر التأكّد أنّك لستِ برنامجًا آليًّا، أعيدي المحاولة.',
    'خدمة التحقّق لا تستجيب الآن، أعيدي المحاولة بعد قليل.',
  ]) assert.ok(js.includes(s), `missing message: ${s}`);
  // L6: الخادم يجيب الحساب الموقوف كالكلمة الخاطئة، فلا رسالة خاصّة به.
  assert.ok(!js.includes('غير مفعّل') && !/inactive/.test(js), 'login.js must not special-case inactive');
  assert.match(js, /fetch\('\/api\/login', \{ method: 'POST', headers: \{ 'Content-Type': 'application\/json' \}/);
  assert.match(js, /location\.replace\(res\.next/);
  assert.match(js, /450/);
  const html = FILES['login.html'];
  assert.ok(html.replace(/<[^>]+>/g, '').includes('نسيتِ كلمة المرور؟ تواصلي مع الإدارة'));
});

test('wall units match the 18 unit books of the index.html shelf verbatim and in order', () => {
  const index = read('index.html');
  const cards = [...index.matchAll(/<figure class="bk mm" data-card data-k="[a-z]+" data-i="\d+" data-t="([^"]+)" data-h="[^"]*" data-n="([^"]+)"><img src="([^"]+)"/g)]
    .map((m) => [m[2], m[1], '/' + m[3]]);
  assert.equal(cards.length, 18);
  const js = FILES['assets/access/login.js'];
  const units = [...js.matchAll(/\['([^']+)', '([^']+)', '([^']+)'\]/g)].map((m) => [m[1], m[2], m[3]]);
  assert.deepEqual(units, cards);
});

test('reduced motion stops the wall', () => {
  const css = FILES['assets/access/login.css'];
  const block = css.slice(css.indexOf('@media (prefers-reduced-motion:reduce)'));
  assert.match(block, /\.wrow[^{]*\{animation:none/);
});

test('Round 4: login.html loads Turnstile once (async defer, explicit) and has a widget container before the button', () => {
  const html = FILES['login.html'];
  const tags = [...html.matchAll(/<script\b[^>]*src="https:\/\/challenges\.cloudflare\.com[^"]*"[^>]*>/g)].map((m) => m[0]);
  assert.equal(tags.length, 1);
  assert.ok(tags[0].includes(`src="${TURNSTILE_SRC.replace(/&/g, '&amp;')}"`) || tags[0].includes(`src="${TURNSTILE_SRC}"`), tags[0]);
  assert.match(tags[0], /\basync\b/);
  assert.match(tags[0], /\bdefer\b/);
  const ts = html.indexOf('id="ts"');
  assert.ok(ts > 0 && ts < html.indexOf('class="btn"'), 'container #ts before the submit button');
  assert.ok(html.indexOf('/assets/access/login.js') > ts);
});

test('Round 4: login.js renders Turnstile explicitly, sends the token and resets after every response', () => {
  const js = FILES['assets/access/login.js'];
  assert.ok(js.includes(`'${SITEKEY}'`), 'sitekey');
  for (const re of [
    /turnstile\.render\(/, /action:\s*'login'/, /appearance:\s*'interaction-only'/, /language:\s*'ar'/, /theme:\s*'light'/,
    /turnstile\.reset\(/, /turnstile:\s*token/, /window\.ghTsReady\s*=/, /captcha:/, /captcha_unavailable:/, /8000/,
  ]) assert.match(js, re);
  assert.ok(!/https?:\/\//.test(js), 'no URLs in login.js');
});
