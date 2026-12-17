"""مكتبات أدوات الأركان بالتصميم المعتمد: python -X utf8 tools/lesson-v2/adawat.py [funun]
الأصل الآن src/adawat/<k>.html وصوره في assets/adawat/<k>/ (استُخرجت من صفحات «ملفات/تصنيف الأركان» القديمة، وحُذفت تلك الصفحات 2026-12-17). عدّل النصّ في src لا في الناتج."""
import re, sys, os, io, glob, base64, html
import lxml.html as L
from PIL import Image, ImageOps
LIB = {'funun': ('فنوني', 'ركن فنوني الجميلة'), 'adrak': ('أدرك', ''), 'aqra': ('أقرأ', ''), 'aktashif': ('أكتشف', ''), 'dukkan': ('الدكان', ''),
       'maskan': ('ركن_المسكن', ''), 'bina': ('البناء', ''), 'raml': ('الرمل', ''), 'hadiqa': ('الخارجية', '')}
CROP = {'funun': {24: (.02, 0, .08, .04), 25: (.08, 0, .08, .05), 26: (.06, 0, .06, .05), 27: (.08, 0, .08, .05)}}  # لقطات شاشة: أسهم ونقاط التطبيق خارج الصورة
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'); num = lambda n: str(n).translate(AR)
txt = lambda e: re.sub(r'\s+', ' ', ''.join(e.itertext())).strip()
esc = lambda t: html.escape(t, quote=True)
inner = lambda e: re.sub(r'\s+', ' ', html.escape(e.text or '', quote=False) + ''.join(L.tostring(c, encoding='unicode') for c in e)).strip()
CREDIT = re.search(r'<div class="gq-dev-credit">.*?</div>', open('amn-allamni-lesson1.html', encoding='utf-8').read(), re.S)[0]

def jsdata(h):
    """«أكتشف ما حولي» يبني جداوله بسكربت: تُقرأ بياناته بـnode وتُكتب جداول ثابتة"""
    import subprocess, json
    s = re.findall(r'(?s)<script[^>]*>(.*?)</script>', h)[0]; s = s[:s.find('function esc')]
    D = json.loads(subprocess.run(['node', '-e', s + ';console.log(JSON.stringify({functions,catalog,inventory,activity}))'], capture_output=True, encoding='utf-8').stdout)
    tr = lambda R, hd: f'<table><tr>{"".join(f"<th>{esc(x)}</th>" for x in hd)}</tr>' + ''.join('<tr>' + ''.join(f'<td>{esc(x)}</td>' for x in r) + '</tr>' for r in R) + '</table>'
    cat = ''.join(f'<h3>{esc(c["title"])}</h3>' + tr(c['items'], ['الرمز', 'الأداة أو الوسيلة', 'الاستخدامات التعليمية الممكنة']) + (f'<div class="note"><strong>ضابط أو ملاحظة:</strong> {esc(c["note"])}</div>' if c.get('note') else '') + (f'<p><strong>موضوعات يمكن خدمتها:</strong> {esc(c["topics"])}</p>' if c.get('topics') else '') for c in D['catalog'])
    h = re.sub(r'<div id="catalogRoot"></div>', cat, h)
    for k, hd in (('functions', None), ('inventory', None), ('activity', None)):
        h = re.sub(rf'(<table>(?:(?!</table>).)*?)<tbody id="{k}Table"></tbody>', lambda m: m[1] + '<tbody>' + ''.join('<tr>' + ''.join(f'<td>{esc(x)}</td>' for x in r) + '</tr>' for r in D[k]) + '</tbody>', h, flags=re.S)
    if 'id="activityTable"' in h: h = h.replace('<table id="activityTable"></table>', tr(D['activity'], ['', '']))
    return h

