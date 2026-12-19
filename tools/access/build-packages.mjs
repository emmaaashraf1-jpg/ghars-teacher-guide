// خريطة الحِزم: يزحف من بذور كلّ حزمة ويقرّر أيّ ملفّات الموقع تتبع أيّ حزمة.
//
//   node tools/access/build-packages.mjs          يكتب access/packages.js
//   node tools/access/build-packages.mjs --check  يطبع التقرير، ويخرج بـ1 إن كانت
//                                                  الخريطة المحفوظة قديمة أو وُجد كسر.
//
// قرارات موثّقة:
// - المراجع النسبيّة تُحسم على مجلّد الملفّ الذي يذكرها (HTML وCSS).
// - السلاسل النصّيّة داخل ملفّات .js تُحسم على جذر الموقع، لأنّ الجافاسكربت يعمل
//   داخل صفحات في الجذر؛ فـ'img/a.webp' في /assets/x.js تصير /img/a.webp.
// - المسارات المبنيّة بقوالب (`${...}`) أو بالجمع لا تُحسم؛ تُغطّى بأنماط في rules.json.
// - ملفّات shared لا تدخل الخريطة، لكنّ CSS/JS منها تُزحف حين تبلغها حزمة،
//   فتُنسب أصولها (غير HTML) إلى تلك الحزمة.
// - في التحقّق: رابط من صفحة في P إلى صفحة HTML تملكها حزمة أخرى «رابط مقفل»
//   مقصود (تُظهره الواجهة «قريبًا» ويمنعه الحارس)، فيُعدّ في crossLinks لا في breaks.

import { readFileSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { join, dirname } from 'node:path';

const EXT = 'html|css|js|webp|png|jpg|jpeg|svg|gif|mp3|m4a|mp4|pdf|woff2|json';
const ATTR_RE = /\b(?:href|src|poster|data-src|data-bg)\s*=\s*(?:"([^"]*)"|'([^']*)')/gi;
const SRCSET_RE = /\bsrcset\s*=\s*(?:"([^"]*)"|'([^']*)')/gi;
const URL_RE = /url\(\s*(?:"([^"]*)"|'([^']*)'|([^)'"\s]+))\s*\)/gi;
const LIT_RE = new RegExp(`(["'\`])([^"'\`\\s<>()]*?\\.(?:${EXT}))(?:[?#][^"'\`\\s<>]*)?\\1`, 'gi');
const SKIP_RE = /^(?:[a-z][a-z0-9+.-]*:|\/\/|#)/i;

const isHtml = (p) => /\.html?$/i.test(p);
const isCrawlable = (p) => /\.(?:html?|css|js)$/i.test(p);

function resolveRef(raw, base) {
  let ref = raw.trim().replace(/&amp;/g, '&');
  if (!ref || SKIP_RE.test(ref) || ref.includes('${') || ref.includes('{{')) return null;
  ref = ref.replace(/[?#].*$/, '');
  if (!ref) return null;
  let path;
  try { path = new URL(ref, 'http://site' + base).pathname; } catch { return null; }
  try { return decodeURIComponent(path); } catch { return path; }
}

/** مسارات مطلقة مفكوكة الترميز بلا ? ولا # لكلّ ما يذكره النصّ. */
export function extractRefs(text, fromPath) {
  const out = new Set();
  const add = (raw, base = fromPath) => {
    const r = resolveRef(raw, base);
    if (r) out.add(r);
  };
  const litBase = /\.js$/i.test(fromPath) ? '/' : fromPath;
  const scan = (t) => {
    for (const m of t.matchAll(ATTR_RE)) add(m[1] ?? m[2]);
    for (const m of t.matchAll(SRCSET_RE)) {
      for (const part of (m[1] ?? m[2]).split(',')) add(part.trim().split(/\s+/)[0] || '');
    }
    for (const m of t.matchAll(URL_RE)) add(m[1] ?? m[2] ?? m[3]);
    for (const m of t.matchAll(LIT_RE)) add(m[2], litBase);
  };
  scan(text);
  // صفحات تضمّ HTML مرمَّزًا بالكيانات (srcdoc ونحوه): src=&quot;...&quot;
  if (/&(?:quot|#0*39|#x0*27|apos|lt);/i.test(text)) {
    scan(text.replace(/&quot;/gi, '"').replace(/&#0*39;|&#x0*27;|&apos;/gi, "'")
      .replace(/&lt;/gi, '<').replace(/&gt;/gi, '>'));
  }
  return [...out];
}

/** `*` لا يعبر `/`، و`**` يعبره. */
export function globToRegExp(glob) {
  let re = '';
  for (let i = 0; i < glob.length; i++) {
    const c = glob[i];
    if (c === '*') {
      if (glob[i + 1] === '*') { re += '.*'; i++; } else re += '[^/]*';
    } else if (c === '?') re += '[^/]';
    else re += c.replace(/[.+^${}()|[\]\\]/g, '\\$&');
  }
  return new RegExp('^' + re + '$');
}

function compile(rules) {
  const pk = {};
  for (const [name, def] of Object.entries(rules.packages)) {
    pk[name] = {
      globs: (def.globs || []).map(globToRegExp),
      seeds: (def.seeds || []).map(globToRegExp),
      hasSeeds: Array.isArray(def.seeds) && def.seeds.length > 0,
      adoptHtml: def.adoptHtml !== false,
    };
  }
  const allOnly = (rules.allOnly || []).map(globToRegExp);
  const globOwners = (f) => Object.keys(pk).filter((n) => pk[n].globs.some((r) => r.test(f)));
  const isShared = (f) => !!pk.shared && pk.shared.globs.some((r) => r.test(f));
  // أنماط الحِزم تغلب allOnly
  const isAllOnly = (f) => allOnly.some((r) => r.test(f)) && globOwners(f).length === 0;
  return { pk, globOwners, isShared, isAllOnly };
}

function makeResolver(files) {
  return (p) => {
    if (files.has(p)) return p;
    if (p.endsWith('/') && files.has(p + 'index.html')) return p + 'index.html';
    if (!/\.[^/]*$/.test(p) && files.has(p + '.html')) return p + '.html';
    return null;
  };
}

function refsOf(file, readFile, cache) {
  if (!cache.has(file)) {
    let refs = [];
    try { refs = extractRefs(readFile(file), file); } catch { refs = []; }
    cache.set(file, refs);
  }
  return cache.get(file);
}

/** الخريطة: مسار ← حِزم مرتّبة (بلا shared). */
export function buildMap({ files, readFile, rules }) {
  const { pk, globOwners, isShared, isAllOnly } = compile(rules);
  const resolve = makeResolver(files);
  const cache = new Map();
  const owners = new Map();
  const give = (f, n) => {
    if (!owners.has(f)) owners.set(f, new Set());
    owners.get(f).add(n);
  };

  for (const f of files) for (const n of globOwners(f)) if (n !== 'shared') give(f, n);

  for (const [name, p] of Object.entries(pk)) {
    if (name === 'shared' || !p.hasSeeds) continue;
    const queue = [...files].filter((f) => p.seeds.some((r) => r.test(f))).sort();
    const seen = new Set(queue);
    for (const s of queue) if (!isShared(s)) give(s, name);
    while (queue.length) {
      const cur = queue.shift();
      if (!isCrawlable(cur)) continue;
      for (const raw of refsOf(cur, readFile, cache)) {
        const ref = resolve(raw);
        if (!ref || seen.has(ref) || isAllOnly(ref)) continue;
        if (isShared(ref)) {
          // لا يدخل الخريطة، لكن تُنسب أصول CSS/JS المشتركة إلى الحزمة
          if (!isHtml(ref) && isCrawlable(ref)) { seen.add(ref); queue.push(ref); }
          continue;
        }
        if (isHtml(ref)) {
          const g = globOwners(ref);
          const own = g.includes(name);
          if (!own && (!p.adoptHtml || g.length > 0)) continue;
          seen.add(ref); give(ref, name); queue.push(ref);
        } else {
          seen.add(ref); give(ref, name);
          if (isCrawlable(ref)) queue.push(ref);
        }
      }
    }
  }

  const map = {};
  for (const f of [...owners.keys()].sort()) {
    if (isShared(f)) continue;
    map[f] = [...owners.get(f)].sort();
  }
  return map;
}

/** unassigned: ملفّ بلا حزمة وليس في allOnly. breaks: مرجع من P لا يملكه P ولا shared. */
export function checkMap(map, { files, readFile, rules }) {
  const { isShared, isAllOnly } = compile(rules);
  const resolve = makeResolver(files);
  const cache = new Map();
  const unassigned = [...files]
    .filter((f) => !map[f] && !isShared(f) && !isAllOnly(f))
    .sort();
  const breaks = [];
  const crossLinks = [];
  const pkgs = Object.keys(rules.packages).filter((n) => n !== 'shared');
  for (const pkg of pkgs) {
    const pages = Object.keys(map).filter((f) => map[f].includes(pkg) && isCrawlable(f) && files.has(f));
    for (const page of pages) {
      for (const raw of refsOf(page, readFile, cache)) {
        const ref = resolve(raw);
        if (!ref || isShared(ref)) continue;
        const own = map[ref] || [];
        if (own.includes(pkg)) continue;
        if (isHtml(ref) && own.length > 0) crossLinks.push({ pkg, page, ref });
        else breaks.push({ pkg, page, ref });
      }
    }
  }
  return { unassigned, breaks, crossLinks };
}

// مسارات لا تُخدَم لأحد (مطابقة لـ isDenied في server/access.js، ويختبر التطابقَ
// tests/access/access.test.mjs). لا نستورد server/access.js هنا لأنّه يستورد الخريطة نفسها.
const NEVER_SERVED = /^\/(?:functions|server|migrations|tests|tools|docs|scratchpad|access|units-source|node_modules)\/|(?:^|\/)\.|^\/_[^/]*-sample\.html$/i;

/** صفحات HTML المنشورة التي ليست في الخريطة: يحتاجها الحارس ليحسم /x إلى /x.html. */
export function extraPages(map, files) {
  return [...files].filter((f) => /\.html$/i.test(f) && !map[f] && !NEVER_SERVED.test(f)).sort();
}

export function renderModule(map, rules, pages = []) {
  const lines = Object.keys(map).sort().map((k) => `${JSON.stringify(k)}:${JSON.stringify(map[k])}`);
  return '// مولَّد بـ tools/access/build-packages.mjs، لا تعدّله يدويًّا.\n'
    + 'export default {\n' + lines.join(',\n') + '\n};\n'
    + 'export const rules = ' + JSON.stringify(rules, null, 1) + ';\n'
    + 'export const pages = ' + JSON.stringify(pages) + ';\n';
}

function gitFiles(root) {
  const out = execFileSync('git', ['-c', 'core.quotepath=off', 'ls-files', '-z'], { cwd: root, maxBuffer: 64 << 20 });
  return new Set(out.toString('utf8').split('\0').filter(Boolean).map((p) => '/' + p));
}

export const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..');

/** يبني نصّ access/packages.js من الملفّات المتتبَّعة في git. */
export function build(root = ROOT) {
  const rules = JSON.parse(readFileSync(join(root, 'access', 'rules.json'), 'utf8'));
  const files = gitFiles(root);
  const readFile = (p) => readFileSync(join(root, p.slice(1)), 'utf8');
  const ctx = { files, readFile, rules };
  const map = buildMap(ctx);
  return { ctx, map, src: renderModule(map, rules, extraPages(map, files)) };
}

/** الخريطة المحفوظة قديمة؟ (core.autocrlf قد يحوّل نهايات الأسطر عند السحب؛ نقارن المحتوى لا CRLF) */
export function isStale(src, root = ROOT) {
  let saved = '';
  try { saved = readFileSync(join(root, 'access', 'packages.js'), 'utf8'); } catch { /* لا خريطة محفوظة */ }
  return saved.replace(/\r\n/g, '\n') !== src;
}

function main(argv) {
  const root = ROOT;
  const { ctx, map, src } = build(root);
  const outPath = join(root, 'access', 'packages.js');
  if (!argv.includes('--check')) {
    writeFileSync(outPath, src);
    console.log(`كُتب access/packages.js: ${Object.keys(map).length} مسارًا، ${Buffer.byteLength(src)} بايت`);
    return 0;
  }
  const stale = isStale(src, root);
  const { unassigned, breaks, crossLinks } = checkMap(map, ctx);
  const count = {};
  for (const pkgs of Object.values(map)) for (const p of pkgs) count[p] = (count[p] || 0) + 1;
  console.log('ملفّات كلّ حزمة:', JSON.stringify(count));
  console.log(`بلا حزمة (unassigned): ${unassigned.length}`);
  for (const f of unassigned) console.log('  ' + f);
  const byPkg = {};
  for (const b of breaks) byPkg[b.pkg] = (byPkg[b.pkg] || 0) + 1;
  console.log(`كسور (breaks): ${breaks.length}`, JSON.stringify(byPkg));
  for (const b of breaks) console.log(`  [${b.pkg}] ${b.page} -> ${b.ref}`);
  const xl = {};
  for (const c of crossLinks) xl[c.pkg] = (xl[c.pkg] || 0) + 1;
  console.log(`روابط مقفلة إلى حِزم أخرى (crossLinks): ${crossLinks.length}`, JSON.stringify(xl));
  if (stale) console.log('الخريطة المحفوظة قديمة: شغّلي الأداة بلا --check');
  return stale || breaks.length > 0 ? 1 : 0;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  process.exitCode = main(process.argv.slice(2));
}
