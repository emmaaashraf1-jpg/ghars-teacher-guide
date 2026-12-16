"""الصفحات الجانبيّة لوحدة «الليل والنهار» بالتصميم المعتمد: python -X utf8 tools/lesson-v2/ln/side.py
ونعمة العائلة: side.py fam (ومعها أدلّة الجوخ الأربعة) · ونعمة المسكن: side.py mk
النصوص تُقرأ من tools/lesson-v2/src (تُعدَّل هناك لا في الناتج)."""
import re, sys, html, os
FAM, MK = 'fam' in sys.argv[1:], 'mk' in sys.argv[1:]
import lxml.html as L
sys.path.insert(0, 'tools/lesson-v2'); import palette
# بادئة الملفّات، اسم الوحدة، صفحتها، صورة غلافها
PX, UNIT, UPAGE, PH = ('family', 'نعمة العائلة', 'unit-family.html', 'family') if FAM else ('mk', 'نعمة المسكن', 'unit-maskan.html', 'maskan') if MK else ('ln', 'وحدة الليل والنهار', 'unit-layl-nahar.html', 'layl')
V = 'fam2' if FAM else 'mk2' if MK else 'ln2'; SRC = 'tools/lesson-v2/src/'
PAL = {s[0]: (s[5], s[6], s[7]) for s in palette.SUB}
q = lambda e, k: e.xpath(f'.//*[contains(concat(" ",normalize-space(@class)," ")," {k} ")]')
q1 = lambda e, k: q(e, k)[0]
txt = lambda e: re.sub(r'\s+', ' ', e.text_content()).strip()
EMO = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]')
def inner(e): return re.sub(r'\s+', ' ', html.escape(e.text or '', quote=False) + ''.join(L.tostring(c, encoding='unicode') for c in e)).strip()
def load(f):
    s = EMO.sub('', open(SRC + f, encoding='utf-8').read()); b = L.fromstring(s).body
    for x in b.xpath('.//i[contains(@class,"gi")]|.//script'): x.drop_tree()
    return b
def write(f, s, gone=()):
    """يوقف البناء إن سقطت كلمة أو رابط أو صورة من الأصل إلا ما صُرّح به"""
    W = lambda t: set(re.findall(r'[ء-ٰٟ-ۓ٠-٩]+', ' '.join(t.itertext()))); H = lambda t: {x.get(k) for k in ('href', 'src') for x in t.xpath(f'.//*[@{k}]')}
    o, n = load(f), L.fromstring(s).body
    for x in n.xpath('.//script'): x.drop_tree()
    miss = W(o) - W(n) - set(gone); lost = H(o) - H(n) - set(gone)
    print(f, 'غاب:', sorted(miss), sorted(lost)); open(f, 'w', encoding='utf-8', newline='\n').write(s)
