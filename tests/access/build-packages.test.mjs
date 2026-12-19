import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  extractRefs, buildMap, checkMap, globToRegExp, renderModule,
} from '../../tools/access/build-packages.mjs';

const SITE = fileURLToPath(new URL('../fixtures/site/', import.meta.url));

function walk(dir) {
  const out = [];
  for (const ent of readdirSync(dir, { withFileTypes: true })) {
    const p = join(dir, ent.name);
    if (ent.isDirectory()) out.push(...walk(p));
    else out.push('/' + relative(SITE, p).split('\\').join('/'));
  }
  return out;
}

const files = new Set(walk(SITE));
const readFile = (p) => readFileSync(join(SITE, p.slice(1)), 'utf8');
const rules = {
  packages: {
    shared: { globs: ['/fonts/**'] },
    platform: { seeds: ['/index.html'], globs: ['/index.html'], adoptHtml: false },
    a: { seeds: ['/unit-a.html'], globs: ['/unit-a.html'] },
    b: { seeds: ['/unit-b.html'], globs: ['/unit-b.html', '/b-*'] },
  },
  allOnly: ['/_*', '/_*/**'],
};
const ctx = { files, readFile, rules };

test('extractRefs resolves relative and strips query', () => {
  assert.deepEqual(extractRefs('<img src="img/a.webp?v=1">', '/x/p.html'), ['/x/img/a.webp']);
  assert.deepEqual(extractRefs('<a href="../b.html#s">', '/x/p.html'), ['/b.html']);
  assert.deepEqual(extractRefs('<a href="/c.html">', '/x/p.html'), ['/c.html']);
});

test('extractRefs reads srcset, css url(), and js string literals', () => {
  const html = '<img srcset="a-1x.webp 1x, a-2x.webp 2x" poster="v.png" data-bg="bg.jpg">';
  assert.deepEqual(extractRefs(html, '/p.html').sort(),
    ['/a-1x.webp', '/a-2x.webp', '/bg.jpg', '/v.png'].sort());
  assert.deepEqual(extractRefs('body{background:url("../img/bg.webp")}', '/css/s.css'), ['/img/bg.webp']);
  assert.deepEqual(extractRefs("var p = 'img/fromjs.webp';", '/js/x.js'), ['/img/fromjs.webp']);
  // template-built paths are not resolvable and are skipped
  assert.deepEqual(extractRefs('var t = `img/${n}.webp`;', '/x.js'), []);
});

test('extractRefs ignores external, data, mailto and hash refs', () => {
  const html = '<a href="https://e.com/a.html"></a><a href="http://e.com/b.html"></a>'
    + '<img src="data:image/png;base64,AAA"><a href="mailto:a@b.c"></a><a href="#top"></a>'
    + '<script src="//cdn.e.com/x.js"></script>';
  assert.deepEqual(extractRefs(html, '/p.html'), []);
});

test('extractRefs decodes arabic', () => {
  assert.deepEqual(extractRefs('<a href="%D9%85%D9%84%D9%81%D8%A7%D8%AA/a.pdf">', '/p.html'), ['/ملفات/a.pdf']);
  assert.deepEqual(extractRefs('<a href="ملفات/b.pdf">', '/p.html'), ['/ملفات/b.pdf']);
});

test('globs: * does not cross /, ** does', () => {
  assert.ok(globToRegExp('/ln-*').test('/ln-a.html'));
  assert.ok(!globToRegExp('/_*').test('/_x/a.html'));
  assert.ok(globToRegExp('/_*/**').test('/_x/y/a.html'));
  assert.ok(!globToRegExp('/assets/*.css').test('/assets/x/y.css'));
});

test('unit crawl adopts linked lesson page and its image', () => {
  const map = buildMap(ctx);
  assert.deepEqual(map['/a-lesson.html'], ['a']);
  assert.deepEqual(map['/img/a.webp'], ['a']);
  assert.deepEqual(map['/img/a-2x.webp'], ['a']);
  assert.deepEqual(map['/img/lesson.webp'], ['a']);
  assert.deepEqual(map['/shared.css'], ['a']);
  assert.deepEqual(map['/img/bg.webp'], ['a']);
  assert.deepEqual(map['/img/fromjs.webp'], ['a']);
  assert.deepEqual(map['/img/logo.webp'], ['platform']);
});

test('platform does not adopt html', () => {
  const map = buildMap(ctx);
  assert.equal(map['/orphan.html'], undefined);
  assert.deepEqual(map['/index.html'], ['platform']);
});

test('page owned by another package\'s globs is not adopted', () => {
  const map = buildMap(ctx);
  assert.deepEqual(map['/unit-b.html'], ['b']);
  assert.deepEqual(map['/img/b.webp'], ['b']);
  // allOnly files are never adopted into the map
  assert.equal(map['/_drafts/draft.webp'], undefined);
});

test('check reports unassigned orphan and cross-package break', () => {
  const map = buildMap(ctx);
  const { unassigned, breaks, crossLinks } = checkMap(map, ctx);
  assert.ok(unassigned.includes('/orphan.html'));
  assert.ok(unassigned.includes('/img/loose.webp'));
  assert.ok(!unassigned.includes('/_drafts/draft.webp'), 'allOnly is not reported');
  const has = (pkg, page, ref) => breaks.some((b) => b.pkg === pkg && b.page === page && b.ref === ref);
  // asset outside the package (allOnly draft image)
  assert.ok(has('a', '/unit-a.html', '/_drafts/draft.webp'));
  // b-extra.html is in b by glob but no seed reaches it, so its image is not in b
  assert.ok(has('b', '/b-extra.html', '/img/b-extra.webp'));
  // platform links a page that no package owns
  assert.ok(has('platform', '/index.html', '/orphan.html'));
  // a link to another package's page is a locked link, not a break
  assert.ok(!has('a', '/unit-a.html', '/unit-b.html'));
  assert.ok(crossLinks.some((c) => c.pkg === 'a' && c.page === '/unit-a.html' && c.ref === '/unit-b.html'));
});

test('renderModule writes sorted ESM with rules and no shared entries', async () => {
  const map = buildMap({ ...ctx, rules: { ...rules, packages: { ...rules.packages, shared: { globs: ['/img/logo.webp'] } } } });
  assert.equal(map['/img/logo.webp'], undefined);
  const src = renderModule(map, rules);
  const mod = await import('data:text/javascript,' + encodeURIComponent(src));
  assert.deepEqual(Object.keys(mod.default), Object.keys(mod.default).slice().sort());
  assert.deepEqual(mod.rules, rules);
  assert.deepEqual(mod.default['/unit-a.html'], ['a']);
});

test('extractRefs reads entity-encoded markup (srcdoc / embedded html)', () => {
  const html = '<div data-x="&lt;img src=&quot;assets/a.webp&quot;&gt; &lt;a href=&#39;b.html&#39;&gt;"></div>';
  assert.deepEqual(extractRefs(html, '/p.html').sort(), ['/assets/a.webp', '/b.html']);
});
