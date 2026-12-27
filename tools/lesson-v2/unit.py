"""صفحة الوحدة «أنا مؤمن» بتصميم الدروس الجديد.
يقرأ المحتوى من src/unit-mumin.html كما هو (النصّ يُعدَّل هناك لا هنا ولا في الناتج) ويكتب unit-mumin.html.
التشغيل من جذر الموقع: python -X utf8 tools/lesson-v2/unit.py"""
import re, html, json, os, collections, sys
import lxml.html as L
V = 'u9'  # بادئة خاصّة: sw.js يحفظ الأصول برقمها، وأرقام الدروس (1–45) محفوظة بمحتوى أقدم
# وحدة أخرى: python -X utf8 tools/lesson-v2/unit.py ln (أو fam) — ما تختلف به في ln/unitpage.py
UNITS = {'ln': dict(name='الليل والنهار', html='unit-layl-nahar.html', unit='layl-nahar', day='gq-layl-nahar-day', photo='layl', v='ln2'),
         'fam': dict(name='نعمة العائلة', html='unit-family.html', unit='family', day='gq-family-day', photo='family', v='fam2'),
         'am': dict(name='أنا مخلوق', html='unit-makhluq.html', unit='makhluq', day='gq-makhluq-day', photo='makhlouq', v='am1'),
         'mk': dict(name='نعمة المسكن', html='unit-maskan.html', unit='maskan', day='gq-maskan-day', photo='maskan', v='mk2')}
PX = next((a for a in sys.argv[1:] if a in UNITS), 'amn'); CF = UNITS.get(PX); LN = CF is not None
UNIT, HTML = (CF['name'], CF['html']) if LN else ('أنا مؤمن', 'unit-mumin.html')
SRC, OUT = 'tools/lesson-v2/src/' + HTML, HTML
if LN: V = CF['v']
EMO = re.compile('[\U0001F000-\U0001FAFF\u25B6\u2197\u2600-\u2712\u2716-\u27BF\uFE0F]\\s*')
def read():
    s = re.sub(r'\\x\{[0-9A-F]+\}', '', open(SRC, encoding='utf-8').read())
    return EMO.sub('', re.sub(r'&#(x?)([0-9A-Fa-f]+);', lambda m: chr(int(m[2], 16 if m[1] else 10)) if int(m[2], 16 if m[1] else 10) > 0x2000 else m[0], s)) if LN else s
doc = L.fromstring(read())
for x in doc.xpath('//body//style|//body//script|//comment()'): x.drop_tree()
for x in doc.xpath('//span[normalize-space(.)="←" and not(contains(@class,"mn"))]'): x.drop_tree()  # سهم زخرفيّ قبل الجملة
cls = lambda e: (e.get('class') or '').split()
def q(e, c, tag='*'): return e.xpath(f'.//{tag}[contains(concat(" ",normalize-space(@class)," ")," {c} ")]')
def q1(e, c): r = q(e, c); return r[0] if r else None
txt = lambda e: re.sub(r'\s+', ' ', e.text_content()).strip() if e is not None else ''
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
ar = lambda n: str(n).translate(AR)

def clean(e):
    """يحذف الأنماط المضمَّنة والأيقونات القديمة ويُبقي النصّ والروابط والأصناف"""
    for x in e.xpath('.//i[contains(@class,"gi")]'): x.drop_tree()
    for x in [e] + list(e.iter()):
        if isinstance(x.tag, str):
            for a in ('style', 'onerror', 'data-i'): x.attrib.pop(a, None)
    for x in e.xpath('.//span[not(node())]|.//div[not(node())]'): x.drop_tree()
    return e
def inner(e):
    s = html.escape(e.text or '', quote=False) + ''.join(L.tostring(c, encoding='unicode') for c in e)
    s = re.sub(r'<(span|b)>\s*</\1>', '', s)
    return re.sub(r'^\s*←\s*', '', re.sub(r'[▶↗]', '', s)).strip()