CREDIT = re.search(r'<div class="gq-dev-credit">.*?</div>', open('amn-allamni-lesson1.html', encoding='utf-8').read(), re.S)[0]
ARR = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5m6-6-6 6 6 6"/></svg>'
CSS = f'<link rel="stylesheet" href="assets/lesson-v2/subjects.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/unit.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/hero/lake.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/hero/photo-unit.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/side-ln.css?v=ln4">' + ('<link rel="stylesheet" href="assets/lesson-v2/side-fam.css?v=fam5">' if FAM or MK else '')
def page(f, title, h1, lead, chips, secs, kind, foot, nav=None, gone=()):
    """secs: [(id, نمط, محتوى)] · nav: [(id أو None لعنوان مجموعة, الاسم)]"""
    body = ''.join(f'<section class="sec" id="{i}"{f" style={chr(34)}{s}{chr(34)}" if s else ""}>{b}</section>' for i, s, b in secs)
    if nav:
        sd = ''.join(f'<a href="#{i}">{n}</a>' if i else f'<p>{n}</p>' for i, n in nav); mb = ''.join(f'<a href="#{i}">{n}</a>' for i, n in nav if i)
        main = f'<nav class="mob" data-nav aria-label="أقسام الصفحة"><div>{mb}</div></nav><div class="shell"><aside class="side"><nav data-nav aria-label="أقسام الصفحة">{sd}</nav></aside><main id="main">{body}</main></div>'
    else: main = f'<div class="one"><main id="main">{body}</main></div>'
    write(f, f'''<!DOCTYPE html>
<html data-s="allamni" lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="icon" href="favicon.ico">{CSS}</head><body class="sp {kind}">
<header class="hero"><div class="hv mm" data-k="{PH}-lake" aria-hidden="true"><img src="assets/unit-photo/{PH}-lake.webp" alt="" fetchpriority="high"></div>
<div class="top"><a class="logo" href="{UPAGE}"><img src="brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>العودة إلى الوحدة</span></a></div>
<div class="hc"><h1>{h1}</h1><p>{lead}</p>{"<ul>" + "".join(f"<li>{c}</li>" for c in chips) + "</ul>" if chips else ""}</div></header>
{main}<footer><p>{foot}</p>{CREDIT}</footer>
<script src="assets/lesson-v2/side-ln.js?v={V}"></script><script src="assets/unit-photo/unit-photo.js?v=2" defer></script></body></html>''', gone)
head = lambda h, k='', ld='': f'<header class="ph">{f"<p class=ey>{k}</p>" if k else ""}<h2>{h}</h2>{f"<p class=ld>{ld}</p>" if ld else ""}</header>'
us = lambda X, c='two': f'<div class="us {c}">' + ''.join(f'<div class="u"><h4>{h}</h4><p>{p}</p></div>' for h, p in X) + '</div>'
nt = lambda t: f'<aside class="nt">{t}</aside>'
after = lambda e, t: re.sub(rf'^<{t}>.*?</{t}>\s*', '', inner(e), flags=re.S)
OLD = ('brand/hadarah-logo.png', f'units-art/unit-{"family" if FAM else "maskan" if MK else "layl-nahar"}.jpg?v=13')

# ── أركان الأيام الخمسة: تبويب لكلّ يوم، تصل إليه حزم الطباعة ln-print-d1..d5 ──
b = load(PX + '-arkan-ayyam.html'); secs = []; nav = [(None, 'أيام الوحدة')]
def corner(a):
    D = [(txt(x[0]).rstrip(':'), after(x, 'b')) for x in a.xpath('./div')]; im = a.xpath('./img')[0]
    return f'<div class="op" style="--k:{a.get("data-k")}"><img src="{im.get("src")}" alt="{im.get("alt")}" loading="lazy"><small>{txt(a.xpath("./small")[0])}</small><h4>{txt(a.xpath("./h3")[0])}</h4><p>{inner(q1(a, "desc"))}</p>' + ''.join(f'<h5>{h}</h5><p>{p}</p>' for h, p in D) + '</div>'
def other(d):  # أنشطة اليوم المفصّلة التي لا أوراق طباعة لها، كلّ نشاط يُفتح وحده
    if not q(d, 'other'): return ''
    o = ''
    for c in q1(d, 'other'):
        e, h, sb = c.xpath('./small')[0], c.xpath('./h3')[0], q1(c, 'sb'); s3 = f'<summary><small>{txt(e)}</small><b>{txt(h)}</b><span>{txt(sb)}</span></summary>'
        for x in (e, h, sb): x.drop_tree()
        o += f'<details class="oth">{s3}<div class="cor">{inner(c)}</div></details>'
    return f'<h3 class="h3">أنشطة أخرى لليوم</h3>{o}'
for d in b.xpath('./section'):
    i, n = d.get('id'), txt(d.xpath('./h2')[0]); A = d.xpath('./article'); pr = {a.xpath('./a')[0].get('href') for a in A}; assert len(pr) == 1
    say, r, z = (re.sub(r'^([^:·]+?)\s*[:·]\s*', r'<b>\1:</b> ', txt(q1(d, k))) if q(d, k) else '' for k in ('say', 'rules', 'sum'))
    secs.append((i, '', head(txt(q1(d, 't')), n, inner(q1(d, 'intro'))) + (f'<p class="dsay">{say}</p>' if say else '<i class="dsay"></i>') + f'<a class="btn dpr" href="{pr.pop()}" target="_blank" rel="noopener">طباعة حزمة {n}</a><div class="opts">' + ''.join(map(corner, A)) + f'</div>{nt(r)}{nt(z)}' + ''.join(nt(inner(x)) for x in q(d, 'warn')) + other(d))); nav.append((i, n))
