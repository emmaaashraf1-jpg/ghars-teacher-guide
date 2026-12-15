"""أوراق عمل الطفل (مركزا اللغة والرياضيات) بالتصميم المعتمد: python -X utf8 tools/lesson-v2/ws.py [بادئة] [بادئة الناتج]
كلّ ورقة صفحة A4 واحدة. النصّ يُقرأ من src/cards ويُعدَّل هناك لا في الناتج، والشكل في assets/lesson-v2/ws.css."""
import re, sys, html, glob, os
import lxml.html as L
sys.path.insert(0, 'tools/lesson-v2'); import palette
V = 'w1'; NEW = 'w2'; SRC = 'tools/lesson-v2/src/cards/'
COL = {s[0]: (s[5], s[6]) for s in palette.SUB}
q = lambda e, k: e.xpath(f'.//*[contains(concat(" ",normalize-space(@class)," ")," {k} ")]')
txt = lambda e: re.sub(r'\s+', ' ', e.text_content()).strip()
out = lambda e: re.sub(r'\s*\n\s*', '', L.tostring(e, encoding='unicode', with_tail=False))
# حدود كلّ حرف في خطّ الورقة (Amiri غامق، ١٠٠ وحدة) ليملأ حرف التتبّع مكانه: يمين، أعلى، عرض، ارتفاع. قيست بـmeasureText في المتصفّح
BOX = {'هـ': (-40, -52, 80, 66), 'ث': (-42, -64, 84, 68), 'ش': (-45, -73, 89, 98), 'و': (-30, -31, 46, 55), 'ت': (-42, -52, 84, 56), 'ح': (-29, -28, 72, 84), 'س': (-45, -41, 89, 66),
       '١٠': (-40, -61, 82, 73), '١١': (-40, -61, 82, 73), '١٢': (-40, -61, 90, 73), '١٤': (-40, -61, 88, 73), '١٥': (-40, -61, 92, 73), 'بَ': (-42, -104, 84, 131), 'بِ': (-42, -40, 84, 91), 'بُ': (-42, -116, 84, 143)}
def sub(f): return ('markaz-' if f.startswith(('family', 'mk')) else '') + ({'lugha': 'lugha', 'math': 'math'} if f.startswith(('family', 'mk')) else {'lugha': 'lisani', 'math': 'maharati'})['lugha' if 'lugha' in f else 'math']
def act(a):
    h = q(a, 'act-h')[0]; n, t = txt(q(h, 'n')[0]), txt(h.xpath('./h2')[0]); hint = q(a, 'hint')[0]; body = [e for e in a if e is not h and e is not hint and isinstance(e.tag, str)]
    for e in body:
        for g in q(e, 'big'):  # الحرف المتقطّع للتتبّع
            if 'trace' in (g.getparent().get('class') or ''):
                w = txt(g); x, y, bw, bh = BOX[w]; T = [(w, 0)]
                if w.isdigit(): T = [(w[0], -15), (w[1], 15)]; x, bw = -29, 66 if w[1] in '٢٤٥' else 54  # رقمان متقاربان
                y -= 2; bh += 4; k = .2 if 'tracecell' in g.getparent().get('class') else .28 if 'traceone' in g.getparent().get('class') else .22 if len(q(e, 'big')) + len(q(e, 'tr')) > 1 else min(34/bh, 38/bw, .55)
                s = L.fragment_fromstring(f'<svg class="tr" style="--w:{bw*k:.1f};--h:{bh*k:.1f}" viewBox="{x} {y} {bw} {bh}" role="img" aria-label="{w}">{"".join(f'<text x="{o}" y="0" text-anchor="middle" style="stroke-width:{.5/k:.1f};stroke-dasharray:{1.1/k:.1f} {.95/k:.1f}">{g1}</text>' for g1, o in T)}</svg>'); s.tail = g.tail; g.getparent().replace(g, s)
        for s in e.xpath('.//*[local-name()="svg" and @width]'):
            s.set('style', f'--w:{s.attrib.pop("width")};--h:{s.attrib.pop("height")}')
        for i in q(e, 'gi'): i.drop_tree()
        for i in q(e, 'blankbox'):  # حركة الحرف الناقص فوق مربّعه لا بجانبه
            m = re.match('[\u064b-\u0652]+', i.tail or '')
            if m: i.tail = i.tail[m.end():]
            i.text = '\u00a0' + (m[0] if m else '')
        for x in e.xpath('.//span[@style]'): x.attrib.pop('style'); x.set('class', 'tot')
    k = ' '.join('k-' + (e.get('class') or '').split()[0] for e in body if e.get('class')); circ = ' circ' if 'دائرة' in txt(hint) and 'lgrid' in k else ''
    return f'<section class="act {k}{circ}"><h2><i>{n}</i>{html.escape(t)}</h2><p class="hint">{html.escape(txt(hint))}</p><div class="do">{"".join(out(e) for e in body)}</div></section>'
norm = lambda t: set(re.findall(r'[ء-ٰٟ-ۓ٠-٩]+', t)); words = lambda t: norm(' '.join(L.fromstring(re.sub(r'<(style|script).*?</\1>', '', t, flags=re.S)).body.itertext()))
def build(f):
    s = open(SRC + f, encoding='utf-8').read(); b = L.fromstring(s).body; c = COL[sub(f)]
    for x in b.xpath('//comment()'): x.drop_tree()
    h = q(b, 'head')[0]; h1 = txt(h.xpath('.//h1')[0]); ey, t = h1.split(': ', 1); A = [[]]
    for a in q(b, 'act'):  # data-page يبدأ ورقةً جديدة
        if a.get('data-page'): A.append([])
        A[-1].append(act(a))
    nm = [re.sub(r'[⋯\s]+$', '', txt(x)) for x in q(b, 'namerow')[0]]
    SHEETS = ''.join(f'''<main class="sheet"><header><div><small>{ey} · {txt(q(h, 'badge')[0])}</small><h1>{html.escape(t)}</h1></div><img src="brand/logo-ghars.webp" alt="شعار نادي غرس القيم"></header>
<div class="nm">{''.join(f'<span>{x}</span>' for x in nm)}</div>
<div class="acts">{''.join(g)}</div><footer>{html.escape(txt(q(b, 'foot')[0]))}</footer></main>''' for g in A)
    p = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" style="--act:{c[0]};--leaf:{c[1]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(txt(L.fromstring(s).xpath('//title')[0]))}</title><link rel="icon" href="brand/logo-ghars.webp"><link rel="stylesheet" href="assets/lesson-v2/ws.css?v={NEW if f.startswith('mk') else V}"></head><body>
<div class="bar"><p>{html.escape(txt(q(h, 'sub')[0]))}</p><button type="button" onclick="print()">{txt(q(b, 'printbtn')[0])}</button></div>
{SHEETS}</body></html>'''
    open(OUT + f, 'w', encoding='utf-8', newline='\n').write(p); miss = words(s) - words(p)
    print(OUT + f, sum(map(len, A)), 'غاب' if miss else '', sorted(miss) if miss else '')
PRE, OUT = (sys.argv[1:] + ['', ''])[:2]  # ws.py mk- _ : أوراق المسكن وحدها، نسخة معاينة باسم يبدأ بـ_
for f in sorted(os.path.basename(x) for x in glob.glob(SRC + PRE + '*-worksheet.html')): build(f)
