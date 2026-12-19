// صفحة الإدارة: جدول الحسابات، وحساب جديد، ولوحة كلّ حساب (الحِزم والانتهاء، والإيقاف،
// وإعادة تعيين كلمة المرور، والأجهزة، وسجلّ الدخول، والصفحات).
// للمدير وحده: الحارس يحرس هذا الملفّ و/admin.html و/api/admin/*.
//
// قواعد أمان ثابتة (يختبرها tests/access/admin-page.test.mjs):
// - لا innerHTML ولا أيّ إدراج HTML: كلّ ما يأتي من الواجهة (الأسماء والبُرُد والمدن والأجهزة
//   والمسارات) يُكتب بـtextContent أو يُبنى عناصرَ.
// - كلمة المرور لمرّة واحدة لا تُخزَّن ولا تُطبع في السجلّ، وتُمحى من الصفحة عند إغلاق الحوار.
// - كلّ طلب غير GET يرسل Content-Type: application/json وجسم JSON (فحص sameOrigin في الخادم).
(function () {
  'use strict';

  var PACKAGES = [
    ['platform', 'المنصّة: الرئيسيّة والدليل التعريفيّ والخزانة والفهارس والأدوات'],
    ['ln', 'الليل والنهار'],
    ['fam', 'نعمة العائلة'],
    ['mk', 'نعمة المسكن'],
    ['am', 'أنا مخلوق'],
    ['amn', 'أنا مؤمن'],
    ['all', 'كلّ شيء (للإدارة والمراجِعات)']
  ];
  var PKG_NAME = {};
  PACKAGES.forEach(function (p) { PKG_NAME[p[0]] = p[1]; });

  var RESULT = {
    ok: ['دخول ناجح', 'res-ok'],
    bad: ['كلمة مرور خاطئة', 'res-bad'],
    inactive: ['حساب غير مفعّل', 'res-other'],
    limited: ['محاولات كثيرة', 'res-other']
  };

  var MSG = {
    expired: 'انتهت الجلسة. ادخلي من جديد ثمّ أعيدي المحاولة.',
    network: 'تعذّر الاتصال، أعيدي المحاولة',
    exists: 'هذا البريد مسجّل لحسابٍ آخر',
    lastAdmin: 'لا يمكن: هذا آخر حساب إدارة فعّال في الموقع',
    self: 'لا يمكنكِ إيقاف حسابكِ ولا جعل انتهائه في الماضي',
    invalid: 'تحقّقي من البيانات: الاسم، وبريد صحيح، وحزمة واحدة على الأقلّ',
    notFound: 'هذا الحساب أو الجهاز لم يعد موجودًا',
    generic: 'حدث خطأ غير متوقّع، أعيدي المحاولة'
  };

  var $ = function (id) { return document.getElementById(id); };
  var state = { users: [], me: null, open: null };

  // ===== أدوات البناء (بلا HTML نصّيّ إطلاقًا) =====
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined && text !== null) e.textContent = String(text);
    return e;
  }
  function add(parent) {
    for (var i = 1; i < arguments.length; i++) if (arguments[i]) parent.appendChild(arguments[i]);
    return parent;
  }

  // ===== التواريخ =====
  var fmtDate = new Intl.DateTimeFormat('ar-u-ca-gregory-nu-latn', { year: 'numeric', month: 'long', day: 'numeric' });
  var fmtDateTime = new Intl.DateTimeFormat('ar-u-ca-gregory-nu-latn', { year: 'numeric', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });
  function showDate(ms) { return typeof ms === 'number' ? fmtDate.format(new Date(ms)) : ''; }
  function showDateTime(ms) { return typeof ms === 'number' ? fmtDateTime.format(new Date(ms)) : ''; }
  // حقل التاريخ ← نهاية اليوم بتوقيت مكّة (+03:00)، كما في الخطّة.
  function dateToMs(d) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) return null;
    var ms = Date.parse(d + 'T23:59:59+03:00');
    return Number.isFinite(ms) ? ms : null;
  }
  // العكس: اليوم بتوقيت مكّة لقيمة مخزَّنة.
  function msToDate(ms) {
    if (typeof ms !== 'number') return '';
    return new Date(ms + 3 * 3600 * 1000).toISOString().slice(0, 10);
  }

  // ===== الاتّصال بالواجهة =====
  function validId(id) { return typeof id === 'number' && Number.isSafeInteger(id) && id > 0; }
  function validSession(id) { return typeof id === 'string' && /^[0-9a-f]{64}$/.test(id); }

  // يعيد { ok, status, data }. 401/403 ← رسالة «انتهت الجلسة» مع رابط الدخول.
  function api(method, url, body) {
    var opt = { method: method, credentials: 'same-origin', cache: 'no-store', headers: { Accept: 'application/json' } };
    if (method !== 'GET') {
      opt.headers['Content-Type'] = 'application/json';
      opt.body = body === undefined ? '{}' : JSON.stringify(body);
    }
    return fetch(url, opt).then(function (res) {
      return res.json().catch(function () { return null; }).then(function (data) {
        if (res.status === 401 || res.status === 403) showExpired();
        return { ok: res.ok, status: res.status, data: data };
      });
    }, function () {
      return { ok: false, status: 0, data: null };
    });
  }

  function errorText(r) {
    var e = r.data && r.data.error;
    if (r.status === 0) return MSG.network;
    if (r.status === 401 || r.status === 403) return MSG.expired;
    if (r.status === 409) return e === 'last_admin' ? MSG.lastAdmin : MSG.exists;
    if (r.status === 400) return e === 'self' ? MSG.self : MSG.invalid;
    if (r.status === 404) return MSG.notFound;
    return MSG.generic;
  }

  // ===== الرسائل =====
  function note(target, text, kind) {
    target.replaceChildren();
    if (!text) { target.hidden = true; return; }
    target.className = 'note ' + (kind || 'err');
    target.textContent = text;
    target.hidden = false;
  }
  function showExpired() {
    [$('msg'), $('uMsg'), $('newErr')].forEach(function (t) {
      t.className = 'note err';
      t.replaceChildren(document.createTextNode(MSG.expired + ' '));
      var a = el('a', null, 'الذهاب إلى الدخول');
      a.href = '/login';
      t.appendChild(a);
      t.hidden = false;
    });
  }

  // ===== أجزاء العرض =====
  function chips(pkgs) {
    var box = el('div', 'chips');
    (pkgs || []).forEach(function (p) {
      add(box, el('span', 'chip' + (p === 'all' ? ' all' : ''), PKG_NAME[p] || p));
    });
    return box;
  }
  function isExpired(u) { return typeof u.expiresAt === 'number' && u.expiresAt <= Date.now(); }
  function status(u) {
    if (u.disabled) return el('span', 'st off', 'موقوف');
    if (isExpired(u)) return el('span', 'st exp', 'منتهٍ');
    return el('span', 'st on', 'فعّال');
  }
  function isMe(u) { return !!(state.me && state.me.email === u.email); }

  function renderRows() {
    var tbody = $('rows');
    var q = $('q').value.trim().toLowerCase();
    var list = state.users.filter(function (u) {
      return !q || String(u.name).toLowerCase().indexOf(q) !== -1 || String(u.email).toLowerCase().indexOf(q) !== -1;
    });
    $('count').textContent = '(' + state.users.length + ')';
    tbody.replaceChildren();
    if (!list.length) {
      var td = el('td', 'empty', state.users.length ? 'لا نتائج لهذا البحث' : 'لا حسابات بعد');
      td.colSpan = 6;
      add(tbody, add(el('tr'), td));
      return;
    }
    list.forEach(function (u) {
      var tr = el('tr', 'u');
      tr.tabIndex = 0;
      tr.setAttribute('aria-label', 'فتح لوحة ' + u.name);
      var name = add(el('td'), el('span', 'nm', u.name));
      if (u.isAdmin) add(name, el('span', 'badge adm', 'إدارة'));
      if (u.shareAlert) {
        var b = el('span', 'badge alert', 'تحقّقي');
        b.title = 'أكثر من ٣ أجهزة أو دولتان فأكثر خلال ٢٤ ساعة';
        add(name, b);
      }
      if (u.activeSessions) add(name, el('span', 'sub', u.activeSessions === 1 ? 'داخلة الآن على جهاز واحد' : 'داخلة الآن على ' + u.activeSessions + ' أجهزة'));
      var last = el('td');
      if (u.lastLoginAt) {
        add(last, el('span', null, showDateTime(u.lastLoginAt)));
        if (u.lastLoginWhere) add(last, el('span', 'sub', u.lastLoginWhere));
      } else add(last, el('span', 'sub', 'لم تدخل بعد'));
      add(tr,
        name,
        add(el('td'), el('span', 'em', u.email)),
        add(el('td'), chips(u.packages)),
        el('td', null, u.expiresAt ? showDate(u.expiresAt) : 'بلا انتهاء'),
        add(el('td'), status(u)),
        last);
      tr.addEventListener('click', function () { openUser(u.id); });
      tr.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openUser(u.id); }
      });
      add(tbody, tr);
    });
  }

  function loadUsers() {
    return api('GET', '/api/admin/users').then(function (r) {
      if (!r.ok || !Array.isArray(r.data)) {
        if (r.status !== 401 && r.status !== 403) note($('msg'), errorText(r));
        $('rows').replaceChildren();
        return;
      }
      state.users = r.data;
      renderRows();
      if (state.open) {
        var u = findUser(state.open);
        if (u) fillUser(u);
      }
    });
  }
  function findUser(id) {
    for (var i = 0; i < state.users.length; i++) if (state.users[i].id === id) return state.users[i];
    return null;
  }
  function replaceUser(u) {
    if (!u || !validId(u.id)) return;
    var i = state.users.findIndex(function (x) { return x.id === u.id; });
    if (i === -1) state.users.unshift(u); else state.users[i] = u;
    renderRows();
  }

  // ===== مربّعات الحِزم =====
  function packageBoxes(container, prefix, selected) {
    container.replaceChildren();
    PACKAGES.forEach(function (p) {
      var id = prefix + p[0];
      var lab = el('label');
      lab.htmlFor = id;
      var cb = el('input');
      cb.type = 'checkbox';
      cb.id = id;
      cb.value = p[0];
      cb.checked = selected.indexOf(p[0]) !== -1;
      add(lab, cb, el('span', null, p[1]));
      add(container, lab);
    });
  }
  function checkedPackages(container) {
    return Array.prototype.map.call(container.querySelectorAll('input[type=checkbox]:checked'), function (c) { return c.value; });
  }
  // بلا platform ولا all يُردّ الحساب 403 على الصفحة الرئيسيّة: تنبيه مضمَّن (لا منع).
  function needsPlatformWarning(pkgs) { return pkgs.indexOf('platform') === -1 && pkgs.indexOf('all') === -1; }
  function platformWarn(container) {
    var w = container.nextElementSibling;
    if (!w || !w.classList.contains('pk-warn')) {
      w = el('p', 'note err pk-warn', 'بدون المنصّة لن تفتح الصفحة الرئيسيّة');
      w.setAttribute('role', 'status');
      container.parentNode.insertBefore(w, container.nextSibling);
    }
    w.hidden = !needsPlatformWarning(checkedPackages(container));
  }

  // ===== كلمة المرور لمرّة واحدة =====
  function passwordBox(target, title, password) {
    target.replaceChildren();
    var box = el('div', 'pw');
    var inp = el('input');
    inp.type = 'text';
    inp.readOnly = true;
    inp.value = password;
    inp.setAttribute('aria-label', 'كلمة المرور');
    inp.autocomplete = 'off';
    inp.spellcheck = false;
    var copy = el('button', 'btn sm', 'نسخ');
    copy.type = 'button';
    copy.addEventListener('click', function () {
      var done = function () { copy.textContent = 'نُسخت'; setTimeout(function () { copy.textContent = 'نسخ'; }, 1800); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(inp.value).then(done, function () { inp.select(); });
      } else inp.select();
    });
    inp.addEventListener('focus', function () { inp.select(); });
    add(box,
      el('strong', null, title),
      add(el('div', 'row'), inp, copy),
      el('p', 'warn', 'لن تظهر مرّة أخرى'),
      el('span', 'muted', 'انسخيها الآن وأرسليها لصاحبة الحساب.'));
    add(target, box);
    target.hidden = false;
  }
  function clearPassword(target) {
    target.replaceChildren();
    target.hidden = true;
  }

  // ===== الحوارات =====
  // التنظيف (ومنه محو كلمة المرور) يجري فورًا عند زرّ الإغلاق وEsc، ثمّ عند حدث close احتياطًا.
  function wireClose(dialog, onClose) {
    dialog.querySelectorAll('[data-close]').forEach(function (b) {
      b.addEventListener('click', function () { onClose(); dialog.close(); });
    });
    dialog.addEventListener('cancel', onClose);
    dialog.addEventListener('close', onClose);
  }

  // حساب جديد
  function openNew() {
    var f = $('fNew');
    f.reset();
    f.hidden = false;
    packageBoxes($('newPk'), 'np-', ['platform']);
    platformWarn($('newPk'));
    clearPassword($('newDone'));
    note($('newErr'), '');
    $('dNew').showModal();
    f.elements.name.focus();
  }
  function submitNew(e) {
    e.preventDefault();
    var f = $('fNew');
    var name = f.elements.name.value.trim();
    var email = f.elements.email.value.trim().toLowerCase();
    var packages = checkedPackages($('newPk'));
    var d = f.elements.expires.value;
    var expiresAt = d ? dateToMs(d) : null;
    if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !packages.length || (d && expiresAt === null)) {
      note($('newErr'), MSG.invalid);
      return;
    }
    var btn = f.querySelector('button[type=submit]');
    btn.disabled = true;
    api('POST', '/api/admin/users', { name: name, email: email, packages: packages, expiresAt: expiresAt }).then(function (r) {
      btn.disabled = false;
      if (!r.ok || !r.data || typeof r.data.password !== 'string') { note($('newErr'), errorText(r)); return; }
      note($('newErr'), '');
      replaceUser(r.data.user);
      f.reset();
      f.hidden = true;
      passwordBox($('newDone'), 'أُنشئ حساب «' + name + '». كلمة المرور:', r.data.password);
      note($('msg'), 'أُنشئ حساب «' + name + '».', 'ok');
    });
  }

  // لوحة الحساب
  function openUser(id) {
    var u = findUser(id);
    if (!u) return;
    state.open = id;
    clearPassword($('resetDone'));
    note($('uMsg'), '');
    fillUser(u);
    packageBoxes($('editPk'), 'ep-', u.packages || []);
    $('fEdit').elements.expires.value = msToDate(u.expiresAt);
    ['devs', 'logins', 'pages'].forEach(function (k) { $(k).replaceChildren(el('div', 'muted', 'جارٍ التحميل…')); });
    if (!$('dUser').open) $('dUser').showModal();
    loadActivity(id);
  }
  function fillUser(u) {
    $('dUserT').textContent = u.name + (isMe(u) ? ' (حسابكِ)' : '');
    $('dUserE').textContent = u.email;
    var meta = $('uMeta');
    meta.replaceChildren();
    add(meta,
      el('span', null, 'أُنشئ: ' + showDate(u.createdAt)),
      el('span', null, 'الانتهاء: ' + (u.expiresAt ? showDate(u.expiresAt) : 'بلا انتهاء')),
      el('span', null, 'آخر دخول: ' + (u.lastLoginAt ? showDateTime(u.lastLoginAt) + (u.lastLoginWhere ? ' · ' + u.lastLoginWhere : '') : 'لم تدخل بعد')));
    if (u.isAdmin) add(meta, el('span', 'badge adm', 'إدارة'));
    if (u.shareAlert) add(meta, el('span', 'badge alert', 'تحقّقي: أجهزة أو دول كثيرة خلال ٢٤ ساعة'));
    var st = $('uState');
    st.replaceChildren(status(u));
    $('bDisable').hidden = !!u.disabled || isMe(u);
    $('bEnable').hidden = !u.disabled;
  }

  function loadActivity(id) {
    if (!validId(id)) return;
    api('GET', '/api/admin/users/' + id + '/activity').then(function (r) {
      if (state.open !== id) return;
      if (!r.ok || !r.data) {
        ['devs', 'logins', 'pages'].forEach(function (k) { $(k).replaceChildren(); });
        if (r.status !== 401 && r.status !== 403) note($('uMsg'), errorText(r));
        return;
      }
      renderDevices(id, r.data.sessions || []);
      renderLogins(r.data.logins || []);
      renderPages(r.data.pages || []);
    });
  }

  function where(o) { return [o.city, o.country].filter(Boolean).join('، '); }
  function emptyRow(tbody, cols, text) {
    var td = el('td', 'muted', text);
    td.colSpan = cols;
    add(tbody, add(el('tr'), td));
  }

  function renderDevices(id, sessions) {
    var box = $('devs');
    box.replaceChildren();
    $('bKillAll').disabled = !sessions.length;
    if (!sessions.length) { add(box, el('div', 'muted', 'لا أجهزة داخلة الآن')); return; }
    sessions.forEach(function (s) {
      var info = add(el('div', 'i'),
        el('b', null, s.device || 'جهاز غير معروف'),
        el('span', 'muted', [where(s), s.ip, 'آخر ظهور ' + showDateTime(s.lastSeenAt)].filter(Boolean).join(' · ')));
      var kick = el('button', 'btn danger sm', 'إخراج هذا الجهاز');
      kick.type = 'button';
      kick.disabled = !validSession(s.id);
      kick.addEventListener('click', function () { kickOne(id, s); });
      add(box, add(el('div', 'dev'), info, kick));
    });
  }
  function renderLogins(logins) {
    var tb = $('logins');
    tb.replaceChildren();
    if (!logins.length) { emptyRow(tb, 4, 'لا دخول مسجَّل'); return; }
    logins.forEach(function (l) {
      var r = RESULT[l.result] || [String(l.result || ''), 'res-other'];
      add(tb, add(el('tr'),
        el('td', null, showDateTime(l.at)),
        add(el('td'), el('span', r[1], r[0])),
        el('td', null, [where(l), l.ip].filter(Boolean).join(' · ')),
        el('td', null, l.device || '')));
    });
  }
  function renderPages(pages) {
    var tb = $('pages');
    tb.replaceChildren();
    if (!pages.length) { emptyRow(tb, 3, 'لم تفتح صفحات بعد'); return; }
    pages.forEach(function (p) {
      add(tb, add(el('tr'),
        add(el('td'), el('span', 'p', p.path)),
        el('td', null, p.count),
        el('td', null, showDateTime(p.lastAt))));
    });
  }

  // ===== الأفعال =====
  function current() { return findUser(state.open); }
  function afterPatch(r, okText) {
    if (!r.ok || !r.data || !r.data.user) { note($('uMsg'), errorText(r)); return; }
    replaceUser(r.data.user);
    fillUser(r.data.user);
    note($('uMsg'), okText, 'ok');
    loadActivity(r.data.user.id);
  }
  function patch(u, body, okText) {
    if (!validId(u.id)) return Promise.resolve();
    return api('PATCH', '/api/admin/users/' + u.id, body).then(function (r) { afterPatch(r, okText); });
  }

  function submitEdit(e) {
    e.preventDefault();
    var u = current();
    if (!u) return;
    var packages = checkedPackages($('editPk'));
    var d = $('fEdit').elements.expires.value;
    var expiresAt = d ? dateToMs(d) : null;
    if (!packages.length || (d && expiresAt === null)) { note($('uMsg'), MSG.invalid); return; }
    if (expiresAt !== null && expiresAt <= Date.now()
      && !confirm('تاريخ الانتهاء في الماضي: سيتوقّف حساب «' + u.name + '» الآن وتُخرج كلّ أجهزته. متابعة؟')) return;
    patch(u, { packages: packages, expiresAt: expiresAt }, 'حُفظ التعديل.');
  }
  function disableUser() {
    var u = current();
    if (!u) return;
    if (!confirm('إيقاف حساب «' + u.name + '»؟ ستُخرج كلّ أجهزته فورًا، ولن يستطيع الدخول حتى تفعّليه.')) return;
    patch(u, { disabled: true }, 'أُوقف الحساب وأُخرجت أجهزته.');
  }
  function enableUser() {
    var u = current();
    if (!u) return;
    patch(u, { disabled: false }, 'فُعّل الحساب.');
  }
  function resetPassword() {
    var u = current();
    if (!u || !validId(u.id)) return;
    if (!confirm('إعادة تعيين كلمة مرور «' + u.name + '»؟ ستتوقّف كلمة المرور الحاليّة، وتُخرج كلّ أجهزته.')) return;
    api('POST', '/api/admin/users/' + u.id + '/reset-password').then(function (r) {
      if (!r.ok || !r.data || typeof r.data.password !== 'string') { note($('uMsg'), errorText(r)); return; }
      note($('uMsg'), '');
      passwordBox($('resetDone'), 'كلمة المرور الجديدة لـ«' + u.name + '»:', r.data.password);
      loadActivity(u.id);
      loadUsers();
    });
  }
  function kickOne(id, s) {
    var u = findUser(id);
    if (!u || !validSession(s.id)) return;
    if (!confirm('إخراج هذا الجهاز (' + (s.device || 'جهاز غير معروف') + ') من حساب «' + u.name + '»؟')) return;
    api('DELETE', '/api/admin/sessions/' + s.id).then(function (r) {
      if (!r.ok) { note($('uMsg'), errorText(r)); return; }
      note($('uMsg'), 'أُخرج الجهاز.', 'ok');
      loadActivity(id);
      loadUsers();
    });
  }
  function kickAll() {
    var u = current();
    if (!u || !validId(u.id)) return;
    if (!confirm('إخراج كلّ أجهزة «' + u.name + '»؟ ستحتاج إلى الدخول من جديد.')) return;
    api('DELETE', '/api/admin/users/' + u.id + '/sessions').then(function (r) {
      if (!r.ok) { note($('uMsg'), errorText(r)); return; }
      note($('uMsg'), 'أُخرجت كلّ الأجهزة.', 'ok');
      loadActivity(u.id);
      loadUsers();
    });
  }

  // ===== البدء =====
  function start() {
    wireClose($('dNew'), function () { clearPassword($('newDone')); $('fNew').reset(); $('fNew').hidden = false; });
    wireClose($('dUser'), function () { clearPassword($('resetDone')); state.open = null; });
    $('new').addEventListener('click', openNew);
    $('newPk').addEventListener('change', function () { platformWarn($('newPk')); });
    $('fNew').addEventListener('submit', submitNew);
    $('fEdit').addEventListener('submit', submitEdit);
    $('noExp').addEventListener('click', function () { $('fEdit').elements.expires.value = ''; });
    $('bDisable').addEventListener('click', disableUser);
    $('bEnable').addEventListener('click', enableUser);
    $('bReset').addEventListener('click', resetPassword);
    $('bKillAll').addEventListener('click', kickAll);
    $('q').addEventListener('input', renderRows);

    api('GET', '/api/me').then(function (r) {
      if (r.ok && r.data) {
        state.me = r.data;
        $('me').textContent = r.data.email || '';
        renderRows();
      }
    });
    loadUsers();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