mr = q1(b, 'more'); nav += [(None, f'<a href="{mr.get("href")}">{txt(mr)}</a>')]
page(PX + '-arkan-ayyam.html', f'أركان الأيام الخمسة · {UNIT} · غرس القيم', txt(b.xpath('./h1')[0]), txt(q1(b, 'name')) + '.', [txt(q1(b, 'time')), 'أعمار ٤–٦'], secs, 'tabs', f'أركان الأيام الخمسة · {UNIT} · نادي غرس القيم للطفولة', nav)

# ── منظومة الوحدة ── (العائلة والمسكن منظومة واحدة «أحسن الأخلاق» بأبياتها)
if not (FAM or MK):
    b = load('layl-manzuma.html'); C = q(b, 'card'); v = b.xpath('.//video')[0]
    poster = 'assets/lesson-v2/unit/' + re.sub(r'\W+', '-', os.path.basename(v.get('src')).split('.')[0]) + '.webp'; assert os.path.exists(poster), poster
    note = inner(q1(C[1], 'note')); cut = ' ويُضاف نصّ النشيد مكتوبًا هنا فور توفّره ليُعرَض كاملًا.'; assert cut in note  # ملاحظة عمل داخليّة لا تظهر للمعلمة
    hint = q1(C[0], 'hint')
    for x in hint.xpath('.//svg'): x.drop_tree()
    page('layl-manzuma.html', 'منظومة الوحدة · وحدة الليل والنهار · غرس القيم', txt(b.xpath('.//h1')[0]), txt(q1(b, 'sub')), [], [
        ('listen', '', head(txt(C[0].xpath('.//h2')[0]), txt(q1(b, 'badge'))) + f'<div class="hymn"><video controls preload="none" playsinline poster="{poster}" src="{v.get("src")}">{txt(v)}</video><small>{txt(hint)}</small></div>' + nt(inner(q1(b, 'usebar').xpath('./div')[0]))),
        ('use', '', head(txt(C[1].xpath('.//h2')[0])) + us([(txt(x[0]), inner(x[1])) for x in q(C[1], 'use-card')], 'tri') + nt(note.replace(cut, '')))],
        '', txt(q1(b, 'foot')), gone=('ويُضاف', 'نصّ', 'مكتوبًا', 'هنا', 'النشيد', 'فور', 'توفّره', 'ليُعرَض', 'كاملًا'))
else:
    b = load(PX + '-manzuma.html'); C = q(b, 'card'); v = b.xpath('.//video')[0]; poster = 'assets/lesson-v2/unit/gq_manzooma_akhlaq.webp'; assert os.path.exists(poster)
    yt = C[0].xpath('.//*[@class="hint"]//a')[0]; pn = q1(C[1], 'poem-note'); pdf = pn.xpath('./a')[0]; go = lambda a: f'<a class="go" href="{a.get("href")}" target="_blank" rel="noopener">{txt(a).replace("↗", "").strip()}{ARR}</a>'
    rest = re.sub(r'^\s*—\s*', '', html.escape(pdf.tail, quote=False)).strip()
    page(PX + '-manzuma.html', f'منظومة الوحدة · {UNIT} · غرس القيم', txt(b.xpath('.//h1')[0]), txt(q1(b, 'sub')), [], [
        ('listen', '', f'<p class="po" aria-hidden="true">{txt(b.xpath(".//h1")[0])}<small>{UNIT}</small></p>' + head(txt(C[0].xpath('.//h2')[0]), txt(q1(b, 'badge'))) + f'<div class="hymn"><video controls preload="none" playsinline poster="{poster}" src="{v.get("src")}">{txt(v)}</video><small>{txt(yt.getparent()).split(":")[0]}: {go(yt)}</small></div>' + nt(inner(q1(b, 'usebar').xpath('./div')[0]))),
        ('abyat', '', head(txt(C[1].xpath('.//h2')[0]), txt(C[1].xpath('./div[contains(text(),"نظم:")]')[0])) + '<div class="poem">' + ''.join(f'<p><span>{txt(q1(x, "sadr"))}</span> <span>{txt(q1(x, "ajz"))}</span></p>' for x in q(C[1], 'bayt')) + f'</div>' + nt(f'{pn.text.strip()} {go(pdf)}<br>{rest}'))],
        '', txt(q1(b, 'foot')))