PAL = {m[0]: (m[1], m[2], m[3]) for m in re.findall(r':root\[data-s="([\w-]+)"\]\{--gi-ln:(#\w+);.*?--leaf:(#\w+);.*?--on:(#\w+)', open('assets/lesson-v2/subjects.css', encoding='utf-8').read())}
SUBJ = {}  # وحدة لا تبدأ أسماء صفحاتها ببادئة: الملفّ ← المادّة
if PX == 'fam': SUBJ = {x['file']: x['subj'] for x in json.load(open('tools/lesson-v2/fam/lessons.json', encoding='utf-8'))}
subj = lambda href: SUBJ.get(href.split('#')[0]) if SUBJ else (re.match(PX + r'-(markaz-\w+|\w+)-', href) or [0, None])[1]
NAMES = {'علّمني': 'allamni', 'كتابي': 'kitabi', 'أحبّك': 'ohb', 'أحبك': 'ohb', 'قال رسولي': 'rasuli', 'رسولي': 'rasuli', 'أدب': 'adab', 'لساني': 'lisani', 'مهاراتي': 'maharati', 'مركز اللغة': 'markaz-lugha', 'مركز الرياضيات': 'markaz-math'}
def by_name(t):
    for k in sorted(NAMES, key=len, reverse=True):
        if t.strip().startswith(k): return NAMES[k]
def col(s):
    ln, lf, on = PAL[s]; return f'--c:{ln};--l:{lf};--o:{on}'
ARR = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5m6-6-6 6 6 6"/></svg>'
CHK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'

# ── الفترات الثابتة والأركان: نافذة واحدة لكلّ محتوى، تُفتح من أيّ يوم ──
sheets, seen = [], {}
def blocks(box):
    """شبكة الفقرات القديمة ← قائمة: عنوان ونصّ، أو دعاء"""
    o = ''
    for b in box:
        k = [c for c in b if isinstance(c.tag, str)]
        if b.tag == 'img': o += f'<img src="{b.get("src")}" alt="{b.get("alt")}" loading="lazy">'; continue
        if b.tag == 'a': o += f'<a class="go" href="{b.get("href")}" target="_blank" rel="noopener">{inner(b)}{ARR}</a>'; continue
        if len(k) >= 2 and k[0].tag == 'div' and k[1].tag in ('div', 'ul'):
            dua = not k[0].xpath('./span') and k[1].tag == 'div' and len(k) == 2 and bool(re.search('ذ[كِ]|دعا|دُعا|شُكر|شكر|حمد', txt(k[0])))
            for s in k[0].xpath('./span'): s.drop_tree()
            rest = ''.join(L.tostring(c, encoding='unicode') for c in k[2:])
            body = inner(k[1]) if k[1].tag == 'div' else L.tostring(k[1], encoding='unicode')
            o += f'<div class="{"dua" if dua else "it"}"><h4>{inner(k[0])}</h4><div>{body}</div>{rest}</div>'
        else: o += f'<div class="say">{inner(b)}</div>'
    return o
def corner(c):
    g = lambda n: inner(clean(q1(c, n)))
    rules = q1(c, 'rules'); im = q1(c, 'hero'); pr = q1(c, 'print')
    lst = lambda n: ''.join(f'<div class="it">{inner(x)}</div>' for x in q1(c, n))
    al, ay = q1(c, 'al'), q1(c, 'q'); sy = q1(c, 'sayr')
    rl = txt(q1(c, 'rlabel')).strip()
    return f'''<article class="cor"><img src="{im.get('src')}" alt="{im.get('alt')}" loading="lazy">
<small>{g('corner')}</small><h3>{g('ttl')}</h3><p class="ld">{g('desc')}</p>
<a class="go" href="{rules.get('href')}" target="_blank" rel="noopener">{rl}{ARR}</a>
<div class="its">{lst('meta')}<div class="it">{inner(clean(sy))}</div></div>
<div class="ay"><small>{txt(al)}</small><p>{inner(ay)}</p></div><div class="its">{lst('eval')}</div>
<a class="btn" href="{pr.get('href')}" target="_blank" rel="noopener">{txt(pr)}</a></article>'''
def sheet(p):
    key = re.sub(r'\s+', '', txt(p))
    if key in seen: return seen[key]
    r = q1(p, 'rc-b'); name, time = txt(q1(r, 'rc-name')), txt(q1(r, 'rc-time'))
    cs = q(p, 'amc2'); arts = ''.join(corner(c) for c in cs); pics = [(q1(c, 'hero').get('src'), txt(q1(c, 'corner')), txt(q1(c, 'ttl'))) for c in cs]
    for c in cs: c.drop_tree()
    clean(r); o = ''
    for e in list(r):
        if 'rc-top' in cls(e): continue
        if e.tag == 'p': o += f'<p class="{"aim" if "rc-aim" in cls(e) else "ld"}">{inner(e)}</p>'
        elif e.tag == 'a': o += f'<a class="go" href="{e.get("href")}" target="_blank" rel="noopener">{inner(e)}{ARR}</a>'
        elif e.tag == 'div' and not txt(e) and not e.xpath('.//img'): continue
        elif e.tag == 'div' and e.xpath('./img'): o += '<div class="pics">' + blocks(e) + '</div>'
        elif e.tag == 'div' and not (e.text or '').strip() and e.xpath('./div') and not e.xpath('./b|./span') and not txt(e).startswith('الطبق'): o += f'<div class="its">{blocks(e)}</div>'
        elif txt(e).startswith('الطبق'):
            t, *rest = [c for c in e]
            o += f'<div class="say"><h4>{txt(t)}</h4>' + ''.join(L.tostring(c, encoding='unicode') for c in rest) + '</div>'
        else: o += f'<div class="say">{inner(e)}</div>'
    if arts:  # البطاقتان بعد المقدّمة وقبل المعنى المركزيّ
        i = o.rindex('<div class="say"><b>المعنى المركزي'); o = o[:i] + f'<div class="cors">{arts}</div>' + o[i:]
    i = len(sheets); sheets.append(f'<dialog class="sheet" id="s{i}" aria-label="{name}"><div class="sh-top"><div><h2>{name}</h2><small>{time}</small></div><button type="button" class="x" aria-label="إغلاق"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div><div class="sh-b">{o}</div></dialog>')
    first = txt(r.xpath('./p')[0]) if r.xpath('./p') else ''
    seen[key] = (i, name, time, pics, first); return seen[key]

