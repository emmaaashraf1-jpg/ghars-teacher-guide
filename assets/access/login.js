// شاشة الدخول: الجدار المتحرّك، وإظهار كلمة المرور، وإرسال النموذج إلى /api/login.
// عامّ للزائر بلا جلسة: كلّ المسارات مطلقة، ولا يحمّل إلّا ما يسمح به isPublic.
(function () {
  'use strict';

  // الوحدات الثماني عشرة بأسمائها وأرقامها حرفيًّا من بطاقات index.html (h4 وcard-num)،
  // وصورة كلّ بطاقة من data-k فيها. يختبر التطابقَ tests/access/login-page.test.mjs.
  var UNITS = [
    ['١', 'أنا مخلوقٌ كرّمني الله', '/assets/unit-photo/makhlouq-card.webp'],
    ['٢', 'أنا مؤمن', '/assets/unit-photo/mumin-card.webp'],
    ['٣', 'أنا مع كتاب الله', '/assets/unit-photo/kitab-card.webp'],
    ['٤', 'نبيّي محمد ﷺ', '/assets/unit-photo/nabi-card.webp'],
    ['٥', 'نعمة العائلة', '/assets/unit-photo/family-card.webp'],
    ['٦', 'نعمة المسكن', '/assets/unit-photo/maskan-card.webp'],
    ['٧', 'نعمة الأصحاب', '/assets/unit-photo/ashab-card.webp'],
    ['٨', 'نعمة الماء والغذاء', '/assets/unit-photo/water-card.webp'],
    ['٩', 'نعمة المال والعمل', '/assets/unit-photo/amal-card.webp'],
    ['١٠', 'نعمة الصحة', '/assets/unit-photo/sihha-card.webp'],
    ['١١', 'الإسلام ديني', '/assets/unit-photo/islam-card.webp'],
    ['١٢', 'وريف', '/assets/unit-photo/warif-card.webp'],
    ['١٣', 'الليل والنهار', '/assets/unit-photo/layl-card.webp'],
    ['١٤', 'خير الشهور', '/assets/unit-photo/ramadan-card.webp'],
    ['١٥', 'خير القرون', '/assets/unit-photo/quroon-card.webp'],
    ['١٦', 'الماضي والحاضر', '/assets/unit-photo/past-card.webp'],
    ['١٧', 'أزمنة مباركة', '/assets/unit-photo/azmina-card.webp'],
    ['١٨', 'عبقريات', '/assets/unit-photo/abq-card.webp']
  ];

  var MSG = {
    bad: 'البريد أو كلمة المرور غير صحيحة',
    inactive: 'هذا الحساب غير مفعّل الآن، تواصلي مع الإدارة',
    limited: 'محاولات كثيرة. انتظري ربع ساعة ثمّ أعيدي المحاولة',
    network: 'تعذّر الاتصال، أعيدي المحاولة'
  };

  // ===== الجدار: أربعة صفوف، كلّ صفّ يمرّ ببطء؛ المرور بالمؤشّر يوقفه (CSS) =====
  function tile(u) {
    var t = document.createElement('div');
    t.className = 't';
    t.style.backgroundImage = 'url(' + u[2] + ')';
    var ch = document.createElement('span');
    ch.className = 'ch';
    var num = document.createElement('em');
    num.textContent = u[0];
    ch.appendChild(num);
    ch.appendChild(document.createTextNode(u[1]));
    t.appendChild(ch);
    return t;
  }

  var wall = document.getElementById('wall');
  if (wall) {
    var durs = [300, 340, 280, 360];
    for (var r = 0; r < 4; r++) {
      var row = document.createElement('div');
      row.className = 'wrow';
      row.style.setProperty('--dur', durs[r] + 's');
      var off = (r * 5) % UNITS.length;
      var seq = UNITS.slice(off).concat(UNITS.slice(0, off));
      seq = seq.concat(seq); // مضاعفة لدورة بلا انقطاع (الحركة إلى -50%)
      for (var i = 0; i < seq.length; i++) row.appendChild(tile(seq[i]));
      wall.appendChild(row);
    }
  }

  // ===== إظهار كلمة المرور =====
  var eyes = document.querySelectorAll('.eye');
  for (var e = 0; e < eyes.length; e++) {
    eyes[e].addEventListener('click', function () {
      var b = this;
      var inp = b.parentElement.querySelector('input');
      var show = inp.type === 'password';
      inp.type = show ? 'text' : 'password';
      b.setAttribute('aria-label', show ? 'إخفاء كلمة المرور' : 'إظهار كلمة المرور');
      b.querySelector('.o').style.display = show ? 'none' : '';
      b.querySelector('.c').style.display = show ? '' : 'none';
    });
  }

  // ===== الإرسال =====
  var form = document.getElementById('login');
  if (!form) return;
  var btn = form.querySelector('.btn');
  var err = document.getElementById('err');
  var busy = false;

  function nextParam() {
    try { return new URLSearchParams(location.search).get('next') || '/'; } catch (x) { return '/'; }
  }

  function showError(code) {
    err.textContent = MSG[code] || MSG.network;
    form.classList.add('msg');
    if (code === 'bad') {
      form.classList.add('bad');
      form.classList.remove('shake');
      void form.offsetWidth; // إعادة تشغيل الهزّة
      form.classList.add('shake');
    }
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (busy) return;
    form.classList.remove('msg', 'bad', 'shake');
    err.textContent = '';
    busy = true;
    btn.disabled = true;
    btn.classList.add('loading');

    var body = JSON.stringify({
      email: form.querySelector('#em').value,
      password: form.querySelector('#pw').value,
      next: nextParam()
    });

    fetch('/api/login', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: body, credentials: 'same-origin' })
      .then(function (r) { return r.json().catch(function () { return { ok: false, error: 'network' }; }); })
      .then(function (res) {
        btn.classList.remove('loading');
        if (res && res.ok) {
          btn.classList.add('done');
          setTimeout(function () { location.replace(res.next || '/'); }, 450);
          return;
        }
        busy = false;
        btn.disabled = false;
        showError(res && res.error);
      })
      .catch(function () {
        btn.classList.remove('loading');
        busy = false;
        btn.disabled = false;
        showError('network');
      });
  });
})();
