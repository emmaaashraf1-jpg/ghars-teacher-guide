/* الوحدات المقفلة في الرئيسيّة.
 * يسأل /api/me عن حِزم الحساب، ثمّ يقفل بطاقات الوحدات التي لا يملك حزمتها:
 * شارة «قريبًا» برمز القفل، وبلا أيّ تعتيم للصورة (القرار: الألوان كاملة).
 * الرئيسيّة الجديدة لا تربط الوحدات بـ<a> بل بسمة data-h (أزرار خيط السنة .s وكتب الرفّ .bk)،
 * فيُفرَّغ data-h للوحدة المقفلة فتعاملها سكربتات الصفحة نفسها كأنّها غير قابلة للفتح.
 * هذا تجميل للواجهة فقط؛ الحماية الفعليّة في الحارس (functions/_middleware.js).
 * إن فشل /api/me لا يُقفل شيء.
 *
 * سكربت كلاسيكيّ (لا ESM) ليُحمَّل بـ <script defer> في الصفحة، ويُصدِّر منطقه النقيّ
 * عبر module.exports حين يُستدعى من Node (الاختبار يستعمل createRequire). */
(function (root) {
  'use strict';

  var UNIT_PKG = {
    'unit-layl-nahar.html': 'ln',
    'unit-family.html': 'fam',
    'unit-maskan.html': 'mk',
    'unit-makhluq.html': 'am',
    'unit-mumin.html': 'amn'
  };

  // اسم الصفحة من href: بلا ?/# وبلا مجلّد. الروابط الخارجيّة لا تُعنى (null).
  function pageOf(href) {
    if (typeof href !== 'string') return null;
    var h = href.trim();
    if (/^[a-z][a-z0-9+.-]*:/i.test(h) || h.indexOf('//') === 0) return null;
    h = h.split('#')[0].split('?')[0];
    return h.slice(h.lastIndexOf('/') + 1) || null;
  }

  // منطق نقيّ: يعيد قائمة صفحات الوحدات المقفلة لهذا الحساب.
  // me فارغ أو بلا packages (فشل الطلب) ← لا قفل.
  function lockedUnits(me, unitPkg) {
    var map = unitPkg || UNIT_PKG;
    if (!me || !Array.isArray(me.packages)) return [];
    var pk = me.packages;
    if (pk.indexOf('all') !== -1) return [];
    return Object.keys(map).filter(function (page) { return pk.indexOf(map[page]) === -1; });
  }

  function isLockedHref(href, locked) {
    var p = pageOf(href);
    return !!p && locked.indexOf(p) !== -1;
  }

  var CSS =
    '.card.is-locked{cursor:default}' +
    'a.card.is-locked:hover{transform:none;box-shadow:none;border-color:var(--line)}' +
    'a.card.is-locked:hover .card-art :is(img,canvas){transform:none}' +
    '.card.is-locked .lock-badge{display:inline-flex;align-items:center;gap:6px;color:var(--forest,#1F4A39)}' +
    '.card.is-locked .lock-badge .gi-svg{width:15px;height:15px;vertical-align:0}' +
    '.card.is-locked .lock-soon{font-size:13px;font-weight:600;color:var(--gray)}' +
    'a.is-locked:not(.card){cursor:default;opacity:.55}' +
    '.lock-ic{display:inline-flex}.lock-ic .gi-svg{width:13px;height:13px}' +
    '.bk .tag.lock-badge{display:inline-flex;align-items:center;gap:6px;background:rgba(255,255,255,.94);color:var(--deep,#003C38)}' +
    '.s.is-locked i .lock-ic{position:absolute;top:-5px;inset-inline-end:-5px;width:20px;height:20px;border-radius:50%;' +
      'background:#fff;color:var(--deep,#003C38);place-items:center;justify-content:center;align-items:center;box-shadow:0 2px 6px rgba(0,0,0,.18)}' +
    '.s.is-locked i .lock-ic .gi-svg{width:12px;height:12px}' +
    '.bi .soon.lock-badge{align-items:center;gap:8px;background:#fff;color:var(--deep,#003C38)}' +
    '.nav .gh-acct-box{display:flex;gap:24px;font-size:15px;font-weight:700;color:var(--ink2)}' +
    '.nav .gh-acct-box a:hover{color:var(--teal)}' +
    '@media (max-width:980px){.nav .gh-acct-box{margin-inline-start:auto}}';

  var SOON = 'قريبًا';

  function ensureCss(doc) {
    if (!doc.head || doc.getElementById('gh-locks-css')) return;
    var st = doc.createElement('style');
    st.id = 'gh-locks-css';
    st.textContent = CSS;
    doc.head.appendChild(st);
  }

  function stop(e) { e.preventDefault(); e.stopPropagation(); }

  function lockIcon() {
    return (root.ghIconSVG && root.ghIconSVG('lock', 15)) || '';
  }

  function soonBadge(el) {
    el.innerHTML = '<span class="lock-ic">' + lockIcon() + '</span>' + SOON;
  }

  // الرئيسيّة الجديدة: كلّ عنصر data-h يشير إلى وحدة مقفلة (زرّ خيط السنة .s، كتاب الرفّ .bk).
  // يُحفظ الأصل في data-gh-h ويُفرَّغ data-h، فلا تفتحه الصفحة ولا تعرض له زرّ «افتحي الدليل».
  function lockDataUnits(doc, locked) {
    var n = 0;
    Array.prototype.forEach.call(doc.querySelectorAll('[data-h]'), function (el) {
      var h = el.getAttribute('data-h');
      if (!isLockedHref(h, locked)) return;
      el.setAttribute('data-gh-h', h);
      el.setAttribute('data-h', '');
      el.classList.add('is-locked');
      el.setAttribute('aria-disabled', 'true');
      if (el.hasAttribute('data-note')) el.setAttribute('data-note', SOON);
      var tag = el.querySelector('.tag');
      if (tag) { tag.className = 'tag lock-badge'; soonBadge(tag); }
      var num = el.querySelector(':scope > i');
      if (num && !num.querySelector('.lock-ic')) {
        var ic = doc.createElement('span');
        ic.className = 'lock-ic';
        ic.innerHTML = lockIcon();
        num.appendChild(ic);
      }
      n++;
    });
    return n;
  }

  // بطاقة «الآن» في الغلاف (#now): إن كانت تشير الآن إلى وحدة مقفلة فلتُعامَل كغير المتاحة.
  // بعد ذلك تتولّاها الصفحة نفسها لأنّ data-h صار فارغًا.
  function lockNow(doc, locked) {
    var now = doc.getElementById('now');
    if (!now || !isLockedHref(now.getAttribute('href'), locked)) return;
    now.setAttribute('href', '#units');
    now.classList.add('soon');
    var note = doc.getElementById('nN');
    if (note) note.textContent = note.textContent.replace(/·[^·]*$/, '· ' + SOON);
  }

  // لوحة الرفّ تحت الكتب (#bG): الصفحة تكتب فيها «قيد الإعداد» لكلّ وحدة بلا data-h؛
  // للمقفلة نضع القفل و«قريبًا» بدلها، ونراقبها لأنّها تُعاد كتابتها مع كلّ تدوير.
  function shelfPanel(doc) {
    var g = doc.getElementById('bG'), t = doc.getElementById('bT');
    if (!g || !t || g.querySelector('.lock-badge')) return;
    var title = t.textContent;
    var hit = Array.prototype.some.call(doc.querySelectorAll('.bk[data-gh-h]'), function (b) {
      return b.getAttribute('data-t') === title;
    });
    if (!hit) return;
    var sp = doc.createElement('span');
    sp.className = 'soon lock-badge';
    soonBadge(sp);
    g.textContent = '';
    g.appendChild(sp);
  }

  function watchShelf(doc) {
    var g = doc.getElementById('bG');
    var MO = root.MutationObserver;
    shelfPanel(doc);
    if (g && MO) new MO(function () { shelfPanel(doc); }).observe(g, { childList: true });
  }

  // يحمّل رموز المنهج إن لم تكن في الصفحة، ثمّ يرسم القفل في الشارات.
  function ensureIcons(done) {
    if (root.ghIconSVG && root.GH_ICONS && root.GH_ICONS.lock) return done();
    var s = document.createElement('script');
    s.src = '/brand/guide-icons.js';
    s.onload = done;
    document.head.appendChild(s);
  }

  function lockLink(a, isCard) {
    if (a.classList.contains('is-locked')) return;
    a.classList.add('is-locked');
    a.setAttribute('aria-disabled', 'true');
    a.setAttribute('tabindex', '-1');
    a.addEventListener('click', stop, true);
    a.addEventListener('auxclick', stop, true);
    if (!isCard) return;
    var art = a.querySelector('.card-art');
    if (art && !art.querySelector('.lock-badge')) {
      var b = document.createElement('span');
      b.className = 'soon-badge lock-badge';
      b.innerHTML = '<span class="lock-ic">' + lockIcon() + '</span>قريبًا';
      art.insertBefore(b, art.firstChild);
    }
    var open = a.querySelector('.open');
    if (open) {
      var m = document.createElement('span');
      m.className = 'muted lock-soon';
      m.textContent = 'قريبًا';
      open.parentNode.replaceChild(m, open);
    }
  }

  // يطبّق القفل على مستند؛ يعيد عدد الروابط المقفلة.
  function applyLocks(doc, me, unitPkg) {
    var locked = lockedUnits(me, unitPkg);
    if (!locked.length) return 0;
    ensureCss(doc);
    var n = lockDataUnits(doc, locked);
    lockNow(doc, locked);
    watchShelf(doc);
    // الروابط التي تُكتب لاحقًا (زرّ «افتحي الدليل» في الرفّ، #now) تُصدّ عند النقر بحسب href وقتها.
    if (doc.addEventListener) doc.addEventListener('click', function (e) {
      var a = e.target && e.target.closest && e.target.closest('a[href]');
      if (a && isLockedHref(a.getAttribute('href'), locked)) stop(e);
    }, true);
    Array.prototype.forEach.call(doc.querySelectorAll('a[href]'), function (a) {
      if (!isLockedHref(a.getAttribute('href'), locked)) return;
      lockLink(a, a.classList.contains('card'));
      n++;
    });
    ensureIcons(function () {
      Array.prototype.forEach.call(doc.querySelectorAll('.lock-ic'), function (el) {
        if (!el.firstChild) el.innerHTML = lockIcon();
      });
    });
    return n;
  }

  // روابط الحساب في رأس الرئيسيّة: «الإدارة» للمدير وحده، و«خروج» لكلّ حساب مسجّل.
  // تُبنى عناصرَ بـtextContent. الرأس القديم (#menu): قبل زرّ الدعوة (.cta).
  // الرأس الجديد (header#nav > .in): في علبة .gh-acct-box قبل زرّ «الدليل التعريفيّ» (a.btn).
  function accountLinks(doc, me) {
    if (!me || typeof me.email !== 'string' || !Array.isArray(me.packages)) return 0;
    if (doc.getElementById('gh-acct-logout')) return 0;
    var menu = doc.getElementById('menu'), before = null;
    if (menu) {
      before = menu.querySelector('a.cta');
    } else {
      var nav = doc.getElementById('nav');
      var row = nav && nav.querySelector('.in');
      if (!row) return 0;
      ensureCss(doc);
      menu = doc.createElement('span');
      menu.className = 'gh-acct-box';
      row.insertBefore(menu, row.querySelector(':scope > a.btn'));
    }
    var links = [];
    if (me.isAdmin === true) links.push(['gh-acct-admin', '/admin', 'الإدارة']);
    links.push(['gh-acct-logout', '/logout', 'خروج']);
    links.forEach(function (l) {
      var a = doc.createElement('a');
      a.id = l[0];
      a.className = 'gh-acct';
      a.setAttribute('href', l[1]);
      a.textContent = l[2];
      menu.insertBefore(a, before || null);
    });
    return links.length;
  }

  function run(fetchImpl) {
    var f = fetchImpl || root.fetch;
    return f('/api/me', { credentials: 'same-origin', headers: { Accept: 'application/json' } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .catch(function () { return null; })
      .then(function (me) { accountLinks(document, me); return applyLocks(document, me); });
  }

  var api = { UNIT_PKG: UNIT_PKG, pageOf: pageOf, lockedUnits: lockedUnits, isLockedHref: isLockedHref, applyLocks: applyLocks, lockDataUnits: lockDataUnits, accountLinks: accountLinks, run: run };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  } else {
    root.GhLocks = api;
    // صفحة عيّنة تضبط GH_LOCKS_MANUAL لتستدعي run بنفسها مع fetch بديل.
    if (typeof document !== 'undefined' && !root.GH_LOCKS_MANUAL) {
      if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { run(); });
      else run();
    }
  }
})(typeof window !== 'undefined' ? window : globalThis);
