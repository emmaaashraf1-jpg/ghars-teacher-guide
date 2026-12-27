"""بطاقات وحدة «الليل والنهار» وأوراق طباعتها بالتصميم المعتمد: python -X utf8 tools/lesson-v2/ln/print.py
وبطاقات «نعمة العائلة» بالبناء نفسه: python -X utf8 tools/lesson-v2/ln/print.py fam
وبطاقات «نعمة المسكن» كالعائلة: python -X utf8 tools/lesson-v2/ln/print.py mk [بادئة الناتج للمعاينة]
وبطاقات «أنا مخلوق»: python -X utf8 tools/lesson-v2/ln/print.py am
النصوص تُقرأ من src/cards (تُعدَّل هناك لا في الناتج). البطاقات تُبنى على ورقة A4 كبطاقات «أنا مؤمن»،
وأوراق الأركان تبقى ببنائها ومقاساتها، وتُلبَس print-ln.css فوق تنسيقها."""
import re, sys, glob, html, os, json
import lxml.html as L
sys.path.insert(0, 'tools/lesson-v2'); import palette
V = 'n1'; SRC = 'tools/lesson-v2/src/cards/'
NAME = {s[0]: s[1] for s in palette.SUB}; NAME['ohb'] = 'أحبك ربي'
COL = {s[0]: (s[5], s[6]) for s in palette.SUB}
MK = sys.argv[1:2] == ['mk']; AM = sys.argv[1:2] == ['am']; FAM = MK or AM or sys.argv[1:2] == ['fam']; UNIT = 'نعمة المسكن' if MK else 'أنا مخلوق كرّمني الله' if AM else 'نعمة العائلة' if FAM else 'الليل والنهار'; OUT = (sys.argv[2:] + [''])[0]  # المسكن يلبس تنسيق العائلة نفسه
CSS = ''.join(f'<link rel="stylesheet" href="assets/lesson-v2/{c}.css?v={v}">' for c, v in [('print', V), ('print-ln', V)] + [('print-fam', 'f2')]*FAM + [('print-mk', 'm2')]*MK)
root = lambda s: f'--act:{COL[s][0]};--leaf:{COL[s][1]}'
LOGO = '<img src="brand/logo-ghars.webp" alt="">'
q = lambda e, k: e.xpath(f'.//*[contains(concat(" ",normalize-space(@class)," ")," {k} ")]')
txt = lambda e: re.sub(r'\s+', ' ', e.text_content()).strip()
def inner(e): return re.sub(r'\s+', ' ', html.escape(e.text or '', quote=False) + ''.join(L.tostring(c, encoding='unicode') for c in e)).strip()
out = lambda e: L.tostring(e, encoding='unicode', with_tail=False)
bare = lambda t: re.sub(r'[ً-ْٰ]', '', t)
def load(f):
    s = open(SRC + f, encoding='utf-8').read(); return s, L.fromstring(s).body
def write(f, s):
    open(OUT + f, 'w', encoding='utf-8', newline='\n').write(s)
    norm = lambda t: set(re.findall(r'[ء-ٰٟ-ۓ٠-٩]+', t)); body = lambda t: ' '.join(L.fromstring(re.sub(r'<(style|script).*?</\1>', '', t, flags=re.S)).body.itertext())
    old = open(SRC + f, encoding='utf-8').read(); miss = sorted(norm(body(old)) - norm(body(s))); im = lambda t: set(re.findall(r'src="([^"]+)"', t))
    if miss or im(old) - im(s): print('غاب', f, miss, im(old) - im(s))