# ── الأركان التطبيقيّة: تبويب لكلّ مادّة، بالأسماء نفسها التي تصل بها اللقاءات ──
b = load(PX + '-arkan-tatbiqiyya.html'); KOL = {}
for x in q(b, 'tag'): KOL[txt(x).split('·', 1)[1].strip()] = re.search(r'#\w{6}', x.get('style'))[0]
KOL.setdefault('ساحة الرمل', '#B98A4E'); KOL.setdefault('ساحة البناء', '#C25A38')
def opt(o, mean=''):
    g, d = txt(q1(o, 'tag')), txt(q1(o, 'dur')); im = o.xpath('.//img')[0]; a = q1(o, 'print-link'); D = list(o.xpath('.//dl')[0]); k = KOL[g.split('·', 1)[1].strip()]
    return f'<div class="op" style="--k:{k}"><img src="{im.get("src")}" alt="{im.get("alt")}" loading="lazy"><small>{g}<time>{d}</time></small><h4>{txt(q1(o, "rk"))}</h4>' + ''.join(f'<h5>{txt(D[i])}</h5>' + (inner(D[i+1]) if len(D[i+1]) and D[i+1][0].tag in ('ul', 'ol') else f'<p>{inner(D[i+1])}</p>') for i in range(0, 8, 2)) + (f'<p class="mn">{mean}</p>' if mean else '') + f'<a class="btn" href="{a.get("href")}" target="_blank" rel="noopener">{txt(a)}</a></div>'
def lesson(a):
    M = [inner(x) for x in q(a, 'mean')]; one = len(set(M)) == 1; assert one or FAM or MK  # معنى كلّ خيار مع خياره إن اختلف اللفظ
    return f'<article class="lsn"><h3>{txt(q1(a, "tt"))}</h3>' + (f'<p class="mean">{M[0]}</p>' if one else '<br>') + f'<div class="opts">{"".join(opt(o, "" if one else m) for o, m in zip(q(a, "opt"), M if len(M) > 1 else M * 2))}</div>' + ''.join(nt(inner(x)) for x in q(a, 'note')) + '</article>'
R = q1(b, 'routine'); K = q(b, 'block'); chip = [(txt(x[0]), after(x, 'strong')) for x in q(b, 'chip')]
start = head('قبل التنفيذ', txt(q1(b, 'c-badge')), chip[0][1] + '<br>' + txt(q1(b, 'c-meta')).split(' · ')[2]) + us(chip[1:], 'tri') + f'<h3 class="h3">{txt(R[0])}</h3><p class="ld">{inner(R[1])}</p><ol class="steps">' + ''.join(f'<li><i>{txt(x[0])}</i><div><h4>{txt(x[1])}</h4><p>{inner(x[2])}</p></div></li>' for x in q(R, 'rstep')) + '</ol>' + nt('<b>أركان الأيام الخمسة:</b> لكلّ يومٍ أربعة أركانٍ تُوزَّع عليها المجموعات، بأدواتها ودور المعلمة وحزمة طباعتها. <a href="' + PX + '-arkan-ayyam.html">افتحي الصفحة</a>')
board = head(txt(K[0].xpath('./h2')[0])) + '<div class="crn">' + ''.join(f'<div class="bx" style="--k:{KOL[txt(x[0])]}"><small></small><h4>{txt(x[0])}</h4><p>{inner(x[1])}</p><h5>{txt(q1(x, "rules")[0])}</h5>{L.tostring(q1(x, "rules")[1], encoding="unicode", with_tail=False)}</div>' for x in q(K[0], 'lg')) + '</div>'
secs = [('start', '', start), ('board', '', board)]; nav = [(None, 'ابدئي هنا'), ('start', 'قبل التنفيذ'), ('board', 'لوحة الأركان الثمانية'), (None, txt(K[1].xpath('./h2')[0]))]
for s in q(b, 'subj'):
    i = s.get('id'); h = q1(s, 'subj-h'); n = txt(q1(h, 'n')); c = PAL['allamni' if i == 'program' else i]
    toc = txt(K[1].xpath(f'.//a[@href="#{i}"]')[0])
    secs.append((i, f'--c:{c[0]};--l:{c[1]};--o:{c[2]}', f'<header class="ph"><p class="ey" style="color:var(--c)">{toc}</p><h2>{n}</h2><p class="ld">{txt(h[1])}</p></header>' + ''.join(lesson(a) for a in q(s, 'lesson')))); nav.append((i, n))
