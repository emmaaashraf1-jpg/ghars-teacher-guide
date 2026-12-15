/* طبقة الحركة لصفحة الدرس
   ١) لكلّ كتلة لوحُ خلفيّة يملأ الشاشة؛ عند الانتقال يرتفع لوح السابقة كالستار.
   ٢) لحظات مؤلَّفة بـGSAP: خطّ المراحل يمتدّ، مسار سير اللقاء يمتلئ مع القراءة،
      خريطة الترابط تتفرّع من مركزها، وبطاقات الفئات تتتابع.
   المحتوى ظاهرٌ افتراضيًّا؛ لو لم تُحمَّل المكتبة لا يختفي شيء. */
(function () {
  /* مسرح الخلفيّة: لوحٌ ثابت بلون كلّ كتلة يملأ الشاشة (حتى الفهرس الجانبيّ).
     الألواح مكدّسة، الأسبق فوق؛ حين تصل الكتلة التالية يرتفع لوح السابقة كالستار فيظهر لونها. */
  var COL = { 'bd-deep': 'rgb(var(--k1E2C29))', 'bd-qs': 'rgb(var(--kE3E9E6))', 'bd-about': 'rgb(var(--kF8FAF9))', 'bd-open': 'rgb(var(--kDCE3DF))', 'bd-flow': 'rgb(var(--kF8FAF9))', 'bd-media': 'rgb(var(--k22332F))',
    'bd-close': 'rgb(var(--kDCE3DF))', 'bd-act': 'rgb(var(--kF8FAF9))', 'bd-sage': 'rgb(var(--kDCE3DF))', 'bd-paper': 'rgb(var(--kF8FAF9))', 'bd-sand': 'rgb(var(--kE3E9E6))' };
  function colOf(b) { for (var k in COL) if (b.classList.contains(k)) return COL[k]; return 'rgb(var(--kEDF0EF))'; }
  var stages = {};
  function place(st) {
    var side = document.querySelector('.side'), sr = side && side.getBoundingClientRect();
    st.style.width = ((sr && sr.width && innerWidth > 900) ? sr.left - 24 : document.documentElement.clientWidth) + 'px';
  }
  function boards() {
    var p = document.querySelector('.panel.on'); if (!p) return;
    Object.keys(stages).forEach(function (k) { stages[k].hidden = k !== p.id; });
    if (stages[p.id]) { place(stages[p.id]); return; }
    var bands = p.querySelectorAll('.band'); if (!bands.length) return;
    var st = document.createElement('div'); st.className = 'bgstage'; st.setAttribute('aria-hidden', 'true');
    bands.forEach(function (b, i) { var l = document.createElement('div'); l.className = 'stage-l'; l.style.background = colOf(b); l.style.zIndex = bands.length - i; st.appendChild(l); });
    document.body.insertBefore(st, document.body.firstChild); stages[p.id] = st; place(st);
  }
  function refit() { var q = document.querySelector('.panel.on') || document.querySelector('.panel:not([hidden])'); if (q) { thread(q); weave(q); vweb(q); }  Object.keys(stages).forEach(function (k) { if (!stages[k].hidden) place(stages[k]); }); }
  addEventListener('resize', refit);
  if (window.ResizeObserver) new ResizeObserver(refit).observe(document.documentElement);
  /* الصور تُحمَّل متأخّرةً فتطول الصفحة: تُعاد مواضع الألواح وإلّا قطعت حافّةُ اللون الكتلةَ من وسطها */
  var hh = 0, ht;
  if (window.ResizeObserver) new ResizeObserver(function () { clearTimeout(ht); ht = setTimeout(function () { var h = document.documentElement.scrollHeight; if (!window.ScrollTrigger || Math.abs(h - hh) < 2) return; ScrollTrigger.refresh(); hh = document.documentElement.scrollHeight; }, 180); }).observe(document.body);
  function curtains(p, smooth) {
    var st = stages[p.id]; if (!st) return;
    var ls = st.children, bands = p.querySelectorAll('.band');
    for (var i = 1; i < bands.length; i++) (function (prev, b) {
      /* حافة اللوح تسير مع حافة الكتلة تمامًا: يرتفع لوح السابقة بقدر ما تصعد هي، فلا يبقى نصٌّ فاتح بلا خلفيّته */
      var hide = function () { prev.style.visibility = 'hidden'; }, show = function () { prev.style.visibility = ''; };
      if (smooth) gsap.fromTo(prev, { yPercent: 0 }, { yPercent: -100, ease: 'none', scrollTrigger: { trigger: b, start: 'top bottom', end: 'top top', scrub: true, onLeave: hide, onEnterBack: show } });
      else ScrollTrigger.create({ trigger: b, start: 'top 50%', onEnter: function () { gsap.set(prev, { yPercent: -100 }); hide(); }, onLeaveBack: function () { show(); gsap.set(prev, { yPercent: 0 }); } });
    })(ls[i - 1], bands[i]);
  }
  var done = {};

  /* ── التكامل اليومي: خيطٌ يمرّ بعُقد المواد ── */
  function thread(p) {
    var d = p.querySelector('.tday'); if (!d) return;
    var svg = d.querySelector('.tthread'); if (!svg) return;
    var R = d.getBoundingClientRect(), rtl = getComputedStyle(d).direction === 'rtl';
    var gx = svg.getBoundingClientRect(), w = gx.width;
    var pts = [d.querySelector('.tknot')].concat([].slice.call(d.querySelectorAll('.tnode'))).map(function (el, i) {
      var r = i === 0 ? el.getBoundingClientRect() : el.getBoundingClientRect();
      var y = i === 0 ? r.top - R.top + 30 : r.top - R.top + r.height / 2;
      return y;
    });
    var x = rtl ? w - (w > 60 ? 42 : 24) : (w > 60 ? 42 : 24), path = 'M' + x + ' ' + pts[0];
    for (var i = 1; i < pts.length; i++) {
      var a = pts[i - 1], b = pts[i], m = (a + b) / 2, k = (i % 2 ? 1 : -1) * (w > 60 ? 22 : 12);
      path += ' C' + (x + k) + ' ' + (a + (m - a) * .9) + ' ' + (x + k) + ' ' + (b - (b - m) * .9) + ' ' + x + ' ' + b;
    }
    svg.setAttribute('viewBox', '0 0 ' + w + ' ' + R.height);
    svg.querySelectorAll('path').forEach(function (q) { q.setAttribute('d', path); });
    var live = svg.querySelector('.tt-live'), L = live.getTotalLength();
    live.style.strokeDasharray = L; live.dataset.len = L;
    if (!live.dataset.anim) live.style.strokeDashoffset = 0;
  }
  function states(p) {
    p.querySelectorAll('.tst').forEach(function (s) {
      ScrollTrigger.create({ trigger: s, start: 'top 62%', onEnter: function () { s.classList.add('on'); }, onLeaveBack: function () { s.classList.remove('on'); } });
    });
    var rail = p.querySelector('.evrail'); if (!rail) return;
    var stops = rail.querySelectorAll('.evs'), sts = p.querySelectorAll('.evst');
    function mark(k) { stops.forEach(function (s, j) { s.classList.toggle('on', j === k); s.classList.toggle('past', j < k); }); sts.forEach(function (s, j) { s.classList.toggle('on', j === k); }); }
    sts.forEach(function (s, k) { ScrollTrigger.create({ trigger: s, start: 'top 45%', end: 'bottom 45%', onToggle: function (e) { if (e.isActive) mark(k); } }); });
    mark(0);
    railTop(p);
    rail.querySelectorAll('.evs').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); var t = p.querySelector(a.getAttribute('href')); if (t) t.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }); }); });
  }


  /* الشريط اللاصق يجلس تحت شريط التبويبات الظاهر (الجوال) لا خلفه */
  function railTop(p) {
    var bar = [].filter.call(document.querySelectorAll('.tabs-m,.ltabs,[role=tablist]'), function (e) { var c = getComputedStyle(e); return c.display !== 'none' && c.position === 'sticky'; })[0];
    var top = bar ? Math.round(bar.getBoundingClientRect().height) : 0;
    p.style.setProperty('--evtop', top + 'px');
  }
  /* الجوال: زرّ «أقسام التبويب» يفتح ورقةً من أسفل بروابط الفهرس */
  var sheet, veil, btn;
  function sections(p) {
    if (!btn) {
      btn = document.createElement('button'); btn.type = 'button'; btn.className = 'secbtn'; btn.setAttribute('aria-haspopup', 'dialog');
      btn.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h10M4 18h13"/></svg><span>'+(document.documentElement.classList.contains('mkz')?'أقسام المركز':'أقسام التبويب')+'</span>';
      veil = document.createElement('div'); veil.className = 'secveil';
      sheet = document.createElement('nav'); sheet.className = 'secsheet'; sheet.setAttribute('aria-label', 'أقسام التبويب'); sheet.setAttribute('role', 'dialog');
      document.body.append(btn, veil, sheet);
      var close = function () { sheet.classList.remove('open'); veil.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); };
      btn.addEventListener('click', function () { sheet.classList.add('open'); veil.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); var f = sheet.querySelector('a'); if (f) f.focus({ preventScroll: true }); });
      veil.addEventListener('click', close);
      addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
      sheet.addEventListener('click', function (e) {
        var a = e.target.closest('a'); if (!a) return; e.preventDefault(); close();
        var t = document.getElementById(a.getAttribute('href').slice(1)); if (!t) return;
        var bar = document.querySelector('.tabs-m'); var off = bar && getComputedStyle(bar).display !== 'none' ? bar.offsetHeight + 12 : 12;
        scrollTo({ top: t.getBoundingClientRect().top + scrollY - off, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      });
    }
    var src = document.querySelectorAll('.side .sub[data-for="' + p.id + '"] a');
    sheet.innerHTML = '<h4>أقسام هذا التبويب</h4>';
    src.forEach(function (a) { var c = document.createElement('a'); c.href = a.getAttribute('href'); c.textContent = a.textContent; sheet.appendChild(c); });
    btn.hidden = src.length < 2;
  }


  /* ── خيطٌ متموّج يمرّ بمراكز أرقام المسار (مسار البداية · سير اللقاء) ── */
  function weave(p) { if (p.id === 'p1') return; /* الغصن في v2/guide.js */
    p.querySelectorAll('.opening,.flow').forEach(function (c) {
      var items = c.querySelectorAll(':scope>.flow-card,:scope>.step'); if (items.length < 2) return;
      var svg = c.querySelector(':scope>.wthread');
      if (!svg) {
        svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('class', 'wthread'); svg.setAttribute('aria-hidden', 'true');
        svg.innerHTML = '<path class="wt-base" pathLength="1"/><path class="wt-live" pathLength="1"/>';
        c.insertBefore(svg, c.firstChild); c.classList.add('woven');
      }
      var R = c.getBoundingClientRect(); if (!R.height) return;
      var pts = [].map.call(items, function (it) {
        var r = it.getBoundingClientRect(), b = getComputedStyle(it, '::before');
        return [r.left - R.left + parseFloat(b.left) + parseFloat(b.width) / 2, r.top - R.top + parseFloat(b.top) + parseFloat(b.height) / 2];
      });
      var amp = R.width < 500 ? 10 : 16, d = 'M' + pts[0][0] + ' ' + pts[0][1];
      for (var i = 1; i < pts.length; i++) {
        var a = pts[i - 1], z = pts[i], k = (i % 2 ? 1 : -1) * amp, h = (z[1] - a[1]);
        d += ' C' + (a[0] + k) + ' ' + (a[1] + h * .35) + ' ' + (z[0] + k) + ' ' + (z[1] - h * .35) + ' ' + z[0] + ' ' + z[1];
      }
      svg.setAttribute('viewBox', '0 0 ' + R.width + ' ' + R.height);
      svg.querySelectorAll('path').forEach(function (q) { q.setAttribute('d', d); });
    });
  }


  /* ── شبكة الحصيلة v2: الكلمات على قوسين حول البذرة، والخيوط منها إليها ── */
  function vweb(p) {
    p.querySelectorAll('.vweb2').forEach(function (f) {
      var st = f.querySelector('.vw-stage'), svg = f.querySelector('.vw-svg'), W = st.clientWidth, H = st.clientHeight; if (!H) return;
      var ws = [].slice.call(f.querySelectorAll('.vw-w')), n = ws.length, sx = W / 2, sy = H - 96;
      var R1 = Math.min(W / 2 - 46, H - 140), R2 = R1 * .62, a0 = Math.PI * .1, a1 = Math.PI * .9;
      var core = f.querySelector('.vw-core'), sp = f.querySelector('.vw-sprout');
      core.style.left = sx + 'px'; core.style.top = (sy + 8) + 'px'; sp.style.left = sx + 'px'; sp.style.top = (sy + 4) + 'px';
      var arc = function (r) { return 'M' + (sx + r * Math.cos(a0)) + ' ' + (sy - r * Math.sin(a0)) + ' A' + r + ' ' + r + ' 0 0 0 ' + (sx + r * Math.cos(a1)) + ' ' + (sy - r * Math.sin(a1)); };
      var html = '<path class="guide" d="' + arc(R1) + '"/><path class="guide" d="' + arc(R2) + '"/>';
      ws.forEach(function (w, i) {
        var t = n > 1 ? i / (n - 1) : .5, ang = a0 + (a1 - a0) * t, r = i % 2 ? R2 : R1;
        var x = sx + r * Math.cos(ang), y = sy - r * Math.sin(ang);
        w.style.left = x + 'px'; w.style.top = (y - 6) + 'px';
        var y0 = sy - 4, d = 'M' + sx + ' ' + y0 + ' C' + sx + ' ' + (y0 - (y0 - y) * .55) + ' ' + x + ' ' + (y + (y0 - y) * .35) + ' ' + x + ' ' + y;
        html += '<path class="l" data-i="' + i + '" pathLength="1" d="' + d + '"/><circle class="nd" data-i="' + i + '" r="4" cx="' + x + '" cy="' + y + '"/>';
      });
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.innerHTML = html;
      if (f._wired) { if (f._cur != null) f._pick(f._cur); return; } f._wired = 1;
      var def = f.querySelector('.vw-def');
      f._pick = function (i) {
        f._cur = i; var el = i < 0 ? core : ws[i];
        f.classList.toggle('pick', i >= 0);
        ws.forEach(function (w, k) { w.classList.toggle('on', k === i); w.setAttribute('aria-pressed', k === i); });
        core.classList.toggle('on', i < 0);
        f.querySelectorAll('.vw-svg [data-i]').forEach(function (q) { q.classList.toggle('on', +q.dataset.i === i); });
        def.querySelector('b').textContent = el.querySelector('b') ? el.querySelector('b').textContent : el.lastChild.textContent;
        def.querySelector('p').textContent = el.dataset.def;
      };
      ws.forEach(function (w, i) { w.addEventListener('click', function () { f._pick(f._cur === i ? -1 : i); }); w.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') f._pick(i); }); });
      core.addEventListener('click', function () { f._pick(-1); });
    });
  }

  function author(p) {
    if (!window.gsap || !window.ScrollTrigger || !p || done[p.id]) return;
    done[p.id] = 1;
    var g = gsap, mm = g.matchMedia();
    mm.add('(prefers-reduced-motion: reduce)', function () { curtains(p, false); p.querySelectorAll('.evtrack i').forEach(function (i) { i.style.setProperty('--ev', 1); }); });
    thread(p); weave(p); vweb(p); states(p);
    mm.add('(prefers-reduced-motion: no-preference)', function () {
      var ease = 'expo.out';
      curtains(p, true);
      /* عناوين الكتل: الخطّ يمتدّ من جهة البداية */
      p.querySelectorAll('.sec-head .rule').forEach(function (r) {
        g.from(r, { scaleX: 0, duration: .9, ease: ease, scrollTrigger: { trigger: r, start: 'top 85%' } });
      });
      /* ورقة التدريس: الخطّ بين المراحل يمتدّ، ثمّ تُضاء الأرقام بالتتابع */
      p.querySelectorAll('.qs-phases').forEach(function (q) {
        var tl = g.timeline({ scrollTrigger: { trigger: q, start: 'top 78%' } });
        tl.fromTo(q, { '--q': 0 }, { '--q': 1, duration: 1.1, ease: 'power2.inOut' })
          .from(q.querySelectorAll('.qs-n'), { scale: .4, opacity: 0, duration: .5, stagger: .32, ease: 'back.out(2)' }, 0)
          .from(q.querySelectorAll('.qs-phase>ul'), { y: 12, opacity: 0, duration: .6, stagger: .16, ease: ease }, .35);
      });
      /* سير اللقاء: المسار يمتلئ بقدر ما قرأت المعلمة */
      p.querySelectorAll('.flow').forEach(function (f) {
        g.fromTo(f, { '--p': 0 }, { '--p': 1, ease: 'none', scrollTrigger: { trigger: f, start: 'top 60%', end: 'bottom 60%', scrub: .4 } });
        f.querySelectorAll('.step').forEach(function (s) {
          ScrollTrigger.create({ trigger: s, start: 'top 60%', onEnter: function () { s.classList.add('reached'); }, onLeaveBack: function () { s.classList.remove('reached'); } });
        });
      });
      /* خريطة الترابط: الفروع تخرج من المركز */
      p.querySelectorAll('.lkm').forEach(function (m) {
        var tl = g.timeline({ scrollTrigger: { trigger: m, start: 'top 75%' } });
        tl.from(m.querySelector('.lkc'), { scale: .7, opacity: 0, duration: .6, ease: 'back.out(1.8)' })
          .from(m.querySelectorAll('line'), { opacity: 0, duration: .5, stagger: .05 }, .2)
          .from(m.querySelectorAll('.lkn'), { opacity: 0, scale: .8, duration: .5, stagger: .07, ease: ease }, .3);
      });
      /* بطاقات الفئات: قائمةٌ تظهر قائمةً */
      p.querySelectorAll('.ntiles').forEach(function (t) {
        g.from(t.children, { y: 16, opacity: 0, duration: .6, stagger: .07, ease: ease, scrollTrigger: { trigger: t, start: 'top 82%' } });
      });
      /* الصور المعروضة: تنكشف بقناع */

      /* الخيط يُرسَم مع النزول، والسلسلة تنعقد حلقةً حلقة */
      p.querySelectorAll('.tday .tt-live').forEach(function (live) {
        live.dataset.anim = 1; thread(p);
        var L = +live.dataset.len; live.style.strokeDashoffset = L;
        g.to(live, { strokeDashoffset: 0, ease: 'none', scrollTrigger: { trigger: live.closest('.tday'), start: 'top 60%', end: 'bottom 70%', scrub: .5, invalidateOnRefresh: true } });
      });
      p.querySelectorAll('.tchain').forEach(function (c) {
        var t = g.timeline({ scrollTrigger: { trigger: c, start: 'top 80%' } });
        c.querySelectorAll('.tc').forEach(function (r, i) {
          t.from(r, { y: 18, opacity: 0, duration: .7, ease: ease }, i * .28);
          if (r.matches(':not(:last-child)')) t.fromTo(r, { '--d': 0 }, { '--d': 1, duration: .5, ease: 'power2.inOut' }, i * .28 + .3);
        });
      });
      p.querySelectorAll('.evrail .evtrack i').forEach(function (i) {
        g.fromTo(i, { '--ev': 0 }, { '--ev': 1, ease: 'none', scrollTrigger: { trigger: p.querySelector('.evflow'), start: 'top 45%', end: 'bottom 60%', scrub: .4 } });
      });
      p.querySelectorAll('.evst').forEach(function (s) {
        g.from(s.querySelectorAll('.evq li'), { y: 16, opacity: 0, duration: .6, stagger: .06, ease: ease, scrollTrigger: { trigger: s, start: 'top 75%' } });
      });

      /* خيط المسار يُرسَم مع النزول (pathLength=1 فلا يتأثّر بتغيّر الطول) */
      p.querySelectorAll('.wthread .wt-live').forEach(function (live) {
        var c = live.closest('.opening,.flow');
        g.fromTo(live, { strokeDashoffset: 1 }, { strokeDashoffset: 0, autoRound: false, ease: 'none', scrollTrigger: { trigger: c, start: 'top 62%', end: 'bottom 62%', scrub: .5 } });
      });
      p.querySelectorAll('.opening>.flow-card').forEach(function (s) {
        ScrollTrigger.create({ trigger: s, start: 'top 62%', onEnter: function () { s.classList.add('reached'); }, onLeaveBack: function () { s.classList.remove('reached'); } });
      });

      /* نموّ الشبكة مرّة واحدة عند ظهورها (لا إخفاء مسبق) */
      p.querySelectorAll('.vweb2').forEach(function (f) {
        ScrollTrigger.create({ trigger: f, start: 'top 72%', once: true, onEnter: function () {
          g.timeline()
            .from(f.querySelector('.vw-sprout'), { scale: 0, transformOrigin: '50% 100%', duration: .6, ease: 'expo.out', clearProps: 'scale,transform' })
            .from(f.querySelector('.vw-core'), { opacity: 0, y: 8, duration: .6, ease: 'expo.out', clearProps: 'transform,opacity' }, '<.1')
            .from(f.querySelectorAll('.vw-svg .guide'), { opacity: 0, duration: .8 }, '<')
            .fromTo(f.querySelectorAll('.vw-svg .l'), { strokeDashoffset: 1 }, { strokeDashoffset: 0, autoRound: false, duration: 1, ease: 'power2.out', stagger: .08 }, '-=.4')
            .from(f.querySelectorAll('.vw-svg .nd'), { opacity: 0, duration: .3, stagger: .08 }, '<.7')
            .from(f.querySelectorAll('.vw-w'), { opacity: 0, y: 6, duration: .5, ease: 'expo.out', stagger: .08, clearProps: 'transform,opacity' }, '<');
        } });
      });
      p.querySelectorAll('.gallery').forEach(function (gl) {
        g.from(gl.children, { clipPath: 'inset(0 0 100% 0)', duration: .8, stagger: .08, ease: ease, scrollTrigger: { trigger: gl, start: 'top 80%' } });
      });
    });
    ScrollTrigger.addEventListener('refreshInit', function () { weave(p); vweb(p); });
    ScrollTrigger.refresh();
  }

  function run() {
    var p = document.querySelector('.panel.on') || document.querySelector('.panel:not([hidden])');
    boards(); author(p); if (p) { sections(p); railTop(p); } if (window.ScrollTrigger) ScrollTrigger.refresh();
  }
  addEventListener('hashchange', function () { setTimeout(run, 120); });
  document.addEventListener('click', function (e) { if (e.target.closest('[role=tab],.ltab,.tnav')) setTimeout(run, 160); });
  if (document.readyState === 'complete') setTimeout(run, 200); else addEventListener('load', function () { setTimeout(run, 200); });
})();
