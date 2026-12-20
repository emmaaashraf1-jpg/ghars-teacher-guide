# -*- coding: utf-8 -*-
"""مركزا اللغة والرياضيات لوحدة الليل والنهار بالتصميم الجديد.
التشغيل من جذر المشروع: python -X utf8 tools/lesson-v2/ln/markaz_ln.py [اسم الملفّ ...]
النصّ بلفظه من tools/lesson-v2/src/ln-markaz-*.html (منقول من guide.html القديم)؛ يُعدَّل هناك لا في الناتج.
هيكل الصفحة (الغلاف ومسار اليوم والتذييل) من لقاء اليوم نفسه في الوحدة، والمركز يُضاف بعد آخر لقاء فيه."""
import re, sys, os
R = os.getcwd()
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
AR = '٠١٢٣٤٥٦٧٨٩'; an = lambda n: ''.join(AR[int(c)] for c in str(n))
ORD = {11: 'الحادية عشرة', 12: 'الثانية عشرة', 10: 'العاشرة'}
DAYW = {1: 'الأوّل', 2: 'الثاني', 3: 'الثالث', 4: 'الرابع', 5: 'الخامس'}
SUBJ = {'lugha': ('markaz-lugha', 'مركز اللغة', '#CBD55A'), 'math': ('markaz-math', 'مركز الرياضيات', '#F08A6C')}
# الملفّ · المادّة · اليوم · لقاء اليوم الذي يسبقه (ومنه هيكل الصفحة)
PAGES = [
    ('ln-markaz-lugha-lesson1', 'lugha', 1, 'ln-lisani-lesson1.html'),
    ('ln-markaz-math-lesson1', 'math', 2, 'ln-maharati-lesson1.html'),
    ('ln-markaz-lugha-lesson2', 'lugha', 3, 'ln-lisani-lesson3.html'),
    ('ln-markaz-math-lesson2', 'math', 4, 'ln-lisani-lesson4.html'),
]
PIC = lambda n: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{n}</svg>'
PRINT = PIC('<path d="M7 9V4h10v5"/><rect x="3.5" y="9" width="17" height="8" rx="2"/><path d="M7 14h10v6H7z"/><path d="M16.5 11.8h.01"/>')
BLANK = ' target="_blank" rel="noopener"'
head = lambda t, icon, first='': f'<div class="sec-head{first}"><div class="num"><i class="gi" data-i="{icon}" data-size="22"></i></div><h2>{t}</h2><div class="rule"></div></div>'
lis = lambda h: re.findall(r'(?s)<li>(.*?)</li>', h)


def cards(s):
    """بطاقات الأصل بترتيبها: (العنوان، المحتوى) — تُقطع عند بداية البطاقة التالية أو التنبيه"""
    cuts = [m.start() for m in re.finditer(r'<div class="gq-center-card', s)] + [s.index('<div class="gq-center-privacy')]
    out = []
    for a, z in zip(cuts, cuts[1:]):
        h = s[a:z]; t = re.search(r'<h4>([^<]+)</h4>', h)[1]
        out.append((t, h[h.index('</h4>') + 5:]))
    return out


def parse(f):
    s = rd(f'tools/lesson-v2/src/{f}.html')
    g = lambda p: re.search(p, s, re.S)[1].strip()
    o = dict(kicker=g(r'gq-center-kicker">(.*?)</div>'), title=g(r'<h3>(.*?)</h3>'), lead=g(r'</h3><p>(.*?)</p>'),
             chips=dict(re.findall(r'(?s)<div class="gq-center-chip"><strong>([^<]+)</strong>(.*?)</div>', s)),
             cards=cards(s),
             note=re.search(r'(?s)<div class="gq-center-privacy"><strong>([^<]+)</strong>\s*(.*?)</div>', s).groups())
    assert len(o['chips']) == 4, o['chips'].keys()
    return o, s