is_lesson = lambda p: bool(q(p, 'subj'))
VAR_ = json.load(open('tools/lesson-v2/amn/acts-varied.json', encoding='utf-8'))   # صور تغيّرت بعد النشر: رقمٌ يجدّدها
pic_of = lambda k: f'assets/lesson-v2/act/{k}.webp' + ('?v=47' if k in VAR_ else '')
PANX = {}
if LN: exec(open('tools/lesson-v2/ln/unitpage.py', encoding='utf-8').read())
# ── الأيام ──
ND = len(doc.xpath('//button[@data-d]'))
themes = [(txt(q1(a, 'mpv-medday')), txt(q1(a, 'mpv-theme')), inner(clean(q1(a, 'mpv-aim')))) for a in q(doc.get_element_by_id('u-theme'), 'mpv-day')]
themes += [('', txt(b), '') for b in doc.xpath('//button[@data-d]')[len(themes):]]  # يوم بلا فكرة في «الفكرة الناظمة» (أنا مخلوق: برنامج الوحدة)
rail, days, total = '', '', 0
split = lambda t: (re.sub(r'\s*\((الركن [^)]*)\)\s*$', '', t), (re.search(r'\((الركن [^)]*)\)\s*$', t) or ['', ''])[1])
for d in range(1, ND + 1):
    tab = doc.xpath(f'//button[@data-d="{d}"]')[0]; t, rk = split(txt(q1(tab, 'd-t')) if q1(tab, 'd-t') is not None else txt(tab)); nm, _, aim = themes[d-1]
    rail += f'<button type="button" class="dy" data-d="{d}"><i>{ar(d)}</i>{f"<small>{nm}</small>" if nm or not LN else ""}<b>{t}</b></button>'
    P = doc.get_element_by_id(f'd{d}'); li = ''; n = 0
    for b in P.xpath('.//button[@data-s]'):
        p = P.xpath(f'.//div[@data-s="{b.get("data-s")}"]')[0]
        if is_lesson(p):
          for dh in q(p, 'day-head'):
            total += bool(subj(q1(dh, 'open').get('href'))); n += 1; a = q1(dh, 'open'); h = a.get('href'); k = h[:-5]; s = subj(h); act = pic_of(k)
            pic = f'<img src="{act}" alt="" loading="lazy">' if os.path.exists(act) else '<b class="glyph" aria-hidden="true">ن ر ف</b>'
            li += f'''<li class="les" style="{col(s or 'maharati')}"{f' data-k="{h}"' if s else ''}><i class="no">{ar(n)}</i><a href="{h}" target="_blank" rel="noopener"><span class="pic">{pic}</span><span class="tx"><small>{txt(q1(dh,'subj'))}</small><b>{txt(dh.xpath('.//h2')[0])}</b></span>{ARR}</a>{f'<button type="button" class="dn" aria-pressed="false" aria-label="وسم اللقاء كمُنجَز">{CHK}</button>' if s else ''}</li>'''
        else:
            i, name, time, pics, first = sheet(p)
            ph = ''.join(f'<span class="cp"><img src="{a}" alt="" loading="lazy"><small>{b2}</small><b>{c2}</b></span>' for a, b2, c2 in pics)
            li += f'<li class="rt{" has" if pics else ""}"><i class="no"></i><button type="button" data-sheet="s{i}"><b>{txt(b)}</b><small>{time}</small><svg class="pl" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>{f"<span class=cps>{ph}</span>" if ph else ""}</button></li>'
        c = b.getnext()
        if c is not None and 'mnz' in cls(c) and True: li += f'<li class="mz"><em>المنظومة عند الانتقال إلى الأركان والعودة</em></li>'
    pv = f'<button type="button" class="dgo" data-d="{d-1}">{ARR}<span><small>{themes[d-2][0]}</small><b>{split(themes[d-2][1])[0]}</b></span></button>' if d > 1 else '<span></span>'
    nx = f'<button type="button" class="dgo nx" data-d="{d+1}"><span><small>{themes[d][0]}</small><b>{split(themes[d][1])[0]}</b></span>{ARR}</button>' if d < ND else ''
    days += f'<section class="day" id="d{d}" hidden><header><p class="ey">{nm}{" · "+rk if rk else ""}</p><h2>{t}</h2>{f'<p class="aim">{aim}</p>' if aim or not LN else ''}</header>{f'<ol class="seq">{li}</ol>' if li else ''.join(f'<aside class="nt">{inner(clean(x))}</aside>' for x in q(P, 'u-note'))}<nav class="dnav">{pv}{nx}</nav></section>'

