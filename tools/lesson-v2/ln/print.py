"""بطاقات وحدة «الليل والنهار» وأوراق طباعتها بالتصميم المعتمد: python -X utf8 tools/lesson-v2/ln/print.py
النصوص تُقرأ من src/cards (تُعدَّل هناك لا في الناتج). البطاقات تُبنى على ورقة A4 كبطاقات «أنا مؤمن»،
وأوراق الأركان تبقى ببنائها ومقاساتها، وتُلبَس print-ln.css فوق تنسيقها."""
import re, sys, glob, html, os
import lxml.html as L
sys.path.insert(0, 'tools/lesson-v2'); import palette
V = 'n1'; SRC = 'tools/lesson-v2/src/cards/'
NAME = {s[0]: s[1] for s in palette.SUB}; NAME['ohb'] = 'أحبك ربي'
COL = {s[0]: (s[5], s[6]) for s in palette.SUB}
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
    open(f, 'w', encoding='utf-8', newline='\n').write(s)
    norm = lambda t: set(re.findall(r'[ء-ٰٟ-ۓ٠-٩]+', t)); body = lambda t: ' '.join(L.fromstring(re.sub(r'<(style|script).*?</\1>', '', t, flags=re.S)).body.itertext())
    old = open(SRC + f, encoding='utf-8').read(); miss = sorted(norm(body(old)) - norm(body(s))); im = lambda t: set(re.findall(r'src="([^"]+)"', t))
    if miss or im(old) - im(s): print('غاب', f, miss, im(old) - im(s))