def body(o, L):
    c = o['chips']; cd = dict(o['cards'])
    goals = '<div class="card"><div class="lbl">الأهداف</div><div class="obj-gen">' + ''.join(
        f'<div class="obj"><span class="n">{an(i)}</span><span class="t">{x}</span></div>' for i, x in enumerate(lis(cd['الأهداف']), 1)) + '</div></div>'
    tools = '<div class="card chcard"><div class="lbl">الأدوات</div><ul class="checks">' + ''.join(
        f'<li><label><input type="checkbox"><span>{x}</span></label></li>' for x in lis(cd['الأدوات'])) + '</ul><p class="chhint">علّمي على ما جهّزتِه — للتذكير فقط ولا يُحفظ.</p></div>'
    side = f'<aside class="lside"><div class="side-title">حول المركز</div>{goals}{tools}<div class="card"><div class="lbl">الركن الداعم</div><p>{c["الركن الداعم"]}</p></div></aside>'
    # الخطوات في الأصل بلا عناوين ولا أزمنة، فتُعرض قائمةً مرقّمة لا بطاقاتٍ مطويّة؛ وقد تكون أكثر من قائمة (أنشطة العدد ١١ · امتداد العدد ١٢)
    ol = [(k, v) for k, v in o['cards'] if '<ol>' in v]; assert ol
    flow = ''.join((head(k, 'سير اللقاء', ' first' if i == 0 else '') if i == 0 else f'<h3 class="mk-more">{k}</h3>') + '<ol class="mk-steps">' + ''.join(f'<li>{x}</li>' for x in lis(v)) + '</ol>' for i, (k, v) in enumerate(ol))
    ev = head('التقويم', 'مؤشر النجاح والتقويم') + f'<p class="mk-ev">{c["التقويم"]}</p>'
    rest = ''
    for k, v in o['cards']:
        if k in ('الأهداف', 'الأدوات') or '<ol>' in v: continue
        if 'gq-worksheet-gallery' in v:   # صور: أوراق عمل تفتح ملفّها، أو صور أدوات بلا رابط
            p = re.search(r'(?s)^\s*<p>(.*?)</p>', v)
            figs = re.findall(r'(?s)<figure[^>]*>(?:<a href="([^"]+)"[^>]*>)?<img src="([^"]+)" alt="([^"]*)"[^>]*/?><figcaption>([^<]+)</figcaption>', v)
            rest += head(k, 'طباعة / PDF') + (f'<p class="mk-hint">{p[1]}</p>' if p else '') + '<div class="mk-prev">' + ''.join(
                (f'<a href="{h}"{BLANK}>' if h else '<figure>') + f'<img src="{im}" alt="{al}" loading="lazy"><span>{PRINT if h else ""}{cap}</span>' + ('</a>' if h else '</figure>') for h, im, al, cap in figs) + '</div>'
        elif 'gq-center-resource' in v:
            rest += head(k, 'الوسائل والأدوات') + '<ul class="mk-files">' + ''.join(
                f'<li><a href="{h}"{BLANK}>{PRINT}<span>{t}</span></a></li>' for h, t in re.findall(r'<a class="gq-center-resource" href="([^"]+)"[^>]*>([^<]+)</a>', v)) + '</ul>'
        else:
            raise SystemExit(f'بطاقة لم تُعالَج: {k}')
    note = f'<aside class="mk-note"><b>{o["note"][0]}</b><p>{o["note"][1]}</p></aside>'
    return f'''<section class="panel v2 on" id="p1" aria-label="دليل المركز">
<header class="phead"><h2>دليل المركز كامل</h2><p>سير المركز خطوةً خطوة، من المثير إلى التقويم.</p></header>
<div class="pbody"><div class="lhero"><div class="lh focus"><div class="lh-lbl">المثير</div><div class="lh-q">{c["المثير"]}</div></div><div class="lh key"><div class="lh-lbl">المعنى المركزي</div><div class="lh-t">{c["المعنى المركزي"]}</div></div></div>
<div class="les">{side}<div class="mainflow">{flow}</div></div>
{ev}{rest}{note}
<nav class="tfoot mk-foot" aria-label="الرجوع"><a class="tnav" href="unit-layl-nahar.html#d{L["day"]}"><small>جدول الوحدة</small><b>→ العودة إلى اليوم</b></a></nav></div></section>'''