# ── بقيّة التبويبات ──
def panel(i): return clean(doc.get_element_by_id('u-' + i))
def cards(g, c='u-card'): return q(g, c) if c not in cls(g) else [g]
def note(e): return f'<aside class="nt">{inner(e)}</aside>'
def head(p):
    h = p.xpath('.//h2')[0]; k = q1(p, 'mpv-kicker'); lead = h.getnext()
    return f'<header class="ph">{f"<p class=ey>{txt(k)}</p>" if k is not None else ""}<h2>{txt(h)}</h2>' + (f'<p class="ld">{inner(lead)}</p>' if lead is not None and lead.tag == 'p' else '') + '</header>'
def h3(t): return f'<h3 class="h3">{t}</h3>'
def grid(g, c='two'):
    o = ''
    for x in cards(g):
        h = x.xpath('./h4'); tag = x.xpath('./span[contains(@class,"u-subj")]')
        if h: o += f'<div class="u">{f"<small>{txt(tag[0])}</small>" if tag else ""}<h4>{txt(h[0])}</h4>' + ''.join(L.tostring(e, encoding='unicode', with_tail=False) for e in x if e is not h[0] and e not in tag) + '</div>'
        else: o += f'<div class="u">{inner(x)}</div>'
    return f'<div class="us {c}">{o}</div>'
def table(t, c=''):
    r = t.xpath('.//tr'); hd = [inner(x) for x in r[0]]
    return f'<table class="tb {c}"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in hd) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td data-l="{html.escape(re.sub("<[^>]+>","",hd[i]))}">{inner(x)}</td>' for i, x in enumerate(y)) + '</tr>' for y in r[1:]) + '</tbody></table>'
def links(p): return '<div class="lks">' + ''.join(f'<a href="{a.get("href")}" target="_blank" rel="noopener"><span>{L.tostring(a[0], encoding="unicode", with_tail=False)}<small>{txt(a[1])}</small></span>{ARR}</a>' for a in q(p, 'u-card-link')) + '</div>'
def flow(p, skip=()):
    """يحوّل أبناء اللوح بالترتيب؛ ما لا يعرفه يوقف البناء حتى لا يسقط نصّ بصمت"""
    o = ''
    for e in p:
        c = cls(e)
        if e.tag == 'h3': o += h3(txt(e))
        elif 'u-hero' in c: o += head(e)
        elif 'u-grid' in c: o += grid(e)
        elif 'u-note' in c or 'u-p' in c: o += note(e)
        elif e.tag == 'table' or (e.tag == 'div' and e.xpath('./table')): o += table(e if e.tag == 'table' else e.xpath('./table')[0])
        elif 'u-chips' in c: o += '<ul class="chips">' + ''.join(f'<li>{inner(x)}</li>' for x in e) + '</ul>'
        elif 'motion-grid' in c: o += '<div class="vids">' + ''.join(f'<figure>{L.tostring(x.xpath("./video")[0], encoding="unicode", with_tail=False)}<figcaption><small>{txt(q1(x,"motion-sub"))}</small><b>{txt(q1(x,"motion-title"))}</b><p>{inner(q1(x,"motion-card-body"))}</p></figcaption></figure>' for x in e) + '</div>'
        elif e.tag in ('p',): o += f'<p class="ld">{inner(e)}</p>'
        else: raise SystemExit(f'عنصر غير معروف: {e.tag} {c} {txt(e)[:60]}')
    return o

