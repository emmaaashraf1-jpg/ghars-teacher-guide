/* الوحدات المقفلة في الرئيسيّة.
 * يسأل /api/me عن حِزم الحساب، ثمّ يقفل بطاقات الوحدات التي لا يملك حزمتها:
 * شارة «قريبًا» برمز القفل، وبلا أيّ تعتيم للصورة (القرار: الألوان كاملة).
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
    'a.is-locked:not(.card){cursor:default;opacity:.55}';

  function stop(e) { e.preventDefault(); e.stopPropagation(); }

  function lockIcon() {
    return (root.ghIconSVG && root.ghIconSVG('lock', 15)) || '';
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
    if (!doc.getElementById('gh-locks-css')) {
      var st = doc.createElement('style');
      st.id = 'gh-locks-css';
      st.textContent = CSS;
      doc.head.appendChild(st);
    }
    var n = 0;
    Array.prototype.forEach.call(doc.querySelectorAll('a[href]'), function (a) {
      if (!isLockedHref(a.getAttribute('href'), locked)) return;
      lockLink(a, a.classList.contains('card'));
      n++;
    });
    ensureIcons(function () {
      Array.prototype.forEach.call(doc.querySelectorAll('.lock-badge .lock-ic'), function (el) {
        if (!el.firstChild) el.innerHTML = lockIcon();
      });
    });
    return n;
  }

  // روابط الحساب في رأس الرئيسيّة (#menu): «الإدارة» للمدير وحده، و«خروج» لكلّ حساب مسجّل.
  // تُبنى عناصرَ بـtextContent، قبل زرّي الدعوة (.cta) لتأخذ نمط روابط القائمة نفسه.
  function accountLinks(doc, me) {
    if (!me || typeof me.email !== 'string' || !Array.isArray(me.packages)) return 0;
    var menu = doc.getElementById('menu');
    if (!menu || doc.getElementById('gh-acct-logout')) return 0;
    var before = menu.querySelector('a.cta');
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

  var api = { UNIT_PKG: UNIT_PKG, pageOf: pageOf, lockedUnits: lockedUnits, isLockedHref: isLockedHref, applyLocks: applyLocks, accountLinks: accountLinks, run: run };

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