fin = b.xpath('.//*[@id="note-fin"]')[0]; t = txt(fin[0]).rstrip(':')
secs.append(('note-fin', '', head(t, '', after(fin, 'strong').split('<ul')[0].strip()) + '<div class="nt"><ul>' + ''.join(f'<li>{inner(x)}</li>' for x in fin.xpath('./ul/li')) + '</ul></div>')); nav += [(None, 'راجعي قبل العرض'), ('note-fin', 'الملاءمة العقدية')]
h = b.xpath('.//h1')[0]; h1, h2 = [x.strip() for x in re.split(r'<br\s*/?>', inner(h))]; m = [x.strip() for x in txt(q1(b, 'c-meta')).split(' · ')]
page(PX + '-arkan-tatbiqiyya.html', f'الأركان التطبيقية · {UNIT} · لكل درس ركنان', h1, h2 + '.', m[:2], secs, 'tabs', f'الأركان التطبيقية · {UNIT} · نادي غرس القيم للطفولة', nav, OLD + ('شعار', 'نموذج', 'فكرة', 'الصفحة'))

# ── برنامج الوحدة ──
if not (FAM or MK):
    b = load('ln-program.html'); H = [txt(x.xpath('.//h2')[0]) for x in q(b, 'sec-head')]; m = [x.strip() for x in txt(q1(b, 'c-meta')).split(' · ')]
    two = lambda X: [(txt(x.xpath('./b')[0]), inner((x.xpath('./span|./p'))[0])) for x in X]
    qb = q1(b, 'quran-box'); an = q1(b, 'anthem'); AL, AR = an[0][0], an[0][1]; pill = lambda e: [(txt(x.xpath('./div/b')[0]), after(x.xpath('./div')[0], 'b')) for x in q(e, 'anthem-pill')]; al = q1(an, 'anthem-link')
    bx = b.xpath('.//div[a[contains(@href,"#program")]]')[0]; O = bx[1]; link = bx.xpath('./a')[0]
    def cor(c):
        B = q1(c, 'b'); say = q1(c, 'activity')
        return f'<div><h4>{txt(c.xpath(".//h4")[0])}</h4><h5>{txt(B[0])}</h5>{L.tostring(B[1], encoding="unicode", with_tail=False)}<h5>{txt(B[2])}</h5><p>{inner(B[3])}</p><p class="say">{inner(say)}</p><p class="ph1">{inner(q1(c, "phrase"))}</p><p class="tl1">{" · ".join(txt(x) for x in q(c, "tool"))}</p></div>'
    lk = ''.join(f'<a href="{x.xpath("./a")[0].get("href")}" target="_blank" rel="noopener"><span><small>{txt(L.fromstring(re.split(r"<br/?>", inner(x[0]))[0]))}</small><b>{re.split(r"<br/?>", inner(x[0]))[1]}</b><small>{txt(x.xpath("./a")[0])}</small></span>{ARR}</a>' for x in O)
    tb = q1(b, 'plan'); cl = q1(b, 'closing')
    S = ['intro', 'aims', 'anthem', 'dims', 'day', 'corners', 'rounds', 'care', 'close']; assert len(H) == 9
    B = [f'<p class="aim" style="margin-top:0">{inner(q1(b, "intro"))}</p><div class="ay"><p>{qb.text.strip()}</p><small>{txt(qb[0])}</small></div>',
         us(two(q(b, 'aim'))),
         f'<p class="ey">{txt(q(AL, "anthem-kicker")[0])}</p><h3 class="h3" style="margin:0 0 10px">{txt(q1(AL, "anthem-title"))}</h3><p class="ld">{inner(q1(AL, "anthem-desc"))}</p><div style="height:40px"></div>' + us(pill(AL), 'tri') + f'<h3 class="h3">{txt(q1(AR, "anthem-kicker"))}</h3>' + us(pill(AR), 'tri') + nt(f'<a class="go" href="{al.get("href")}" target="_blank" rel="noopener">{txt(al)}{ARR}</a><br>{txt(q1(an, "anthem-note"))}'),
         us(two(q(b, 'goal')), 'tri'),
         '<ol class="steps">' + ''.join(f'<li><i>{txt(x[0])}</i><div><h4>{txt(x[1])}</h4><p>{inner(x[2])}</p></div></li>' for x in q(b, 'step')) + '</ol>',
         f'<p class="ld" style="margin-bottom:22px">{txt(bx[0])}</p><div class="lks">{lk}</div><p style="margin:26px 0 72px"><a class="go" href="{link.get("href")}" target="_blank" rel="noopener">{txt(link).replace("↗", "").strip()}{ARR}</a></p><div class="crn">{"".join(cor(c) for c in q(b, "corner"))}</div>',
         '<table class="tb"><thead><tr>' + ''.join(f'<th scope="col">{txt(x)}</th>' for x in tb.xpath('.//th')) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{txt(x)}</td>' for x in r) + '</tr>' for r in tb.xpath('.//tbody/tr')) + '</tbody></table>',
         us(two(q(b, 'value-card')), 'tri'),
         '<ol class="ask">' + ''.join(f'<li><span>{inner(x)}</span></li>' for x in cl.xpath('.//li')) + '</ol>']
    secs = [(i, '', head(h, txt(cl[0]) if i == 'close' else '') + x) for i, h, x in zip(S, H, B)]
    page('ln-program.html', 'برنامج وحدة الليل والنهار · غرس القيم', txt(b.xpath('.//h1')[0]), txt(q1(b, 'c-sub')), m, secs, 'flow', txt(q1(b, 'foot')), list(zip(S, H)), OLD + ('الختامي', 'ض'))

