"""خزانة المعلمة والفهارس الثلاثة بالتصميم المعتمد: python -X utf8 tools/lesson-v2/index_pages.py
تُقرأ كلّها من اللقاءات والمطبوعات المنشورة (ملفّات git) عند كلّ تشغيل، فلا تتقادم. لا يُخترع عزو: كلّ مدخل منصوص في لقائه."""
import re, html, subprocess, sys, collections
import lxml.html as L
sys.path.insert(0, 'tools/lesson-v2'); import palette
PAL = {s[0]: s[5] for s in palette.SUB}
esc = lambda t: html.escape(t, quote=True)
txt = lambda e: re.sub(r'\s+', ' ', ''.join(e.itertext())).strip()
q = lambda e, k: e.xpath(f'.//*[contains(concat(" ",normalize-space(@class)," ")," {k} ")]')
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'); EN = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
num = lambda n: str(n).translate(AR)
ref = lambda t: re.sub(r'(?<=[٠-٩])\s*[-–]\s*(?=[٠-٩])', '–', t.translate(AR)).strip(' ،')
cnt = lambda n, one, two, few, many: one if n == 1 else two if n == 2 else f'{num(n)} {few if 3 <= n % 100 <= 10 else many}'
TR = [f for f in subprocess.run(['git', 'ls-files', '*.html'], capture_output=True).stdout.decode('utf8').split('\n') if f and '/' not in f and f[0] != '_']
RAW = {f: open(f, encoding='utf-8').read() for f in TR}
def doc(f):
    d = L.fromstring(RAW[f])
    for s in d.xpath('//script|//style'): s.drop_tree()
    return d
title = lambda f: html.unescape(re.sub(r'\s+', ' ', re.search(r'<title>(.*?)</title>', RAW[f], re.S)[1])).strip()

UNITS = [('am', 'أنا مخلوق كرّمني الله'), ('amn', 'أنا مؤمن'), ('fam', 'نعمة العائلة'), ('mk', 'نعمة المسكن'), ('ln', 'الليل والنهار')]
UN = dict(UNITS); UO = {u: i for i, (u, _) in enumerate(UNITS)}
SUBJ = [('allamni', 'علّمني ربي'), ('kitabi', 'كتابي المنير'), ('rasuli', 'قال رسولي'), ('ohb', 'أحبّك ربّي'), ('adab', 'أدب واقتداء'), ('lisani', 'لساني عربي'), ('maharati', 'مهاراتي'), ('markaz-lugha', 'مركز اللغة'), ('markaz-math', 'مركز الرياضيات')]
SN = dict(SUBJ); SO = {s: i for i, (s, _) in enumerate(SUBJ)}; SO.update(days=-1, misc=99)
def unit(f):
    m = re.match(r'(amn|am|mk|ln)-', f)
    if m: return m[1]
    if f.startswith('surah-ulum'): return {'naba': 'am', 'naziat': 'amn', 'infitar': 'fam', 'fajr': 'ln'}[f.split('-')[2]]
    return 'fam'
def subj(f):
    t = title(f)
    if 'markaz-lugha' in f: return 'markaz-lugha'
    if 'markaz-math' in f: return 'markaz-math'
    f = f.replace('adab-iqtida', 'adab').replace('qal-rasuli', 'rasuli')
    return next((s for s, _ in SUBJ if re.search(rf'(^|-){s}-', f)), 'allamni' if re.match(r'family-lesson', f) else None)

# ── اللقاءات ──
LES = {}
for f in TR:
    if re.fullmatch(r'(amn-|am-|mk-|ln-)?[a-z-]+-lesson\d+a?\.html|amn-allamni-midreview\.html', f) and 'lesson-v2' in RAW[f]:
        u, s = unit(f), subj(f); assert s, f
        n = re.sub(r'\s*·\s*(وحدة [^·]+|' + '|'.join(map(re.escape, [*SN.values(), 'أحبك ربي'])) + r')\s*(?=·|$)', '', title(f)).strip(' ·')
        m = re.search(r'lesson(\d+)(a?)', f); LES[f] = dict(u=u, s=s, n=n, k=(UO[u], SO[s], int(m[1]) if m else 4.5, m[2] if m else ''), d=doc(f))