def p_usage():
    p = panel('usage'); o = head(p) + '<ol class="steps">'
    for x in q(p, 'u-card'):
        n, t = txt(x[0]).split('·', 1); o += f'<li><i>{n.strip()}</i><div><h4>{t.strip()}</h4><p>{inner(x[1])}</p></div></li>'
    return o + '</ol>' + note(q1(p, 'u-note'))
def p_before():
    p = panel('before'); o = head(p) + links(p) + h3(txt(p.xpath('.//h3')[0])) + f'<p class="ld">{inner(q1(p,"u-note"))}</p><div class="prep">'
    g = collections.OrderedDict()
    for a in q(p, 'prep-link'): g.setdefault(subj(a.get('href')), []).append(a)
    for s, A in g.items():
        o += f'<details style="{col(s)}"><summary><b>{TITLES[s]}</b><small>{ar(len(A))}</small></summary>' + ''.join(f'<a href="{a.get("href")}" target="_blank" rel="noopener">{txt(a)}</a>' for a in A) + '</details>'
    return o + '</div>'
def p_forms(): p = panel('forms'); return head(p) + links(p)
def p_theme():
    p = panel('theme'); L2 = [txt(x) for x in q(p, 'mpv-leslbl')]
    o = head(p) + h3(L2[0]) + '<ol class="tl">'
    for i, a in enumerate(q(p, 'mpv-day')): 
        t, r = split(txt(q1(a, 'mpv-theme'))); ey = txt(q1(a, 'mpv-eyebrow'))
        o += f'<li><i>{ar(i+1)}</i><div><small>{txt(q1(a,"mpv-medday"))} · {ey}{" · "+r if r else ""}</small><h4>{t}</h4><p>{inner(q1(a,"mpv-aim"))}</p></div></li>'
    o += '</ol>' + h3(L2[1]) + '<div class="sbs">'
    for x in q(p, 'mpv-gcard'):
        t = txt(q1(x, 'mpv-gh')); s = by_name(t) or 'allamni'
        o += f'<div style="{col(s)}"><h4>{t}</h4><p>{inner(x.xpath(".//p")[0])}</p></div>'
    return o + f'</div><blockquote class="big">{inner(q1(p,"mpv-foot").xpath("./div")[0])}</blockquote>'
def p_unit():
    p = panel('unit'); w = q1(p, 'wtable'); o = head(p); K = list(p)
    if LN: K.remove(q1(p, 'u-hero')); K.insert(0, None)  # العنوان أوّلًا، ثمّ الأساس الفلسفيّ
    def wt():
        a, b = q1(w, 'wsys-ours'), q1(w, 'wsys-other'); two = lambda x: f'<small>{txt(x[0])}</small><b>{txt(x[1])}</b>'
        m = q(w, 'wm')
        return f'<table class="wt"><thead><tr><th scope="col">{two(a)}</th><td></td><th scope="col">{two(b)}</th></tr></thead><tbody>' + ''.join(f'<tr><td>{txt(r[0])}</td><th scope="row">{txt(r[1])}</th><td>{txt(r[2])}</td></tr>' for r in q(w, 'wrow')) + f'</tbody><tfoot><tr><td>{two(m[0])}</td><td></td><td>{two(m[1])}</td></tr></tfoot></table>'
    def tree(e):
        im = e.xpath('.//img')[0]; nm = q1(e, 'wt-name'); o = f'<div class="tree"><figure><img src="{im.get("src")}" alt="{im.get("alt")}" loading="lazy"><figcaption><b>{txt(nm[0])}</b> {(nm[0].tail or "").strip()}</figcaption></figure><div class="tiers">'
        for t in q(e, 'wt-tier'):
            body = q1(t, 'wt-body'); bl = q1(t, 'wt-blight'); rr = q1(t, 'wt-rootrow')
            o += f'<div><h4>{txt(q1(t,"wt-cap"))}</h4>' + (f'<p>{inner(body)}</p>' if body is not None else '') + (f'<p class="foe">{inner(bl)}</p>' if bl is not None else '') + ('<ul>' + ''.join(f'<li><b>{(x.text or "").strip()}</b><small>{txt(x[0])}</small></li>' for x in rr) + '</ul>' if rr is not None else '') + '</div>'
        return o + '</div></div>'
    gi = 0
    for e in K[1:]:
        c = cls(e)
        if 'wtable' in c: o += wt()
        elif 'wsys-tree' in c: o += tree(e)
        elif 'u-grid' in c:
            gi += 1
            if gi == 1: o += '<div class="acc">' + ''.join(f'<details><summary><h4>{txt(x[0])}</h4></summary><p>{inner(x[1])}</p></details>' for x in e) + '</div>'
            elif gi == 2 or not all(by_name(txt(x[0]).partition('·')[0]) for x in e): o += grid(e)
            else:
                o += '<div class="sbs mat">'
                for x in e: t, _, n = txt(x[0]).partition('·'); o += f'<div style="{col(by_name(t))}">{f"<i>{n.strip()}</i>" if n else ""}<h4>{t.strip()}</h4><p>{inner(x[1])}</p></div>'
                o += '</div>'
        elif 'u-note' in c and txt(e).startswith('كلمةٌ إلى'): b = e.xpath('./b')[0]; o += f'<blockquote class="big wd"><small>{txt(b)}</small>{(b.tail or "").strip()}</blockquote>'
        else: o += flow([e])
    return o