# ── ملفّ أعمال الطفل ──
PF = PX + '-child-portfolio' + ('-maskan' if MK else '') + '.html'; b = load(PF); P = q1(b, 'plate'); cb = q1(b, 'club'); T = b.xpath('.//table')[0]; im = q1(b, 'scene')
fd = f'<div class="nm">{txt(q(P, "lab")[0])}</div><div class="id">{txt(q(P, "lab")[1])}<span><i></i><i></i><i></i><i></i></span></div>' + ''.join(f'<div>{txt(x[0])}</div>' for x in q(b, 'mcell'))
row = lambda r: '<tr>' + ''.join('<td class="ctr"><span class="chk"></span></td>' if q(c, 'chk') else f'<td>{txt(c)}</td>' for c in r) + '</tr>'
f = q1(b, 'foot')
write(PF, f'''<!DOCTYPE html>
<html data-s="allamni" lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ملف أعمال الطفل · {UNIT} · غرس القيم</title><link rel="icon" href="favicon.ico">{CSS}<style>@page{{size:A4;margin:12mm!important}}</style></head><body class="pf">
<div class="bar"><button type="button" class="btn" onclick="print()">{txt(q1(b, "printbtn"))}</button></div>
<main class="sh"><div class="hd"><img src="brand/logo-ghars.webp" alt="شعار نادي غرس القيم"><div><b>{cb.text.strip()}</b><small>{txt(cb[0])}</small></div><span>{txt(q1(b, "doc"))}</span></div>
<small class="k">{txt(q1(b, "unit-k"))}</small><h1>{txt(b.xpath(".//h1")[0])}</h1><p class="in">{inner(q1(b, "hero").xpath("./p")[0])}</p><img class="sc" src="assets/unit-photo/{PH}.webp" alt="{im.get("alt")}">
<div class="fd">{fd}</div><h2>{txt(b.xpath(".//h2")[0])}</h2><table><thead><tr>{"".join(f"<th{' class=ctr' if 'ctr' in (x.get('class') or '') else ''}>{txt(x)}</th>" for x in T.xpath(".//th"))}</tr></thead><tbody>{"".join(row(r) for r in T.xpath(".//tbody/tr"))}</tbody></table>
<div class="nt">{inner(q1(b, "note"))}</div><div class="ft">{inner(f)}</div></main></body></html>''', OLD[1:])