def page(f, sub, h1, p, btn, sheets, extra=''):
    write(f, f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" style="{root(sub)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{re.sub('<[^>]+>', '', h1)} · الليل والنهار · {NAME[sub]}</title><link rel="icon" href="brand/logo-ghars.webp">
<link rel="stylesheet" href="assets/lesson-v2/print.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/print-ln.css?v={V}"></head><body class="cd">
<div class="bar"><h1>{h1}</h1><p>{p}</p>{extra}<button class="go" onclick="print()">{btn}</button></div>
<main>{''.join(f'<div class="a4"><div class="p {c}">{b}</div></div>' for c, b in sheets)}</main></body></html>''')
def grid(cells, rows, cls=''):
    """ورقات بعمودين؛ تُكمَّل الخانة الفارغة بالشعار"""
    n = rows*2; o = []
    for k in range(0, len(cells), n):
        g = cells[k:k+n]; r = -(-len(g)//2) if len(cells) > n and k else rows
        g += [f'<div class="c e">{LOGO}</div>']*(r*2-len(g)); o.append((cls, f'<div class="grid g{r}" style="--r:{r}">{"".join(g)}</div>'))
    return o
sub_of = lambda f: re.match(r'ln-(\w+)-', f)[1]
for f in sorted(os.path.basename(x) for x in glob.glob(SRC + 'ln-*cards.html')):
    s, b = load(f); sub = sub_of(f); hd = q(b, 'head')[0]; h1, p = inner(hd.xpath('.//h1')[0]), inner(hd.xpath('.//p')[0]); btn = txt(q(b, 'printbtn')[0]); extra = ''
    if q(b, 'fcard'):   # بطاقات العرض: صورة كبيرة، بطاقتان في الورقة
        C = []
        for c in q(b, 'fcard'):
            i = q(c, 'pic')[0].xpath('.//img')[0]; g, t = txt(q(c, 'corner-badge')[0]), txt(q(c, 'lbl')[0])
            C.append(f'<article><img src="{i.get("src")}" alt="{i.get("alt")}"><h2>{"" if bare(g) == bare(t) else f"<small>{g}</small>"}{t}</h2><p>{inner(q(c, "sub")[0])}</p></article>')
        S = [('', f'<div class="fc n{len(C[k:k+2])}">{"".join(C[k:k+2])}</div>') for k in range(0, len(C), 2)]
    elif q(b, 'dcard') or q(b, 'wcard'):
        d = bool(q(b, 'dcard')); C = [f'<article class="c"><h2><small>{txt(q(c, "dc-top" if d else "wc-top")[0])}</small>{txt(q(c, "dc-text" if d else "wc-word")[0])}</h2><span class="br">{LOGO}{txt(q(c, "dc-brand" if d else "wc-mat")[0])}</span></article>' for c in q(b, 'dcard' if d else 'wcard')]
        S = grid(C, 2 if len(C) == 4 else 3 if len(C) <= 6 else 4, 'mid tw')
        extra = ''.join(f'<p>{txt(x)}</p>' for x in q(b, 'sec'))
    elif q(b, 'pc'):    # كلّ اسم ومعناه متجاوران، ولهما نصفا شكلٍ واحد
        G = [q(g, 'pc') for g in q(b, 'grid')]; la = [txt(x) for x in q(b, 'sec')]; assert len(G[0]) == len(G[1]) == 3
        g = ''.join(f'<article class="c k{i}{" lg" if len(bare(txt(x))) > 34 else ""}"><h2><small>{l}</small>{inner(x)}</h2></article>' for i in range(3) for x, l in ((G[0][i], la[0]), (G[1][i], la[1])))
        S = [('half mt2', f'<div class="grid m3">{g}</div>')]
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
        S = grid(C, 3, 'sit') + [('key', f'<h2>{h.text.strip()}</h2><p class="ld">{cut.lstrip("— ")}</p>' + ''.join(f'<h3>{txt(x[0])}</h3>{out(x[1])}' for x in q(k, 'tkey-col')))]
        df = [out(x) for x in b if x.tag == 'svg']; S[0] = (S[0][0], ''.join(df) + S[0][1])
    page(f, sub, h1, p, btn, S, extra)
# علوم السورة: كبطاقات سورة النازعات المعتمدة
f = 'surah-ulum-fajr-cards.html'; s, b = load(f); s = s[s.index('<body>'):]
board = s[s.index('<div class="bc-top">'):s.index('<div class="sec"><b>٢)')].rstrip().removesuffix('</div>').replace('<div class="bc-quote">”</div>', '').replace('class="t"', 'class="vt"').replace('class="a"', 'class="va"')
T, A = [[(txt(q(x, 'b')[0]), txt(q(x, 'cap')[0])) for x in q(b, 'mcard') if c in x.get('class')] for c in ('title', 'ans')]; assert len(T) == len(A) == 4
card = lambda i, c, x: f'<div class="a4"><div class="p ls q q{i} {c}"><h2{" class=num" if x[0] == "٣٠" else " class=w2" if " " in x[0] else ""}><small>{x[1]}</small>{x[0]}</h2></div></div>'
hd = q(b, 'head')[0]
page(f, 'kitabi', inner(hd.xpath('.//h1')[0]), inner(hd.xpath('.//p')[0]), 'طباعة البطاقات', [('ls bd', board + '</div></div><div class="two"><div>' + ''.join(card(i, 'tt', T[i]) + card(i, 'an', A[i]) for i in range(4)))], f'<p>{inner(q(b, "hint")[0])}</p><style>@page{{size:A4 landscape!important}}</style>')
# أوراق الأركان وأوراق العمل: البناء نفسه، وتنسيق الوحدة الجديد فوقه
SUBP = dict(a='allamni', k='kitabi', l='lisani', o='ohb', r='rasuli', m='maharati', d_='adab', p='allamni', d='allamni', aqmar='allamni', faida='allamni', shajara='kitabi', mizan='kitabi')
def psub(f):
    if 'lugha' in f: return 'lisani'
    if 'math' in f: return 'maharati'
    if 'kitabi' in f: return 'kitabi'
    k = f[9:-5]; return SUBP.get(k) or SUBP['d_' if k[:2] == 'd_' else k[0]]
FIT = {'ln-kitabi-assessment-fajr.html': 0.82, 'ln-lugha-harakat-worksheet.html': 0.91, 'ln-math-num-worksheet.html': 0.88, 'ln-print-a2a.html': 0.94, 'ln-print-l1a.html': 0.94, 'ln-print-l3b.html': 0.73}  # ورقات تُصغَّر قليلًا لتُطبع على صفحة واحدة
GI = r'\s*<i class="gi[^"]*">.*?</i>'
for f in sorted(os.path.basename(x) for x in glob.glob(SRC + 'ln-print-*.html') + glob.glob(SRC + 'ln-*worksheet.html') + [SRC + 'ln-kitabi-assessment-fajr.html']):
    s, b = load(f); sub = psub(f); tip = q(b, 'tip')
    for z in ('sub', 'foot', 'printbtn', 't', 'badge'): s = re.sub(rf'(<(\w+) class="{z}"[^>]*>)((?:(?!</\2>).)*?)(</\2>)', lambda m: m[1] + re.sub(GI, '', m[3], flags=re.S).strip() + m[4], s, flags=re.S)
    s = re.sub(r'(?i)#(0d6e6e|1e5631|2d7a4b|2c6a4d|1f4a39|14402e|12857f)\b', COL[sub][0], s)
    title = re.search(r'<title>(.*?)</title>', s)[1].split(' · ')
    s = s.replace('</head>', f'<link rel="icon" href="brand/logo-ghars.webp"><link rel="stylesheet" href="assets/lesson-v2/print-ln.css?v={V}"><style>@page{{size:A4;margin:12mm}}{'@media print{.sheet{zoom:%s}}' % FIT[f] if f in FIT else ""}</style></head>', 1).replace('<html', f'<html style="{root(sub)}"', 1).replace('<body', '<body class="sk"', 1)
    if tip: s = re.sub(r'<p class="tip">(.*?)</p>', lambda m: f'<div class="bar"><p>{m[1]}</p><button class="go" onclick="print()">طباعة</button></div>', s, flags=re.S)
    else:
        b0 = txt(q(b, 'printbtn')[0]); s = re.sub(r'<button class="printbtn".*?</button>', '', s, flags=re.S); s = re.sub(r'(<body[^>]*>)', lambda m: m[1] + f'<div class="bar"><button class="go" onclick="print()">{b0}</button></div>', s, count=1)
    if d5 := re.fullmatch(r'ln-print-d([1-5])\.html', f): s = s.replace('<button class="go"', f'<a class="go" style="display:inline-flex;align-items:center;text-decoration:none;background:none;color:var(--act);box-shadow:inset 0 0 0 1.5px" href="ln-arkan-ayyam.html#d{d5[1]}">شرح تنفيذ الأركان</a><button class="go" style="margin-inline-start:0"', 1)
    write(f, s)
print('تمّت بطاقات الوحدة وأوراقها')