def extract(k, key):
    src, d = f'tools/lesson-v2/src/adawat/{k}.html', f'assets/adawat/{k}'
    if os.path.exists(src): return
    f = [x for x in glob.glob('ملفات/تصنيف الأركان/*.html') if key in x][0]; os.makedirs(d, exist_ok=True); n = [0]
    def r(m):
        n[0] += 1; p = f'{d}/{n[0]:02}.webp'; i = ImageOps.exif_transpose(Image.open(io.BytesIO(base64.b64decode(m[1])))).convert('RGB')
        a, b, c, e = CROP.get(k, {}).get(n[0], (0,) * 4); w, h = i.size; i = i.crop((round(w * a), round(h * b), round(w * (1 - c)), round(h * (1 - e))))
        i.thumbnail((1100, 1100), Image.LANCZOS); i.save(p, quality=78, method=6); return p
    h = re.sub(r'data:image/[a-z+]+;base64,([A-Za-z0-9+/=\s]+)', r, open(f, encoding='utf-8').read())
    if 'catalogRoot' in h: h = jsdata(h)
    b = L.fromstring(re.sub(r'(?s)<(style|script).*?</\1>', '', h)).body
    for x in b.xpath('.//nav|.//footer'): x.drop_tree()
    for g in b.xpath('.//figure'):  # رقم اللقطة واسم ملفّها لا يلزمان المعلمة
        im = g.xpath('.//img')[0]; bt = g.xpath('.//button[@data-caption or @data-cap]'); cap = bt[0].get('data-caption') or bt[0].get('data-cap') if bt else im.get('alt'); par = g.getparent()
        par.replace(g, L.fragment_fromstring(f'<figure><img src="{im.get("src")}" alt="{esc(cap)}"><figcaption>{esc(cap)}</figcaption></figure>'))
    open(src, 'w', encoding='utf-8', newline='\n').write(L.tostring(b, encoding='unicode', pretty_print=True))

ph = lambda h, p='': f'<header class="ph"><h2>{h}</h2>{f"<p class=ld>{p}</p>" if p else ""}</header>'
rows = lambda s: [[inner(c) for c in r.xpath('./td')] for r in s.xpath('.//tr') if r.xpath('./td')]
seek = lambda p: f'<label class="sk"><span>بحث</span><input type="search" placeholder="{p}"></label><p class="no" hidden>لا نتيجة لهذا البحث.</p>'
card = lambda t, R, blank: f'<div class="adc"><h3>{t}</h3><dl>' + ''.join(f'<div><dt>{a}</dt><dd{"" if b else " class=bl"}>{b}</dd></div>' for a, b in R) + f'</dl><button type="button" class="btn" data-card>طباعة البطاقة</button></div>'
H2 = lambda s: re.sub(r'^[^:]{3,14}:\s*', '', txt(s.xpath('.//h2')[0]))