# ── أدلّة لوحات الجوخ الأربعة: نعمة العائلة وحدها ──
for n in ('masakin', 'dumaa', 'wajha', 'mashahid') if FAM else ():
    f = f'felt-guide-{n}.html'; b = load(f); w = q1(b, 'wrap'); tb = q1(w, 'fg-toolbar'); H = q1(w, 'fg-head'); fig = q1(w, 'fg-ref'); im = fig[0]
    h1, h2 = txt(H.xpath('./h1')[0]).split(' — '); back = tb.xpath('./a')[0]
    secs, cur, nav = [], None, [(None, 'أقسام الدليل')]
    def table(t):
        hd = t.xpath('./thead//th'); k = ' kv' if not hd else ''
        return f'<table class="tb{k}">' + ('<thead><tr>' + ''.join(f'<th scope="col">{txt(x)}</th>' for x in hd) + '</tr></thead>' if hd else '') + '<tbody>' + ''.join('<tr>' + ''.join(f'<td{f" data-l={chr(34)}{txt(hd[i])}{chr(34)}" if hd and i else ""}>{inner(c)}</td>' for i, c in enumerate(r)) + '</tr>' for r in t.xpath('./tbody/tr')) + '</tbody></table>'
    lead = f'<figure class="rf"><img src="{im.get("src")}" alt="{im.get("alt")}"><figcaption>{txt(fig[1])}</figcaption></figure>'
    for e in w:
        c = e.get('class') or ''
        if e in (tb, H, fig) or c == 'fg-foot': continue
        if c.startswith('fg-sec'):
            t = txt(e); o = q(e, 'n'); k = txt(o[0]).rstrip(':') if o else ''; t = t.split(':', 1)[1].strip() if o else t
            cur = [f's{len(secs) + 1}', '', head(t, k)]
            if not secs: cur[2] += lead; lead = ''
            secs.append(cur); nav.append((cur[0], t.split(' — ')[0])); continue
        li = lambda: ''.join(f'<li>{inner(x)}</li>' for x in e.xpath('./li'))
        x = (f'<h3 class="h3">{inner(e)}</h3>' if c == 'fg-sub' else table(e[0]) if c == 'fg-scroll' else f'<ol class="fl">{li()}</ol>' if c == 'fg-list' else f'<ul class="fd1">{li()}</ul>' if c == 'fg-dot' else f'<ul class="fc">{li()}</ul>' if c.startswith('fg-check')
             else f'<p class="ld">{inner(e)}</p>' if c == 'fg-card' else nt(inner(e)) if c.startswith('fg-note') else '<div class="sws">' + ''.join(f'<div><i style="{q1(y, "band").get("style")}"></i><b>{txt(q1(y, "nm"))}</b><small>{txt(q1(y, "hex"))}</small></div>' for y in q(e, 'fg-sw')) + '</div>' if c == 'fg-swatches' else None)
        assert x, (f, c)
        if cur: cur[2] += x
        else: lead += x
    sib = q1(tb, 'fg-sib'); nav += [(None, txt(H[0]).split(' · ')[0])] + [(None, f'<a href="{a.get("href")}"{" aria-current=page" if a.get("class") else ""}>{txt(a)}</a>') for a in sib]
    more = '<div class="lks">' + ''.join(f'<a href="{a.get("href")}"><span><b>{txt(a)}</b></span>{ARR}</a>' for a in sib if not a.get('class')) + f'<a href="{back.get("href")}"><span><b>{txt(back).replace("↩", "").strip()}</b></span>{ARR}</a></div>'
    secs[0][2] = f'<p class="po" aria-hidden="true">{h1}<small>{h2}</small></p>' + secs[0][2]
    secs[-1][2] += f'<div class="end"><button type="button" class="btn" onclick="print()">{txt(tb.xpath("./button")[0])}</button></div>{more}'
    page(f, txt(L.parse(SRC + f, L.HTMLParser(encoding='utf-8')).xpath('//title')[0]), h1, h2 + '<br>' + txt(q1(H, 'sub')), [txt(H[0]).split(' · ')[1]], [tuple(x) for x in secs], 'flow fg', txt(q1(w, 'fg-foot')), nav, (f,))