def p_manzooma():
    p = panel('manzooma'); C = q1(p, 'mpv-call'); a = p.xpath('.//a[contains(@href,"youtu")]')[0]; m = a.getprevious()
    o = head(p) + f'<div class="hymn"><small>{txt(m[0])}</small><p>{txt(m[1])}</p><a class="btn" href="{a.get("href")}" target="_blank" rel="noopener">{inner(a)}</a></div>' + note(C.xpath('.//div')[0])
    o += h3(txt(q1(p, 'mpv-leslbl'))) + '<div class="us two">' + ''.join(f'<div class="u"><h4>{txt(q1(x,"mpv-gh"))}</h4><p>{inner(x.xpath(".//p")[0])}</p></div>' for x in q(p, 'mpv-gcard'))
    return o + f'</div><blockquote class="big">{inner(q1(p,"mpv-foot").xpath("./div")[0])}</blockquote>'
def p_week():
    p = panel('week'); o = head(p); d = 0
    for e in list(p)[1:]:
        if e.tag == 'h3': o += h3(txt(e))
        elif e.xpath('.//table'):
            T = e.xpath('.//tr'); o += f'<div class="wk" role="list" aria-label="{txt(T[0])}">'
            for r in T[1:]:
                d += 1; t, rk = split(txt(r[1])); it = ''
                for x in txt(r[2]).split(' · '): it += f'<li style="{col(by_name(x))}">{x}</li>'
                o += f'<button type="button" role="listitem" data-d="{d}"><i>{ar(d)}</i><span class="wt2"><small>{txt(r[0])}{" · "+rk if rk else ""}</small><b>{t}</b></span><ul>{it}</ul>{ARR}</button>'
            o += '</div>'
        else: o += note(e)
    return o
def p_lang():
    p = panel('lang'); o = head(p); K = list(p)[1:]
    for e in K:
        if 'u-grid' in cls(e):
            o += f'<div class="let" style="{col("lisani")}">'
            for x in e:
                s = txt(x[0]); g = (re.search(r'\((.)\)', s) or re.search(r'\((..?)\)', txt(x[1]))); o += f'<div{"" if g else " class=nog"}>' + (f'<i lang="ar" aria-hidden="true">{g[1]}</i>' if g else '') + f'<small>{s}</small><h4>{txt(x[1])}</h4><p>{inner(x[2])}</p>' + ''.join(L.tostring(y, encoding='unicode', with_tail=False) for y in x[3:]) + '</div>'
            o += '</div>'
        else: o += flow([e])
    return o
def p_fitness():
    p = panel('fitness'); o = head(p); g = 0
    for e in list(p)[1:]:
        if 'u-grid' in cls(e):
            g += 1
            if g == 1:
                o += '<div class="us two">' + ''.join(f'<div class="u"><h4>{txt(x[0]).rstrip(":")}</h4><p>{(x[0].tail or "").strip()}</p></div>' for x in e) + '</div>'
            else:
                o += '<div class="acc">'
                for x in e: t, m = (txt(x[0]).split('↩') + [''])[:2]; o += f'<details><summary><h4>{t.strip()}</h4><small>{m.strip()}</small></summary><p>{inner(x[1])}</p>{L.tostring(x[2], encoding="unicode", with_tail=False).replace("<ul","<ol").replace("/ul>","/ol>")}</details>'
                o += '</div>'
        else: o += flow([e])
    return o