order = lambda fs: sorted(set(fs), key=lambda f: LES[f]['k'])
def links(fs, hsh='', ctx=''):
    """روابط اللقاءات مجموعةً بالوحدة ثمّ المادّة"""
    o = ''
    for u, n in UNITS:
        G = collections.OrderedDict()
        for f in order(fs):
            if LES[f]['u'] == u: G.setdefault(LES[f]['s'], []).append(f)
        if G: o += f'<div class="un"><h4>{n}</h4><ul>' + ''.join(f'<li class="it" data-s="{esc(" ".join((ctx, n, SN[s])))}"><a href="{f}{hsh(f) if callable(hsh) else hsh}" target="_blank" rel="noopener"><i style="--k:{PAL[s]}"></i>{SN[s]}<b>{esc(LES[f]["n"])}</b></a></li>' for s, F in G.items() for f in F) + '</ul></div>'
    return o

# ── القالب ──
PAGES = [('khizanat-almuallima.html', 'خزانة المعلمة'), ('fahras-ayat.html', 'فهرس الآيات'), ('fahras-ahadith.html', 'فهرس الأحاديث'), ('fahras-tarbawi.html', 'الفهرس التربويّ')]
CREDIT = re.search(r'<div class="gq-dev-credit">.*?</div>', RAW['amn-allamni-lesson1.html'], re.S)[0]
def page(f, lead, ph, secs, navt, kind):
    """secs: [(id, الاسم, العدد, المحتوى)]"""
    h1 = dict(PAGES)[f]; V = 'ix3'
    css = ''.join(f'<link rel="stylesheet" href="assets/lesson-v2/{c}.css?v={V}">' for c in ('subjects', 'unit', 'side-ln', 'index-pages'))
    nv = ''.join(f'<a href="#{i}"><span>{n}</span><small>{c}</small></a>' for i, n, c, _ in secs)
    sib = ''.join(f'<a href="{g}"{" aria-current=page" if g == f else ""}>{n}</a>' for g, n in PAGES)
    o = f'''<!DOCTYPE html>
<html data-s="allamni" lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h1} · غرس القيم</title><link rel="icon" href="favicon.ico">{css}</head><body class="sp ix {kind}">
<header class="ixh"><div class="top"><a class="logo" href="index.html"><img src="brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>العودة إلى الرئيسية</span></a><nav class="sib" aria-label="الخزانة والفهارس">{sib}</nav></div>
<div class="ixc"><h1>{h1}</h1><p>{lead}</p></div></header>
<div class="find" role="search"><label><span class="vh">بحث في {h1}</span><input id="q" type="search" placeholder="{ph}" autocomplete="off"></label><output id="n" aria-live="polite"></output></div>
<nav class="mob" data-nav aria-label="أقسام الصفحة"><div>{nv}</div></nav><div class="shell"><aside class="side"><nav data-nav aria-label="أقسام الصفحة"><p>{navt}</p>{nv}</nav></aside><main id="main">{"".join(f'<section class="sec" id="{i}"><header class="ph"><h2>{n}</h2></header>{b}</section>' for i, n, _, b in secs)}<p id="empty" hidden>لا نتيجة بهذا اللفظ. جرّبي كلمةً أقصر، أو اسم المادّة.</p></main></div>
<footer><p>{h1} · دليل معلمة غرس القيم</p>{CREDIT}</footer><script src="assets/lesson-v2/index-pages.js?v={V}"></script></body></html>'''
    bad = [h for h in re.findall(r'href="([^"#:]+\.html)', o) if h not in RAW]; assert not bad, bad[:5]
    open(f, 'w', encoding='utf-8', newline='\n').write(o); print(f, 'أقسام', len(secs), 'حجم', len(o) // 1024, 'ك')

# ── خزانة المعلمة ──
PR = [f for f in TR if re.search('print|cards', f) and re.match(r'(amn|am|mk|ln|fam|family|kitabi|qal|adab|lisani|maharati|ohb|surah|markaz)-', f) and 'prompts' not in f]
USE = collections.defaultdict(list)
for f, l in LES.items():
    for h in set(re.findall(r'href="([^"#?]+\.html)', RAW[f])):
        if h in PR: USE[h].append(f)
COR = {}  # ورقة ← (المادّة، الدرس) من صفحة الأركان التطبيقيّة
for f in ('mk-arkan-tatbiqiyya.html', 'ln-arkan-tatbiqiyya.html', 'family-arkan-tatbiqiyya.html'):
    for s in L.fromstring(RAW[f]).xpath('//section[@id]'):
        for a in s.xpath('./article'):
            for h in a.xpath('.//a[contains(@class,"btn")]/@href'): COR.setdefault(h.split('#')[0], (s.get('id'), txt(a.xpath('./h3')[0]), f))
ORD = ['الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس', 'السابع', 'الثامن', 'التاسع', 'العاشر', 'الحادي عشر', 'الثاني عشر', 'الثالث عشر', 'الرابع عشر']
DROP = [*UN.values(), 'وحدة الليل والنهار', 'وحدة نعمة المسكن', 'وحدة نعمة العائلة', 'وحدة أنا مؤمن', 'أنا مخلوق', 'المسكن', 'العائلة', *SN.values(), 'أحبك ربي', 'أحبّك ربي']
def name(f):
    t = title(f); K = 'بطاقات' if 'cards' in f else 'أوراق'
    t = re.sub(r'^(ورقة طباعة|حزمة طباعة|بطاقات العرض)\s*(·|—|(?=أركان))\s*', '', t)
    P = [p.strip() for p in re.split(r'\s+(?:·|—)\s+', t)]; kp = [p for p in P if p not in DROP and p != '٤ أركان' and not re.fullmatch(r'غرس القيم.*', p)]
    if len(kp) > 1 and kp[0] == 'بطاقات': kp = kp[1:]
    n = ' · '.join(kp) or t; return ('بطاقات' if 'بطاقات' in n else K), n
R = []
for f in PR:
    u = unit(f); K, n = name(f); us = [x for x in order(USE[f]) if LES[x]['u'] == u] or order(USE[f]); d = re.search(r'-print-d(\d+)\.html', f)
    if d: s, k = 'days', (int(d[1]),)
    elif us and subj(f): s = subj(f); k = (LES[us[0]]['k'][2], 0 if K == 'بطاقات' else 1)
    elif f in COR: s = COR[f][0]; m = re.search('الدرس (' + '|'.join(sorted(ORD, key=len, reverse=True)) + ')', COR[f][1]); k = (ORD.index(m[1]) + 1 if m else 50, 2)
    elif us: s = LES[us[0]]['s']; k = (LES[us[0]]['k'][2], 1)
    else: s, k = 'misc', (0,)
    if s == 'program': s = 'misc'  # أنشطة برنامج الوحدة
    assert s in SO, (f, s)
    R.append(dict(f=f, u=u, s=s, k=k, K=K, n=n, us=us))
def row(r):
    w = [f'<a href="{x}" target="_blank" rel="noopener">{esc(LES[x]["n"])}</a>' for x in r['us'][:3]]
    if len(r['us']) > 3: w.append(f'ولقاءات أخرى ({num(len(r["us"]) - 3)})')
    if not w and r['f'] in COR: g = COR[r['f']]; w = [f'<a href="{g[2]}#{g[0]}" target="_blank" rel="noopener">{esc(g[1])}</a>']
    return f'<li class="it" data-s="{esc(" ".join((UN[r["u"]], SN.get(r["s"], "أركان الأيام حزمة"), r["K"], title(r["f"]))))}"><a class="rw" href="{r["f"]}" target="_blank" rel="noopener">{"" if r["s"] == "days" else "<small>" + r["K"] + "</small>"}<b>{esc(r["n"])}</b><span>فتح وطباعة</span></a>' + (f'<p>{"، ".join(w)}</p>' if w and r['s'] != 'days' else '') + '</li>'
secs = []
for u, n in UNITS:
    X = [r for r in R if r['u'] == u]; b = ''
    for s in sorted({r['s'] for r in X}, key=SO.get):
        Y = sorted((r for r in X if r['s'] == s), key=lambda r: (r['k'], r['f']))
        b += f'<div class="g"><h3 style="--k:{PAL.get(s, "#8A7A66")}">{ {"days": "حزم أركان الأيام", "misc": "موادّ أخرى"}.get(s) or SN[s]}</h3><ul class="rows">{"".join(map(row, Y))}</ul></div>'
    secs.append((u, n, num(len(X)), b))
page('khizanat-almuallima.html', f'كلُّ المطبوعات والبطاقات في مكانٍ واحد: {cnt(len(R), "", "", "موارد", "موردًا")}، مرتّبةً بالوحدة ثمّ المادّة ثمّ اللقاء.', 'ابحثي باسم المورد: بطاقات المواقف، أركان اليوم…', secs, 'الوحدات', 'khz')

# ── فهرس الآيات ──
SUR = 'الفاتحة البقرة آل_عمران النساء المائدة الأنعام الأعراف الأنفال التوبة يونس هود يوسف الرعد إبراهيم الحجر النحل الإسراء الكهف مريم طه الأنبياء الحج المؤمنون النور الفرقان الشعراء النمل القصص العنكبوت الروم لقمان السجدة الأحزاب سبأ فاطر يس الصافات ص الزمر غافر فصلت الشورى الزخرف الدخان الجاثية الأحقاف محمد الفتح الحجرات ق الذاريات الطور النجم القمر الرحمن الواقعة الحديد المجادلة الحشر الممتحنة الصف الجمعة المنافقون التغابن الطلاق التحريم الملك القلم الحاقة المعارج نوح الجن المزمل المدثر القيامة الإنسان المرسلات النبأ النازعات عبس التكوير الانفطار المطففين الانشقاق البروج الطارق الأعلى الغاشية الفجر البلد الشمس الليل الضحى الشرح التين العلق القدر البينة الزلزلة العاديات القارعة التكاثر العصر الهمزة الفيل قريش الماعون الكوثر الكافرون النصر المسد الإخلاص الفلق الناس'.split()
SUR = [s.replace('_', ' ') for s in SUR]; assert len(SUR) == 114; SI = {s: i + 1 for i, s in enumerate(SUR)}
LEN = dict(zip(range(1, 115), map(int, '7 286 200 176 120 165 206 75 129 109 123 111 43 52 99 128 111 110 98 135 112 78 118 64 77 227 93 88 69 60 34 30 73 54 45 83 182 88 75 85 54 53 89 59 37 35 38 29 18 45 60 49 62 55 78 96 29 22 24 13 14 11 11 18 12 12 30 52 52 44 28 28 20 56 40 31 50 40 46 42 29 19 36 25 22 17 19 26 30 20 15 21 11 8 8 19 5 8 8 11 11 8 3 9 5 4 7 3 6 3 5 4 5 6'.split())))
NM = '|'.join(sorted(map(re.escape, SUR), key=len, reverse=True))
PAT = re.compile(rf'[\(\[]\s*(?:من |آية |سورة )*({NM})\s*[:،]?\s+?(?:الآية |الآيات |الآيتان )?([٠-٩0-9]+(?:\s*[–\-،]\s*[٠-٩0-9]+)*)\s*[\)\]]|[\(\[]\s*({NM})\s*:\s*([٠-٩0-9]+(?:\s*[–\-،]\s*[٠-٩0-9]+)*)\s*[\)\]]')
AY = collections.defaultdict(set); PAS = collections.defaultdict(list)
KS = {'am': 'النبأ', 'amn': 'النازعات', 'fam': 'الانفطار', 'mk': 'الانفطار', 'ln': 'الفجر'}
for f, l in LES.items():
    t = re.sub(r'\s+', ' ', ' '.join(l['d'].body.itertext()))
    for m in PAT.finditer(t):
        s, a = (m[1], m[2]) if m[1] else (m[3], m[4]); a = ref(a); N = [int(x.translate(EN)) for x in re.findall('[٠-٩]+', a)]
        if max(N) > LEN[SI[s]]: print('رقم آية خارج السورة', f, s, a); continue
        AY[(SI[s], N[0], N[-1], a)].add(f)
    if l['s'] == 'kitabi':
        m = re.search(r'([٠-٩0-9]+)\s*[–\-]\s*([٠-٩0-9]+)', l['n']); PAS[KS[l['u']]].append((f, ref(f'{m[1]}–{m[2]}') if m else None))
def rng(a):  # أرقام آيات المقطع كلّها، ليأتي البحث برقم آيةٍ في وسطه
    N = [int(x.translate(EN)) for x in re.findall('[٠-٩]+', a)]; return ' '.join(map(num, range(N[0], N[-1] + 1))) if N else ''
secs = []; b = ''
for s in sorted(PAS, key=SI.get):
    b += f'<div class="g pas"><h3 style="--k:{PAL["kitabi"]}">سورة {s}</h3><ul class="rows">' + ''.join(f'<li class="it" data-s="سورة {s} {UN[LES[f]["u"]]} كتابي المنير الآية {rng(a or "")}"><a class="rw" href="{f}" target="_blank" rel="noopener"><small>{f"الآيات {a}" if a else "السورة"}</small><b>{esc(LES[f]["n"])}</b><span>{UN[LES[f]["u"]]}</span></a></li>' for f, a in sorted(PAS[s], key=lambda x: LES[x[0]]['k'])) + '</ul></div>'
secs.append(('hifz', 'مقاطع كتابي المنير', num(sum(map(len, PAS.values()))), b))
PART = [('a', 'من الفاتحة إلى التوبة', 1, 9), ('b', 'من يونس إلى العنكبوت', 10, 29), ('c', 'من الروم إلى الحجرات', 30, 49), ('d', 'من ق إلى المرسلات', 50, 77), ('e', 'جزء عمّ', 78, 114)]
for i, n, x, y in PART:
    S = sorted({k[0] for k in AY if x <= k[0] <= y}); b = ''
    for s in S:
        K = sorted(k for k in AY if k[0] == s); b += f'<div class="g"><h3>سورة {SUR[s-1]}</h3>'
        for k in K:
            w = 'الآية' if re.fullmatch('[٠-٩]+', k[3]) else 'الآيتان' if k[2] - k[1] == 1 else 'الآيات'; F = AY[k]
            li = links(F, ctx=f"سورة {SUR[s-1]} {w} الآية {rng(k[3])}")
            b += f'<div class="va"><b>{w} {k[3]}</b><div>{li}</div></div>' if len(F) <= 4 else f'<details class="v"><summary><b>{w} {k[3]}</b><small>{cnt(len(F), "لقاء واحد", "لقاءان", "لقاءات", "لقاءً")}</small></summary>{li}</details>'
        b += '</div>'
    secs.append((i, n, num(sum(1 for k in AY if x <= k[0] <= y)), b))
page('fahras-ayat.html', 'الآيات الواردة في اللقاءات بترتيب المصحف، ومع كلّ آية اللقاءات التي وردت فيها.', 'ابحثي بالسورة أو رقم الآية: النحل ٧٨', secs, 'الآيات', 'aya')

# ── فهرس الأحاديث ──
plain = lambda t: re.sub('[أإآٱ]', 'ا', re.sub('[ًٌٍَُِّْٰـ]', '', t))
def key(m):
    z = re.search('«(.*)', m); w = re.findall('[ء-ي]+', plain(z[1] if z else m)); return ' '.join(w[:3])
HD = collections.OrderedDict()
for f in order(LES):
    for h in q(LES[f]['d'], 'hadith'):
        r = (q(h, 'cref') + q(h, 'ref'))
        if not r: continue
        t = ref(txt(r[0])) if not re.search('[0-9]', txt(r[0])) else txt(r[0]).translate(AR); r[0].drop_tree(); m = re.sub(r'\s+([.،])', r'\1', txt(h)); HD.setdefault(key(m), []).append((m, t, f))
from hadith_extra import ADD, MORE
BODY = {f: plain(re.sub(r'\s+', ' ', ' '.join(l['d'].body.itertext()))) for f, l in LES.items()}
def where(p): p = re.compile(p); return [f for f in order(LES) if p.search(BODY[f])]
for k, p in MORE.items():
    assert k in HD, (k, list(HD)); m, t, _ = HD[k][0]; have = {v[2] for v in HD[k]}
    HD[k] += [('', t, f) for f in where(p) if f not in have]
for s, m, t, p in ADD:
    F = where(p); assert F, p; HD[p] = [(m, t, f) for f in F]
FIX = {p: s for s, _, _, p in ADD}
SRC = [('mtfq', 'متّفقٌ عليه'), ('bkh', 'صحيح البخاريّ'), ('mslm', 'صحيح مسلم'), ('trm', 'سنن الترمذيّ'), ('snn', 'كتب السنّة الأخرى')]
def src(t): return 'mtfq' if 'البخاري' in t and 'مسلم' in t else 'bkh' if 'البخاري' in t else 'mslm' if 'مسلم' in t else 'trm' if 'الترمذي' in t else None
G = collections.defaultdict(list)
for k, V in HD.items():
    m, t, _ = max(V, key=lambda v: (bool(src(v[1]) == 'mtfq'), len(v[0]))); s = FIX.get(k) or src(t); assert s, t
    a, _, c = t.replace('عليه — ', 'عليه: ').partition(' — '); F = {v[2] for v in V}; ctx = plain(m) + ' ' + t
    li = links(F, ctx=ctx); few = len(F) <= 3
    G[s].append((len(G[s]), f'<article class="hd g"><p class="mt">{esc(m)}</p><p class="tk"><b>{esc(a)}</b>{f"<span>{esc(c)}</span>" if c else ""}</p>' + (f'<div class="few">{li}</div>' if few else f'<details class="v"><summary><b>اللقاءات التي ورد فيها</b><small>{cnt(len(F), "", "", "لقاءات", "لقاءً")}</small></summary>{li}</details>') + '</article>'))
secs = [(i, n, num(len(G[i])), ''.join(x for _, x in G[i])) for i, n in SRC if G[i]]
page('fahras-ahadith.html', f'{cnt(len(HD), "", "", "أحاديث", "حديثًا")} بلفظها وتخريجها، ومع كلّ حديث اللقاءات التي ورد فيها.', 'ابحثي بلفظ الحديث أو مصدره…', secs, 'المصدر', 'hds')

# ── الفهرس التربويّ ──
FA = [('ind', 'حسب المؤشّر'), ('dur', 'حسب المدّة'), ('non', 'بلا أدوات'), ('kid', 'حسب نوع الطفل'), ('loc', 'حسب موضع التنفيذ')]
T = {i: collections.defaultdict(set) for i, _ in FA}; AN = {}
for f, l in LES.items():
    P = l['d'].xpath('//*[@id="pilaj"]')
    for c in (q(P[0], 'rem') if P else []):
        h = q(c, 'remh')[0]; T['ind'][txt(h.xpath('.//b')[0])].add(f)
        for p in map(txt, q(h, 'pill')):
            if re.search('دقائق|دقيقة', p): T['dur'][ref(re.sub(r'^نحو ', '', p))].add(f)
            else: T['loc'][re.sub('[«»]', '', p).strip(' ·').replace('في موقفٍ', 'عند موقفٍ')].add(f)
    if P and 'إن تعذّرت' in txt(P[0]): T['non']['نشاطٌ بلا أدوات'].add(f)
    for k in ('الخجول', 'مَن يحتاج وقتًا أطول', 'النشيط'):
        for x in l['d'].body.iter():
            if isinstance(x.tag, str) and k in (x.text or ''):
                p = [y.get('id') for y in x.iterancestors() if 'panel' in (y.get('class') or '').split()]
                if p: T['kid'][k].add(f); AN[(k, f)] = p[0]; break
secs = []
for i, n in FA:
    V = sorted(T[i], key=lambda v: (int(re.search('[٠-٩]+', v)[0].translate(EN)) if i == 'dur' else 0, -len(T[i][v]), v))
    print(n, [(v, len(T[i][v])) for v in V])
    secs.append((i, n, num(len(V)), ''.join(f'<details class="v"{" open" if len(V) == 1 else ""}><summary><b>{esc(v)}</b><small>{cnt(len(T[i][v]), "لقاء واحد", "لقاءان", "لقاءات", "لقاءً")}</small></summary>{links(T[i][v], (lambda f, v=v: "#" + AN[(v, f)]) if i == "kid" else "#pilaj", ctx=v)}</details>' for v in V)))
page('fahras-tarbawi.html', 'أين أجد علاجًا لمؤشّرٍ ما؟ نشاطًا بلا أدوات؟ معالجةً لطفلٍ خجول؟ كلُّ رابطٍ يفتح اللقاء على موضع العلاج نفسه.', 'ابحثي: وجدانيّ، ٣ دقائق، الخجول، الركن…', secs, 'نوع الدعم', 'trb')

if 'list' in sys.argv:
    for r in sorted(R, key=lambda r: (UO[r['u']], SO[r['s']], r['k'])): print(r['u'], r['s'], r['f'], '|', r['n'], '|', [LES[x]['n'] for x in r['us'][:2]] or COR.get(r['f']))