def page(f, sub, h1, p, btn, sheets, extra=''):
    write(f, f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" style="{root(sub)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{re.sub('<[^>]+>', '', h1)} · {UNIT} · {NAME[sub]}</title><link rel="icon" href="brand/logo-ghars.webp">
{CSS}</head><body class="cd">
<div class="bar"><h1>{h1}</h1><p>{p}</p>{extra}<button class="go" onclick="print()">{btn}</button></div>
<main>{''.join(f'<div class="a4"><div class="p {c}">{b}</div></div>' for c, b in sheets)}</main></body></html>''')
def grid(cells, rows, cls=''):
    """ورقات بعمودين؛ تُكمَّل الخانة الفارغة بالشعار"""
    n = rows*2; o = []
    for k in range(0, len(cells), n):
        g = cells[k:k+n]; r = -(-len(g)//2) if len(cells) > n and k else rows
        g += [f'<div class="c e">{LOGO}</div>']*(r*2-len(g)); o.append((cls, f'<div class="grid g{r}" style="--r:{r}">{"".join(g)}</div>'))
    return o
sub_of = lambda f: {'family': 'allamni', 'qal': 'rasuli'}.get(k := re.match(r'(?:ln-|mk-|am-)?(\w+)-', f)[1].split('-')[0], k)
two = lambda b, k: ('duo', ''.join(f'<article class="{"no" if "no" in c.get("class") or "bad" in c.get("class") else ""}"><h2>{c.text.strip()}</h2><p>{txt(c[0])}</p></article>' for c in q(b, k)))
def keypage(b):
    k = q(b, 'keypage')[0]; return ('key', f'<h2>{txt(k.xpath("./h2")[0])}</h2><p class="ld">{txt(k.xpath("./p")[0])}</p>' + ''.join(f'<h3>{txt(q(c, "kcat")[0])}</h3><p class="kl">{txt(q(c, "klist")[0])}</p>' for c in q(k, 'kcol')))
CARDS = glob.glob(SRC + 'mk-*cards.html') if MK else glob.glob(SRC + 'am-*cards.html') if AM else [x for x in glob.glob(SRC + '*cards.html') if not re.match(r'(ln|amn|mk|am|surah)-', os.path.basename(x))] if FAM else glob.glob(SRC + 'ln-*cards.html')
for f in sorted(map(os.path.basename, CARDS)):
    s, b = load(f); sub = sub_of(f); hd = q(b, 'head')[0]; h1, p = inner(hd.xpath('.//h1')[0]), inner(hd.xpath('.//p')[0]); btn = txt(q(b, 'printbtn')[0]); extra = ''
    if q(b, 'fcard'):   # بطاقات العرض: صورة كبيرة، بطاقتان في الورقة
        C = []
        for c in q(b, 'fcard'):
            i = q(c, 'pic')[0].xpath('.//img'); i = f'<img src="{i[0].get("src")}" alt="{i[0].get("alt")}"{' style="object-fit:contain"' if AM and re.search(r"sura-qalb|ws-am/(nabat|zahra|thamra|raghif|qamh)", i[0].get("src")) else ""}>' if i else f'<div class="lp">{txt(q(c, "letterpic")[0])}</div>'; g, p0 = ' '.join(map(txt, q(c, 'corner-badge') + q(c, 'num'))), inner(q(c, 'sub')[0])
            if q(c, 'lbl'): t = txt(q(c, 'lbl')[0])
            else: t, p0 = p0.split(' — ', 1)  # بطاقات مراحل الخلق: الاسم أوّل الجملة
            C.append(f'<article>{i}<h2>{"" if bare(g) in (bare(t), "") else f"<small>{g}</small>"}{t}</h2><p>{p0}</p></article>')
        S = [('', f'<div class="fc n{len(C[k:k+2])}{" one" if FAM and len(C) == 1 or (MK or AM) and len(C[k:k+2]) == 1 else ""}">{"".join(C[k:k+2])}</div>') for k in range(0, len(C), 2)]; extra = ''.join(f'<p>{inner(x)}</p>' for x in q(b, 'note'))
    elif q(b, 'pc-num') or q(b, 's-num'):   # خطوات مرقّمة، ثمّ بطاقتان كبيرتان
        d = bool(q(b, 'pc-num')); C = [f'<article class="c"><span class="n">{txt(q(c, "pc-num" if d else "s-num")[0])}</span><h2>{txt(q(c, "dc-text" if d else "s-t")[0])}</h2>' + ('' if d else f'<p>{txt(q(c, "s-d")[0])}</p>') + '</article>' for c in q(b, 'dcard' if d else 'scard')]
        S = grid(C, len(C)//2, 'st') + [two(b, 'rcard' if d else 'ccard')]; extra = ''.join(f'<p>{txt(x)}</p>' for x in q(b, 'sec'))
    elif q(b, 'lafz'):  # ألفاظ السورة، ولكلّ فئة لونها
        var = dict(re.findall(r'--(\w+)-tx:(#\w+)', s)); ac = {'g': var['grn'], 'a': var['gold'], 'p': var['pur']}
        C = [f'<article class="c" style="--ac:{ac[c.get("class").split()[1]]}"><i class="st"></i><h2><small>{txt(q(c, "cat")[0])}</small><span>{txt(q(c, "lafz")[0])}</span></h2><p>{inner(q(c, "pos")[0])}</p></article>' for c in q(b, 'wcard')]
        S = grid(C, 4, 'lf'); extra = '<div class="legend">' + ''.join(f'<span><span class="sw" style="background:{ac[x.get("class").split()[1]]}"></span>{txt(x)}</span>' for x in q(b, 'lg')) + '</div>' + ''.join(f'<p>{inner(x)}</p>' for x in q(b, 'note'))
    elif q(b, 'dc-img') or q(b, 'wc-img'):  # صورة وكلمة، ستّ في الورقة
        d = bool(q(b, 'dcard')); C = []
        for c in q(b, 'dcard' if d else 'wcard'):
            i = q(c, 'dc-img' if d else 'wc-img')[0].xpath('.//img')[0]; C.append(f'<article class="c"><img src="{i.get("src")}" alt="{i.get("alt")}"><h2><small>{txt(q(c, "dc-top" if d else "wc-top")[0])}</small>{txt(q(c, "dc-text" if d else "wc-word")[0])}</h2><span class="br">{LOGO}{txt(q(c, "dc-brand" if d else "wc-mat")[0])}</span></article>')
        S = grid(C, 2 if len(C) <= 4 else 3, 'pw') + ([keypage(b)] if q(b, 'keypage') else [])
    elif q(b, 'dcard') or q(b, 'wcard'):
        d = bool(q(b, 'dcard')); C = [f'<article class="c"><h2>{''.join(f'<small>{txt(x)}</small>' for x in q(c, "dc-top" if d else "wc-top"))}{txt(q(c, "dc-text" if d else "wc-word")[0])}</h2><span class="br">{LOGO}{txt(q(c, "dc-brand" if d else "wc-mat")[0])}</span></article>' for c in q(b, 'dcard' if d else 'wcard')]
        S = grid(C, 2 if len(C) == 4 or MK and len(C) < 4 else 3 if len(C) <= 6 else 5 if FAM and len(C) in (9, 10) else 4, 'mid tw')
        if q(b, 'keypage'): S.append(keypage(b))
        extra = ''.join(f'<p>{txt(x)}</p>' for x in q(b, 'sec'))
    elif q(b, 'pc'):    # كلّ اسم ومعناه متجاوران، ولهما نصفا شكلٍ واحد
        G = [q(g, 'pc') for g in q(b, 'grid')]; la = [txt(x) for x in q(b, 'sec')]; m = len(G[0]); assert m == len(G[1]) <= 5
        if q(b, 'qv'):  # الآية بخطّ المصحف ورقمها تحتها
            g = ''.join(f'<article class="c k{i}{" lg" if len(bare(txt(x))) > 34 else ""}"><h2 class="ay">{txt(q(x, "qv")[0])}<em>{txt(x.xpath("./small")[0])}</em></h2></article><article class="c k{i}"><h2>{inner(y)}</h2></article>' for i, (x, y) in enumerate(zip(*G)))
        else: g = ''.join(f'<article class="c k{i}{" xl" if len(bare(txt(x))) > 90 else " lg" if len(bare(txt(x))) > 34 else ""}"><h2><small>{l}</small>{inner(x)}</h2></article>' for i in range(m) for x, l in ((G[0][i], la[0]), (G[1][i], la[1])))
        S = [('half mt2', f'<div class="grid m{m}">{g}</div>')]
    elif q(b, 'acard'): # كلّ بطاقة في ورقة
        S = []
        for c in q(b, 'acard'):
            t = q(c, 'ac-title')[0]; S.append(('big1' + (' no' if t.get('style') else ''), f'<span class="br">{LOGO}{txt(q(c, "ac-brand")[0])}<i>{txt(q(c, "ac-badge")[0])}</i></span><h2>{txt(t)}</h2><p class="ds">{txt(q(c, "ac-desc")[0])}</p><p class="ky">{inner(q(c, "ac-key")[0])}</p>'))
    else:               # بطاقات المواقف ومفتاح المعلمة
        var = dict(re.findall(r'--(\w+):(#\w+)', s)); acc = dict(re.findall(r'\.mcard\.(\w+)\{--accent:var\(--(\w+)\)', s)); C = []
        for c in q(b, 'mcard'):
            k = c.get('class').split()[1]; t = txt(q(c, 'mc-q')[0]); t = t[1:].strip() + '؟' if t[0] == '؟' else t
            C.append(f'<article class="c" style="--ac:{var[acc[k]]}"><i class="st"></i>{inner(q(c, "mc-scene")[0])}<h2>{txt(q(c, "mc-txt")[0])}</h2><p>{t}</p><span class="br">{txt(q(c, "brand")[0])}</span></article>')
        assert len(C) == 6; leg = out(q(b, 'legend')[0]); leg = re.sub(r'var\(--(\w+)\)', lambda m: var[m[1]], leg)
        extra = leg + ''.join(f'<p>{inner(x)}</p>' for x in q(b, 'note'))
        k = q(b, 'tkey')[0]; h = k.xpath('.//h2')[0]; cut = txt(q(h, 'cut')[0])
        S = grid(C, 3, 'sit') + [('key', f'<h2>{h.text.strip()}</h2><p class="ld">{cut.lstrip("— ")}</p>' + ''.join(f'<h3>{txt(x[0])}</h3>{out(x[1])}' + ''.join(out(y) if MK and y.tag == 'ul' else f'<p class="kl">{txt(y)}</p>' for y in x[2:]) for x in q(k, 'tkey-col')))]
        df = [out(x) for x in b if x.tag == 'svg']; S[0] = (S[0][0], ''.join(df) + S[0][1])
    page(f, sub, h1, p, btn, S, extra)
# علوم السورة: كبطاقات سورة النازعات المعتمدة
if MK: page = lambda *a: None  # علوم الانفطار بُنيت مع العائلة
f = f'surah-ulum-{"naba" if AM else "infitar" if FAM else "fajr"}-cards.html'; s, b = load(f); s = s[s.index('<body>'):]
board = s[s.index('<div class="bc-top">'):s.index('<div class="sec"><b>٢)')].rstrip().removesuffix('</div>').replace('<div class="bc-quote">”</div>', '').replace('class="t"', 'class="vt"').replace('class="a"', 'class="va"')
T, A = [[(txt(q(x, 'b')[0]), txt(q(x, 'cap')[0])) for x in q(b, 'mcard') if c in x.get('class')] for c in ('title', 'ans')]; assert len(T) == len(A) == 4
card = lambda i, c, x: f'<div class="a4"><div class="p ls q q{i} {c}"><h2{" class=num" if x[0].isdigit() else " class=w2" if " " in x[0] else ""}><small>{x[1]}</small>{x[0]}</h2></div></div>'
hd = q(b, 'head')[0]
page(f, 'kitabi', inner(hd.xpath('.//h1')[0]), inner(hd.xpath('.//p')[0]), 'طباعة البطاقات', [('ls bd', board + '</div></div><div class="two"><div>' + ''.join(card(i, 'tt', T[i]) + card(i, 'an', A[i]) for i in range(4)))], f'<p>{inner(q(b, "hint")[0])}</p><style>@page{{size:A4 landscape!important}}</style>')
# أوراق الأركان وأوراق العمل: البناء نفسه، وتنسيق الوحدة الجديد فوقه
SUBP = dict(a='allamni', k='kitabi', l='lisani', o='ohb', r='rasuli', m='maharati', d_='adab', p='allamni', d='allamni', aqmar='allamni', faida='allamni', shajara='kitabi', mizan='kitabi')
def psub(f):
    if 'assessment' in f: return 'kitabi'
    if FAM: return {'d': 'allamni', 'fb': 'kitabi', 'fd': 'adab', 'fe': 'allamni', 'fgl': 'markaz-lugha', 'fgm': 'markaz-math', 'fh': 'maharati', 'fo': 'ohb', 'fr': 'rasuli', 'fs': 'lisani'}[(MK and 'f' or '')*(not re.match(r'\w+-print-d\d', f)) + re.match(r'\w+-print-([a-z]+?)\d', f)[1]]
    if 'lugha' in f: return 'lisani'
    if 'math' in f: return 'maharati'
    if 'kitabi' in f: return 'kitabi'
    k = f[9:-5]; return SUBP.get(k) or SUBP['d_' if k[:2] == 'd_' else k[0]]
FIT = {'ln-kitabi-assessment-fajr.html': 0.82, 'ln-print-a2a.html': 0.94, 'ln-print-l1a.html': 0.94, 'ln-print-l3b.html': 0.73}  # ورقات تُصغَّر قليلًا لتُطبع على صفحة واحدة
U = 'mk' if MK else 'am' if AM else 'fam'
# أوراق العائلة: كلّ ورقة تُكبَّر حتّى تملأ A4؛ المقاسات من fit.mjs في ملفّ fit-fam.json
ZF = f'tools/lesson-v2/ln/fit-{U}.json'; ZOOM = json.load(open(ZF, encoding='utf-8')) if FAM and os.path.exists(ZF) else {}
GI = r'\s*<i class="gi[^"]*">.*?</i>'
for f in sorted(os.path.basename(x) for x in glob.glob(SRC + U + '-print-*.html') + [SRC + 'mk-kitabi-assessment-infitar.html']*MK) if FAM else sorted(os.path.basename(x) for x in glob.glob(SRC + 'ln-print-*.html') + [SRC + 'ln-kitabi-assessment-fajr.html']):
    s, b = load(f); sub = psub(f); tip = q(b, 'tip')
    for z in ('sub', 'foot', 'printbtn', 't', 'badge'): s = re.sub(rf'(<(\w+) class="{z}"[^>]*>)((?:(?!</\2>).)*?)(</\2>)', lambda m: m[1] + re.sub(GI, '', m[3], flags=re.S).strip() + m[4], s, flags=re.S)
    s = re.sub(r'(?i)#(0d6e6e|1e5631|2d7a4b|2c6a4d|1f4a39|14402e|12857f)\b', COL[sub][0], s)
    if FAM:
        for a, c in (('9ab0b6', 'B9ADA3'), ('b9c9c6', 'B9ADA3'), ('cdbf9f', 'B9ADA3'), ('f7fbfa', 'F7F3EE'), ('fbfdfc', 'FBF9F6'), ('eaf4f2', 'F1ECE5'), ('f2faf9', 'F7F3EE'), ('cfe7e4', 'E3DBD2'), ('dfe6e5', 'E3DBD2'), ('0b5c5c', COL[sub][0][1:]), ('0b5057', COL[sub][0][1:]), ('3a2a06', 'ffffff')): s = re.sub(f'(?i)#{a}\\b', '#' + c, s)
        if re.match(r'(fam|mk)-print-d\d\.', f) and not MK: s = ''.join(x.replace('<div class="cards">', '<div class="cards c2">') if x.count('<div class="cards') == 1 else x for x in re.split(r'(?=<div class="sheet")', s))
        if MK or AM:  # ورقة فيها صفّ بطاقات واحد: تكبر بطاقاتها لتملأ الصفحة
            s = ''.join(re.sub(r'class="cutrow( four)?"', r'class="cutrow\1 solo"', x) if x.count('class="cutrow') == 1 and not (AM and 'class="scene' in x) and not re.search(r'class="(match|cards|summary|house)"', x) else x for x in re.split(r'(?=<div class="sheet")', s))
        s = s.replace('content:counter(s)', 'content:counter(s,arabic-indic)')
        z = iter(ZOOM.get(f, [])); s = re.sub(r'<div class="sheet"', lambda m: m[0] + f' style="--z:{next(z, 1)}"', s)
    s = s.replace('</head>', f'<link rel="icon" href="brand/logo-ghars.webp"><link rel="stylesheet" href="assets/lesson-v2/print-ln.css?v={V}">{'<link rel="stylesheet" href="assets/lesson-v2/print-fam.css?v=f2">' if FAM else ''}{'<link rel="stylesheet" href="assets/lesson-v2/print-mk.css?v=m2">' if MK or AM else ''}{'<link rel="stylesheet" href="assets/lesson-v2/print-am-sheets.css?v=a3">' if AM else ''}<style>@page{{size:A4;margin:12mm}}{'@media print{.sheet{zoom:%s}}' % FIT[f] if f in FIT else ""}</style></head>', 1).replace('<html', f'<html style="{root(sub)}"', 1).replace('<body', f'<body class="sk{" fs" if FAM else ""}{" let" if FAM and (sub in ("lisani", "markaz-lugha") or "fb3a" in f) else ""}"', 1)
    if f == 'mk-kitabi-assessment-infitar.html': s = s.replace('</head>', '<style>.sheet .badge{background:none!important;color:var(--t2)!important;padding:0!important;border-radius:0!important;font-size:14px}.sheet .head{border-bottom-width:1px!important}.sheet .qbox{border:0!important}.mrow{height:60px}.mrow .mitem{height:60px;min-height:0}.act .hint{margin-inline:37px 0!important;font-size:14px}.act-h h2{font-size:19px}.sheet td,.sheet th{font-size:15px}td .chk{vertical-align:middle}.act{margin-top:16px!important}.mitem,.qbox .q{font-size:17px}.mcol.ayat .mitem{font-size:20px}</style></head>', 1)  # بلا شارة ولا شريط جانبيّ، وصفوف التوصيل متحاذية
    if tip: s = re.sub(r'<p class="tip">(.*?)</p>', lambda m: f'<div class="bar"><p>{m[1]}</p><button class="go" onclick="print()">طباعة</button></div>', s, flags=re.S)
    else:
        b0 = txt(q(b, 'printbtn')[0]); s = re.sub(r'<button class="printbtn".*?</button>', '', s, flags=re.S); s = re.sub(r'(<body[^>]*>)', lambda m: m[1] + f'<div class="bar"><button class="go" onclick="print()">{b0}</button></div>', s, count=1)
    if d5 := re.fullmatch(r'(?:ln|fam|mk)-print-d([1-5])\.html', f): s = s.replace('<button class="go"', f'<a class="go" style="display:inline-flex;align-items:center;text-decoration:none;background:none;color:var(--act);box-shadow:inset 0 0 0 1.5px" href="{"mk" if MK else "family" if FAM else "ln"}-arkan-ayyam.html#d{d5[1]}">شرح تنفيذ الأركان</a><button class="go" style="margin-inline-start:0"', 1)
    write(f, s)
print('تمّت البطاقات والأوراق')
if not FAM and not OUT: exec(open('tools/lesson-v2/ln/fill_sheets.py', encoding='utf-8').read())   # أوراق الليل والنهار تملأ الصفحة