def build(f, kind, day, base):
    s, sname, color = SUBJ[kind]
    o, src = parse(f)
    L = dict(day=day, src=src)
    t = rd(base)
    # الرأس: لون المادّة وورقة المراكز وعنوان الصفحة
    t = re.sub(r'<html data-s="[^"]+"', f'<html data-s="{s}" class="mkz"', t, 1)
    v = re.search(r'base\.css\?v=([^"]+)"', t)[1]
    t = re.sub(r'<title>.*?</title>', f'<title>{o["title"]} · {sname} · وحدة الليل والنهار</title>', t, 1)
    t = t.replace('</head>', f'<link rel="stylesheet" href="assets/lesson-v2/markaz.css?v={v}"></head>', 1)
    # مسار اليوم: المركز محطّة في days.json، فيأتي في صفحة اللقاء السابق رابطًا؛ يصير هنا المحطّة الحاليّة
    path = re.search(r'(?s)<nav class="path".*?</nav>', t)[0]
    st = re.search(rf'<a class="st ls" href="{f}\.html"[^>]*( style="[^"]+")><span class="c">([٠-٩]+)</span>.*?</a>', path)
    n = int(''.join(str(AR.index(ch)) for ch in st[2]))
    pos = f'اليوم {DAYW[day]} · الفترة {ORD[n]}'
    cur = re.sub(r'<span class="st on" aria-current="page"( style="[^"]+")><span class="c">([٠-٩]+)</span><small>([^<]+)</small></span>',
                 lambda m: f'<a class="st ls" href="{base}" title="{re.search(r"<h1>(.*?)</h1>", t)[1]}"{m[1]}><span class="c">{m[2]}</span><small>{m[3]}</small></a>', path)
    cur = cur.replace(st[0], f'<span class="st on" aria-current="page"{st[1]}><span class="c">{st[2]}</span><small>{sname}</small></span>', 1)
    t = t.replace(path, cur, 1)
    # التالي: المركز آخر لقاءات اليوم
    t, c = re.subn(rf'(?s)<a class="pn nx" href="{f}\.html".*?</a>', '<span class="pn nx off"><span class="ar">←</span><span><small>اللقاء التالي</small><b>نهاية لقاءات اليوم</b></span></span>', t, 1); assert c == 1
    # التنقّل: السابق هو لقاء اليوم الأخير
    h1 = re.search(r'<h1>(.*?)</h1>', t)[1]; prevs = re.search(r'<span class="tg"><i></i>([^·<]+)', t)[1].strip()
    pc = re.search(r'style="--c:(#[0-9A-Fa-f]{6})"><span class="c">' + an(n - 1), t)[1]
    t = re.sub(r'(?s)<a class="pn pv".*?</a>|<span class="pn pv off">.*?</span></span>',
               f'<a class="pn pv" href="{base}" style="--pc:{pc}"><span class="ar">→</span><span><small>اللقاء السابق · {prevs}</small><b>{h1}</b></span></a>', t, 1)
    t = re.sub(r'<span class="ctx">[^<]*</span>', f'<span class="ctx">{pos}</span>', t, 1)
    # الغلاف
    t = re.sub(r'(<a class="logo"[^>]*>.*?<b>دليل المعلمة</b>)[^<]*', r'\1وحدة الليل والنهار', t, 1)
    t = re.sub(r'(<span class="tg"><i></i>)[^<]*', rf'\g<1>{sname} · لقاء تطبيقي', t, 1)
    t = re.sub(r'(?s)<h1>.*?</h1>\s*(?:<p>.*?</p>)?', f'<h1>{o["title"]}</h1>\n  <p>{o["lead"]}</p>', t, 1)
    meta = [('المرحلة', 'تمهيدي (4–6 سنوات)'), ('المدّة', '٣٠ دقيقة'), ('موضعه', pos)]
    t = re.sub(r'(?s)<dl class="hmeta">.*?</dl>', '<dl class="hmeta">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in meta) + '</dl>', t, 1)
    # الفهرس الجانبيّ والمحتوى
    side = (f'<aside class="side" aria-label="فهرس المركز"><span class="lbl">فهرس المركز</span><button class="ltab on" type="button" data-p="p1" aria-controls="p1"><span>دليل المركز كامل</span></button>'
            f'<nav class="sub open" data-for="p1" aria-label="أقسام المركز"></nav><div class="nav2"><a href="{base}">→ {h1}</a><a href="unit-layl-nahar.html">كلّ لقاءات الوحدة</a></div></aside>')
    t = re.sub(r'(?s)<aside class="side".*?</aside>', side, t, 1)
    t = re.sub(r'(?s)<main>.*?</main>', f'<main><div id="panels">{body(o, L)}</div></main>', t, 1)
    t = re.sub(r'<div class="foot">[^<]*</div>', f'<div class="foot">وحدة الليل والنهار · {sname} · لقاء تطبيقي — {o["title"]} · نادي غرس القيم لضيافة الأطفال</div>', t, 1)
    t = t.replace(f"setItem('gq-layl-nahar-day','{day}')", f"setItem('gq-layl-nahar-day','{day}')")
    # فحص: كلّ كلمة من الأصل موجودة في الصفحة
    W = lambda x: set(re.sub(r'[^\wً-ْ\s]', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(style|script|svg)\b.*?</\1>', ' ', x))).split())
    lost = W(src[src.index('<section'):]) - W(t[t.index('<body'):])
    open(os.path.join(R, f + '.html'), 'w', encoding='utf-8').write(t)
    print(f, len(t), pos, 'كلمات غابت:', lost or '—')


if __name__ == '__main__':
    want = sys.argv[1:]
    for p in PAGES:
        if not want or p[0] in want:
            build(*p)