def p_corners():
    p = panel('corners'); o = head(p); L2 = [txt(x) for x in q(p, 'mpv-leslbl')]
    o += ''.join(note(x.xpath('./div')[0]) for x in q(p, 'mpv-call')) + h3(L2[0]) + '<div class="crn">'
    for x in q(p, 'mpv-gcard'):
        P = x.xpath('.//p'); o += f'<div><h4>{txt(q1(x,"mpv-gh"))}</h4><p>{inner(P[0])}</p><p class="tch">{inner(P[1])}</p></div>'
    o += '</div>' + h3(L2[1]) + '<ol class="steps">'
    T = q(p, 'mpv-tbl')[0].xpath('.//tr')
    for r in T[1:]: n, t = txt(r[0]).split('·', 1); o += f'<li><i>{n.strip()}</i><div><h4>{t.strip()}</h4><p>{inner(r[1])}</p></div></li>'
    return o + '</ol>' + note(q1(p, 'u-note'))
def p_report():
    p = panel('report'); s = q1(p, 'u-sec'); T = q(s, 'u-rep'); k = q1(s, 'u-lvkey')
    a, b, c = T; cell = lambda r: ''.join(f'<label><span>{txt(x)}</span><input type="text" aria-label="{txt(x)}"></label>' for x in r if 'rk' in cls(x))
    rows = b.xpath('.//tbody/tr'); hd = [txt(x) for x in b.xpath('.//th')]
    o = head(s) + f'<form class="rep" onsubmit="return false"><div class="rf">{cell(a.xpath(".//tr")[0])}</div><table><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in hd) + '</tr></thead><tbody>'
    for i, r in enumerate(rows): o += f'<tr><th scope="row">{txt(r[0])}</th>' + ''.join(f'<td><input type="radio" name="r{i}" aria-label="{txt(r[0])}: {h}"></td>' for h in hd[1:]) + '</tr>'
    return o + f'</tbody></table><p class="lv">{inner(k)}</p><label class="fam"><span>{txt(c.xpath(".//td")[0])}</span><textarea rows="4"></textarea></label></form><button type="button" class="btn" data-print>طباعة التقرير</button>' + note(s.xpath('./p[contains(@class,"u-note")]')[0])
TITLES = {subj(a.get('href')): txt(q1(a.getparent().getparent(), 'subj')) for a in q(doc, 'open') if subj(a.get('href'))}
PAN = {'usage': p_usage, 'before': p_before, 'forms': p_forms, 'unit': p_unit, 'theme': p_theme, 'manzooma': p_manzooma, 'week': p_week, 'values': lambda: flow(panel('values')), 'report': p_report, 'corners': p_corners, 'lang': p_lang, 'songs': lambda: flow(panel('songs')), 'fitness': p_fitness, **PANX}

TOOLS = '''<div class="tools"><div class="sb"><input type="search" id="q" placeholder="ابحثي عن درس أو موضوع…" aria-label="بحث" autocomplete="off"><div id="sr" hidden></div></div><span class="pt"></span><button type="button" data-reset>تصفير</button><button type="button" class="btn" data-teach>وضع التدريس</button></div>'''
TEACH = '''<dialog class="sheet teach" aria-label="وضع التدريس"><div class="sh-top"><h2>وضع التدريس</h2><button type="button" class="x" aria-label="إغلاق"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div><div class="sh-b"><ol class="phs"><li data-m="9"><b>تهيئة وبداية اللقاء</b><time></time></li><li data-m="13"><b>بناء وسير اللقاء</b><time></time></li><li data-m="8"><b>إغلاق وتقويم</b><time></time></li></ol><p class="sr-only" aria-live="polite"></p><div class="tc"><button type="button" class="btn" data-t="go">ابدئي المؤقّت</button><button type="button" data-t="next">المرحلة التالية</button></div></div></dialog>'''
side = mob = body = ''
for r in q(doc, 'unitnav-row'):
    g = txt(q1(r, 'unitnav-label')); side += f'<p>{g}</p>'
    for b in r.xpath('./button'):
        u = b.get('data-u'); t = txt(b); bt = f'<button type="button" data-u="{u}">{t}</button>'; side += bt; mob += bt
        body += f'<section class="pan" id="u-{u}" hidden>{TOOLS+days if u=="days" else PAN[u]()}</section>'