def build(k):
    key, name = LIB[k]; extract(k, key); b = L.document_fromstring(open(f'tools/lesson-v2/src/adawat/{k}.html', encoding='utf-8').read()).body
    S = {s.get('id'): s for s in b.xpath('.//section[@id]')}; secs = []
    D = S['definition']; I = S['identity']; P = D.xpath('./p'); idn = I.xpath('./div')[0]
    o = ph(H2(D)) + ''.join(f'<p class="{"ld" if i == 0 else "tx"}">{inner(p)}</p>' for i, p in enumerate(P)) + '<ul class="dots two">' + ''.join(f'<li>{inner(x)}</li>' for x in D.xpath('./ul/li')) + '</ul>'
    o += f'<h3 class="h3">{H2(S["functions"])}</h3><div class="us tri">' + ''.join(f'<div class="u"><h4>{a}</h4><p>{c}</p></div>' for a, c in rows(S['functions'])) + '</div>'
    o += f'<figure class="idn"><figcaption>{H2(I)}</figcaption><blockquote>{inner(idn)}</blockquote>' + ''.join(f'<p>{inner(p)}</p>' for p in I.xpath('./p')) + '</figure>'
    secs.append(('taarif', 'التعريف بالركن', o))
    V = S['visual']; o = ph(H2(V)) + seek('ألوان، مقصّات، خرز، مرايل، بطاقات…'); n = 0
    for g in V.xpath('.//section'):
        F = g.xpath('.//figure'); n += len(F)
        o += f'<div class="gr"><h3 class="h3">{txt(g.xpath(".//h3")[0])}</h3><p class="tx">{txt(g.xpath(".//p")[0])}</p><div class="adp">'
        for f in F:
            im = f.xpath('.//img')[0]; w, h = Image.open(im.get('src')).size; c = txt(f.xpath('./figcaption')[0])
            o += f'<figure class="it"><button type="button" data-zoom aria-label="تكبير الصورة"><img src="{im.get("src")}" width="{w}" height="{h}" alt="{esc(c)}" loading="lazy"></button><figcaption>{c}</figcaption></figure>'
        o += '</div></div>'
    secs.append(('suwar', 'الركن بالصور', o))
    C = S['catalog']; cd = S['coding']; o = ph(H2(C)) + seek('اسم الأداة أو استعمالها أو رمزها…'); n2 = 0
    for h in C.xpath('.//h3'):
        t = next(x for x in h.itersiblings() if x.tag == 'table' or x.xpath('.//table')); R = rows(t); n2 += len(R)
        o += f'<div class="gr"><h3 class="h3">{txt(h)}</h3><ul class="adt">' + ''.join(f'<li class="it"><b>{a[1]}</b><p>{a[2]}</p><small>{num(a[0])}</small></li>' for a in R) + '</ul></div>'
    U = S['consumables']; o += f'<div class="gr"><h3 class="h3">{H2(U)}</h3><p class="tx">{txt(U.xpath("./p")[0])}</p><ul class="adt">' + ''.join(f'<li class="it"><b>{a[1]}</b><small>{num(a[0])}</small></li>' for a in rows(U)) + '</ul></div>'
    o += f'<aside class="nt"><b>{H2(cd)}:</b> ' + num(' '.join(inner(x) for x in cd.xpath('./p|./div'))) + '</aside>'
    secs.append(('adawat', 'الأدوات والخامات', o))
    G = S['guidelines']; o = ph(H2(G)) + '<ol class="gd">'
    for h in G.xpath('./h3'):
        o += f'<li><h3>{re.sub(r"^[0-9٠-٩]+[.] *", "", txt(h))}</h3>'
        for x in h.itersiblings():
            if x.tag == 'h3': break
            o += f'<p>{inner(x)}</p>' if x.tag == 'p' else f'<ul class="dots">{inner(x)}</ul>' if x.tag == 'ul' else f'<aside class="nt">{inner(x)}</aside>'
        o += '</li>'
    secs.append(('dawabit', 'الضوابط المنهجيّة', o + '</ol>'))
    F = S['safety']; secs.append(('salama', 'السلامة والتنظيم', ph(H2(F)) + '<ul class="dots lrg">' + ''.join(f'<li>{inner(x)}</li>' for x in F.xpath('./ul/li')) + '</ul>' + ''.join(f'<aside class="nt">{inner(x)}</aside>' for x in F.xpath('./div'))))
    secs.append(('bitaqat', 'بطاقتان للطباعة', ph('بطاقتان للطباعة') + card(H2(S['inventory']), rows(S['inventory']), 0) + card(H2(S['activity']), rows(S['activity']), 1)))
    lead = txt(b.xpath('.//header//p')[0]); V1 = 'ad5'; f = f'adawat-{k}.html'
    css = ''.join(f'<link rel="stylesheet" href="assets/lesson-v2/{c}.css?v={V1}">' for c in ('subjects', 'unit', 'side-ln', 'index-pages', 'adawat'))
    nv = ''.join(f'<a href="#{i}">{n}</a>' for i, n, _ in secs); body = ''.join(f'<section class="sec" id="{i}">{x}</section>' for i, _, x in secs)
    s = f'''<!DOCTYPE html>
<html data-s="allamni" lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>مكتبة أدوات {name} · غرس القيم</title><link rel="icon" href="favicon.ico">{css}</head><body class="sp tabs ix ad">
<header class="ixh"><div class="top"><a class="logo" href="index.html"><img src="brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>العودة إلى الرئيسية</span></a><nav class="sib" aria-label="صفحات أخرى"><a href="intro-guide.html">الدليل التشغيليّ</a></nav></div>
<div class="ixc"><h1>أدوات {name}</h1><p>{lead}</p></div></header>
<nav class="mob" data-nav aria-label="أقسام الصفحة"><div>{nv}</div></nav><div class="shell"><aside class="side"><nav data-nav aria-label="أقسام الصفحة">{nv}</nav></aside><main id="main">{body}</main></div>
<dialog class="zm" aria-label="الصورة مكبّرة"><button type="button" aria-label="إغلاق"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button><img alt=""><p></p></dialog>
<footer><p>مكتبة أدوات {name} · نادي غرس القيم للطفولة</p>{CREDIT}</footer>
<script src="assets/lesson-v2/side-ln.js?v=ln4"></script><script src="assets/lesson-v2/adawat.js?v={V1}"></script></body></html>'''
    W = lambda e: set(re.findall(r'[ء-ٰٟ-ۓ٠-٩]+', ' '.join(e.itertext()))); miss = W(b) - W(L.fromstring(s).body)
    open(f, 'w', encoding='utf-8', newline='\n').write(s); print(f, len(s) // 1024, 'ك · صور', n, '· أدوات', n2, '· غاب:', sorted(miss))

# ── المكتبات الثماني الأخرى: محوّل عامّ يقرأ كلّ قسم ويحوّل عناصره إلى مكوّنات العيّنة المعتمدة ──
DROP = ('visual-intro', 'gallery-tools', 'no-photo-results', 'no-results', 'photo-total', 'toolbar', 'stats', 'search', 'toc', 'lightbox', 'back', 'photo-count', 'empty')
SHORT = [('تعريف', 'التعريف بالركن'), ('الوظائف', 'الوظائف التعليمية'), ('ما الذي يمكن', 'ما تبنيه الساحة'), ('الفئات', 'فئات الأدوات'), ('جرد', 'الركن بالصور'), ('المعرض', 'الركن بالصور'), ('مكتبة', 'الأدوات'),
         ('المهارات', 'المهارات والقيم'), ('التصنيف الوظيفي', 'التصنيف الوظيفي'), ('قوانين', 'قوانين الركن'), ('أفكار', 'أفكار توظيف'), ('ضوابط', 'الضوابط'), ('بطاق', 'بطاقتان للطباعة'), ('قالب', 'بطاقتان للطباعة')]
NUM = re.compile(r'^\s*([0-9٠-٩]+|[أ-ي])\s*[.)-]\s*')
cls = lambda e: e.get('class') or ''
def table(t, card=False):
    R = [[inner(c) for c in r.xpath('./td|./th')] for r in t.xpath('.//tr')]
    hd = [txt(c) for c in t.xpath('.//tr[1]/th')]
    if hd and (not card or len(hd) > 1 and hd[1] in ('ما يكتب فيه', 'البيانات', 'ما يُكتب فيه')): R = R[1:]
    else: hd = hd if not card else []
    return hd, [r for r in R if any(r)]
def tools(hd, R):
    ci = next((i for i, x in enumerate(hd) if 'الرمز' in x), 0); ni = next((i for i, x in enumerate(hd) if i != ci), 1)
    rest = [i for i in range(len(hd)) if i not in (ci, ni)]
    return '<ul class="adt">' + ''.join(f'<li class="it"><b>{r[ni]}</b>' + ''.join(f'<p>{r[i]}</p>' for i in rest if i < len(r) and r[i]) + f'<small>{num(txt(L.fragment_fromstring(r[ci], create_parent="x")))}</small></li>' for r in R) + '</ul>'
def grid(hd, R):
    return '<div class="us tri">' + ''.join('<div class="u it"><h4>' + r[0] + '</h4>' + ''.join(f'<p>{f"<b>{hd[i]}:</b> " if len(r) > 2 and i < len(hd) else ""}{r[i]}</p>' for i in range(1, len(r)) if r[i]) + '</div>' for r in R) + '</div>'
def photos(g, search):
    F = g.xpath('.//figure'); o = ''
    for f in F:
        im = f.xpath('.//img')[0]; w, hh = Image.open(im.get('src')).size; c = txt(f.xpath('./figcaption')[0])
        o += f'<figure class="it"><button type="button" data-zoom aria-label="تكبير الصورة"><img src="{im.get("src")}" width="{w}" height="{hh}" alt="{esc(c)}" loading="lazy"></button><figcaption>{c}</figcaption></figure>'
    return f'<div class="adp">{o}</div>', len(F)
def body(S, H2, cardsec):
    """عناصر قسم واحد بالترتيب؛ يُرجع (html, عدد الصور, هل فيه بحث)"""
    o = ''; n = 0; hs = [x for x in S if x.tag == 'h3']; numbered = len(hs) > 1 and all(NUM.match(txt(x)) for x in hs) and not S[0].getparent().xpath('.//table') and 'الوظيفي' not in H2
    gd = False
    for e in S:
        c = cls(e)
        if e.tag in ('h2', 'nav', 'input', 'select', 'button', 'label', 'footer', 'script') or e.tag == 'a' or any(d in c.split() or d == c for d in DROP): continue
        if e.tag == 'section' and 'photo-group' in c or c == 'gallery':
            if c == 'gallery':
                if not e.xpath('.//figure'): continue
                x, k = photos(e, 1); n += k; o += f'<div class="gr">{x}</div>'; continue
            hd = e.xpath('.//h3'); ps = e.xpath('.//div[contains(@class,"heading") or contains(@class,"head")]//p')
            x, k = photos(e, 1); n += k
            o += f'<div class="gr"><h3 class="h3">{txt(hd[0])}</h3>' + (f'<p class="tx">{txt(ps[0])}</p>' if ps else '') + x + '</div>'; continue
        if e.tag == 'h3':
            t = NUM.sub('', txt(e)) if numbered or 'ضوابط' in H2 or 'مكتبة' in H2 or 'الوظيفي' in H2 else txt(e)
            if numbered: o += ('</li>' if gd else '<ol class="gd">') + f'<li><h3>{t}</h3>'; gd = True
            else: o += f'<h3 class="h3">{t}</h3>'
            continue
        if e.tag == 'table':
            hd, R = table(e, cardsec)
            if cardsec: o += ('\0',)[0] + card(H2, [(a, b if len(b) > 0 else '') for a, b, *_ in R], sum(1 for r in R if not r[1]) > len(R) / 2); continue
            o += tools(hd, R) if any('الرمز' in x for x in hd) else grid(hd, R); continue
        if e.tag in ('ul', 'ol'): o += f'<ul class="dots{" two" if len(e) > 4 and len(txt(e)) / max(len(e), 1) < 90 else ""}">' + ''.join(f'<li>{inner(x)}</li>' for x in e.xpath('./li')) + '</ul>'; continue
        if 'tags' in c: o += '<ul class="dots two">' + ''.join(f'<li>{inner(x)}</li>' for x in e.xpath('./span')) + '</ul>'; continue
        if 'identity' in c: o += f'<figure class="idn"><blockquote>{inner(e)}</blockquote></figure>'; continue
        if e.tag == 'p': o += f'<p class="{"ld" if "lead" in c else "tx"}">{inner(e)}</p>'; continue
        if e.tag in ('div', 'section', 'article') and e.xpath('./p|./ul|./table|./h3|./div|./section|./figure|./ol') and not c.split()[:1] in (['method'], ['note']):
            x, k = body(list(e), H2, cardsec); o += x; n += k; continue
        if txt(e) and not txt(e).startswith('ملاحظة توثيقية'): o += f'<aside class="nt">{inner(e)}</aside>'  # ملاحظة توثيقيّة عن الصور داخليّة
    return o + ('</li></ol>' if gd else ''), n

def gbuild(k):
    key = LIB[k][0]; extract(k, key); src = open(f'tools/lesson-v2/src/adawat/{k}.html', encoding='utf-8').read()
    b = L.document_fromstring(src).body
    h1 = txt(b.xpath('.//h1')[0]); name = re.sub(r'مكتبة أدوات|المصوّرة|المصورة|[«»]', '', h1).strip(); name = re.sub(r'\s+', ' ', name)
    hero = b.xpath('.//h1')[0].getparent(); lead = txt(hero.xpath('./p')[0])
    secs = []
    for s in b.xpath('.//section[h2]'):
        H2 = re.sub(r'^[^:]{3,14}:\s*', '', txt(s.xpath('./h2')[0]))
        if H2 == 'فهرس المحتوى': continue
        cardsec = bool(re.search('قالب|بطاقة', H2))
        x, n = body(list(s), H2, cardsec)
        if not x.strip() and 'المعرض' not in H2: continue
        nm = next((v for a, v in SHORT if a in H2), H2)
        secs.append([nm, H2, x, n])
    # كتل «البناء»: بطاقات صور مصنّفة بلا figure
    for g in b.xpath('.//div[@id="gallery"]'):
        G = {}
        for c in g.xpath('./div[contains(@class,"card")]'):
            im = c.xpath('.//img')[0]; w, hh = Image.open(im.get('src')).size; t = txt(c.xpath('.//h3')[0]); d = txt(c.xpath('.//p')[0]); cd = txt(c.xpath('.//*[contains(@class,"code")]')[0])
            G.setdefault(c.get('data-cat'), []).append(f'<figure class="it"><button type="button" data-zoom aria-label="تكبير الصورة"><img src="{im.get("src")}" width="{w}" height="{hh}" alt="{esc(t)}" loading="lazy"></button><figcaption><b>{t}</b> {d} <small>{cd}</small></figcaption></figure>')
        x = ''.join(f'<div class="gr"><h3 class="h3">{c}</h3><div class="adp">{"".join(F)}</div></div>' for c, F in G.items())
        for s in secs:
            if s[0] == 'الركن بالصور': s[2] = x; s[3] = sum(map(len, G.values()))
    # الدمج: الترميز مع الأدوات، والهويّة مع التعريف، والبطاقتان معًا
    out = []; idn = ''; codes = []
    for nm, H2, x, n in secs:
        if 'الهوية' in H2: idn = x.replace('<figure class="idn">', f'<figure class="idn"><figcaption>{H2}</figcaption>', 1); continue
        if 'ترميز' in H2:
            code = f'<aside class="nt"><b>{H2}:</b> ' + re.sub(r'</?(aside|p)[^>]*>', ' ', x) + '</aside>'
            codes.append(code); continue
        prev = next((o for o in out if o[0] == nm), None)
        if prev: prev[2] += (f'<h3 class="h3">{H2}</h3>' if nm != 'بطاقتان للطباعة' else '') + x; prev[3] += n; continue
        out.append([nm, H2, x, n])
    if out and idn: out[0][2] += idn
    tgt = next((o for o in out if o[0] == 'الأدوات'), None)
    if tgt: tgt[2] += ''.join(codes)
    elif codes: out.append(['الأدوات', 'نظام ترميز الأدوات', ''.join(codes), 0])
    ex = hero.xpath('./p')[1:]
    if out and ex: out[0][2] = out[0][2].replace('</header>', '</header>' + ''.join(f'<p class="tx">{inner(p)}</p>' for p in ex), 1) if '</header>' in out[0][2] else ''.join(f'<p class="tx">{inner(p)}</p>' for p in ex) + out[0][2]
    ORD = ['التعريف بالركن', 'الوظائف التعليمية', 'الركن بالصور', 'الأدوات']; END = ['المهارات والقيم', 'التصنيف الوظيفي', 'الضوابط', 'بطاقتان للطباعة']
    out = [o for _, o in sorted(enumerate(out), key=lambda z: (ORD.index(z[1][0]) if z[1][0] in ORD else 10 + END.index(z[1][0]) if z[1][0] in END else 5, z[0]))]
    tabs = []
    for i, (nm, H2, x, n) in enumerate(out):
        sid = ['taarif', 'wazaif', 'suwar', 'adawat', 'maharat', 'dawabit', 'bitaqat'][[ 'التعريف بالركن', 'الوظائف التعليمية', 'الركن بالصور', 'الأدوات', 'المهارات والقيم', 'الضوابط', 'بطاقتان للطباعة'].index(nm)] if nm in ('التعريف بالركن', 'الوظائف التعليمية', 'الركن بالصور', 'الأدوات', 'المهارات والقيم', 'الضوابط', 'بطاقتان للطباعة') else f's{i+1}'
        if 'class="it"' in x and nm in ('الركن بالصور', 'الأدوات') and (n or x.count('class="it"') > 8):
            x = seek('اكتبي ما تبحثين عنه…') + (x if '<div class="gr">' in x or nm != 'الأدوات' else x)
        x = x.replace('\0', '')
        tabs.append((sid, nm, (ph(H2) if nm != 'بطاقتان للطباعة' else ph('بطاقتان للطباعة')) + x))
    V1 = 'ad5'; f = f'adawat-{k}.html'
    css = ''.join(f'<link rel="stylesheet" href="assets/lesson-v2/{c}.css?v={V1}">' for c in ('subjects', 'unit', 'side-ln', 'index-pages', 'adawat'))
    nv = ''.join(f'<a href="#{i}">{n}</a>' for i, n, _ in tabs); bd = ''.join(f'<section class="sec" id="{i}">{x}</section>' for i, _, x in tabs)
    s = f'''<!DOCTYPE html>
<html data-s="allamni" lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>مكتبة أدوات {name} · غرس القيم</title><link rel="icon" href="favicon.ico">{css}</head><body class="sp tabs ix ad">
<header class="ixh"><div class="top"><a class="logo" href="index.html"><img src="brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>العودة إلى الرئيسية</span></a><nav class="sib" aria-label="صفحات أخرى"><a href="intro-guide.html">الدليل التشغيليّ</a></nav></div>
<div class="ixc"><h1>أدوات {name}</h1><p>{lead}</p></div></header>
<nav class="mob" data-nav aria-label="أقسام الصفحة"><div>{nv}</div></nav><div class="shell"><aside class="side"><nav data-nav aria-label="أقسام الصفحة">{nv}</nav></aside><main id="main">{bd}</main></div>
<dialog class="zm" aria-label="الصورة مكبّرة"><button type="button" aria-label="إغلاق"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button><img alt=""><p></p></dialog>
<footer><p>مكتبة أدوات {name} · نادي غرس القيم للطفولة</p>{CREDIT}</footer>
<script src="assets/lesson-v2/side-ln.js?v=ln4"></script><script src="assets/lesson-v2/adawat.js?v={V1}"></script></body></html>'''
    W = lambda e: set(re.findall(r'[ء-ٰٟ-ۓ٠-٩]+', ' '.join(e.itertext()))); miss = W(b) - W(L.fromstring(s).body)
    open(f, 'w', encoding='utf-8', newline='\n').write(s); print(f, len(s) // 1024, 'ك · تبويبات', [n for _, n, _ in tabs], '· غاب:', sorted(miss))

for k in sys.argv[1:] or LIB: (build if k == 'funun' else gbuild)(k)