hs = q1(doc, 'hero-sub'); clean(hs); S = inner(hs); i = S.index('. ' if LN else ' (الإيمانُ بالله'); j = S.index('اختاري اليوم')
lead, more, act = S[:i], S[i:j].strip(), S[j:]
chips = [txt(x) for x in q1(doc, 'hero-chips')]
CREDIT = re.search(r'<div class="gq-dev-credit">.*?</div>', open('amn-allamni-lesson1.html', encoding='utf-8').read(), re.S)[0]
ATTR = f' data-unit="{CF["unit"]}" data-day="{CF["day"]}"' if LN else ''
COVER = f'<div class="hv mm" data-k="{CF["photo"]}-lake" aria-hidden="true"><img src="assets/unit-photo/{CF["photo"]}-lake.webp" alt="" fetchpriority="high"></div>' if LN else '<div class="hv" data-motion="2.4" data-scale=".84" data-tone="warm" aria-hidden="true"><img src="assets/lesson-v2/hero/boat.webp" alt="" fetchpriority="high"></div>'
CSS = f'<link rel="stylesheet" href="assets/lesson-v2/unit.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/hero/lake.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/hero/photo-unit.css?v={V}">' if LN else f'<link rel="stylesheet" href="assets/lesson-v2/hero/hero.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/unit.css?v={V}">'
MOTION = f'<script src="assets/unit-photo/unit-photo.js?v={3 if PX == "am" else 2}" defer></script>' if LN else f'<script src="assets/lesson-v2/hero/hero.js?v={V}" defer></script>'
page = f'''<!DOCTYPE html>
<html data-s="allamni"{ATTR} lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>وحدة {UNIT} · دليل المعلمة · غرس القيم</title><link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="assets/lesson-v2/subjects.css?v={V}">{CSS}</head><body>
<header class="hero">{COVER}
<div class="top"><a class="logo" href="index.html"><img src="brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>{txt(q1(doc,'hero-kicker')) or 'نادي غرس القيم للطفولة'}</span></a></div>
<div class="hc"><h1>{txt(q1(doc,'hero-title'))}</h1><p>{lead}.</p><ul>{''.join(f'<li>{c}</li>' for c in chips)}</ul></div></header>
<nav class="rail" aria-label="أيّام الوحدة"><div class="ri">{rail}</div></nav>
<nav class="mob" aria-label="تبويبات الوحدة"><div>{mob}</div></nav>
<div class="shell"><aside class="side"><nav aria-label="تبويبات الوحدة">{side}</nav><div class="pg"><span></span><small></small></div></aside><main id="main">{body}</main></div>
<section class="about"><p><b>{lead}</b>{'' if more.startswith('.') else ' '}{more}</p><small>{act}</small></section>
<footer><p>وحدة {UNIT} · نادي غرس القيم للطفولة</p>{CREDIT}</footer>
{''.join(sheets)}{TEACH}
<button class="up" type="button" aria-label="العودة للأعلى"><svg viewBox="0 0 24 24"><path d="M12 19V5m-6 6 6-6 6 6"/></svg></button>
<script src="assets/lesson-v2/unit.js?v={V}"></script>{MOTION}</body></html>'''
# صورة أولى لكلّ مقطع من المقطع نفسه (assets/lesson-v2/unit/*.webp) بدل الشاشة السوداء
def poster(m):
    s = re.search(r'src="([^"]+)"', m[0])[1]; f = 'assets/lesson-v2/unit/' + re.sub(r'\W+', '-', s.rsplit('/', 1)[1].split('.')[0]) + '.webp'
    if not os.path.exists(f): os.system(f'ffmpeg -v error -y -ss 4 -i "{s.split("?")[0]}" -frames:v 1 "{f}"')
    return re.sub(r' poster="[^"]*"', '', m[0]).replace('<video', f'<video poster="{f}"', 1)
page = re.sub(r'<video.*?</video>', poster, page, flags=re.S)
open(OUT, 'w', encoding='utf-8', newline='\n').write(page)

# ── لا تسقط كلمة من الأصل ──
W = lambda e: set(re.findall(r'[\u0621-\u065F\u0670-\u06D3٠-٩]+', ' '.join(e.itertext())))
o = L.fromstring(read())
for x in o.xpath('//body//style|//body//script'): x.drop_tree()
n = L.fromstring(page)
print('لقاءات', total, '· نوافذ', len(sheets), '· كلمات غابت:', sorted(W(o.body) - W(n.body)))
hr = lambda e: {a.get('href') for a in e.xpath('//body//a[@href]')} | {a.get('src') for a in e.xpath('//body//*[@src]')}
print('روابط ووسائط غابت:', sorted(hr(o) - hr(n)))
