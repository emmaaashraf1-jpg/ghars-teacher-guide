"""سجلّ ملاحظة الوحدة «أنا مؤمن» بتصميم صفحة الوحدة.
يقرأ الأوراق من src/sijil-amn.html (النصّ يُعدَّل هناك لا في الناتج) ويكتب sijil-amn.html؛ يُشغَّل بعد unit.py.
التشغيل من جذر الموقع: python -X utf8 tools/lesson-v2/sijil.py"""
import re, json, collections
import lxml.html as L
V = 's5'  # بادئة خاصّة لأنّ sw.js يحفظ الأصول برقمها
SRC, OUT = 'tools/lesson-v2/src/sijil-amn.html', 'sijil-amn.html'
d = L.parse(SRC, L.HTMLParser(encoding='utf-8')).getroot()
T = lambda e: re.sub(r'\s+', ' ', e.text_content()).strip()
q = lambda e, k: e.xpath(f'.//*[contains(concat(" ",normalize-space(@class)," ")," {k} ")]')
SUB = {'كتابي المنير': 'kitabi', 'علّمني ربي': 'allamni', 'أحبّك ربّي': 'ohb', 'قال رسولي': 'rasuli', 'أدب واقتداء': 'adab', 'لساني عربي': 'lisani', 'مهاراتي': 'maharati', 'مركز اللغة': 'markaz-lugha', 'مركز الرياضيات': 'markaz-math'}
PAL = {m[0]: m[1:] for m in re.findall(r':root\[data-s="([\w-]+)"\]\{--gi-ln:(#\w+);.*?--leaf:(#\w+);.*?--on:(#\w+)', open('assets/lesson-v2/subjects.css', encoding='utf-8').read())}
ORD = ['الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس', 'السابع', 'الثامن', 'التاسع', 'العاشر']
days = json.load(open('tools/lesson-v2/gen/days.json', encoding='utf-8'))
# ملفّ كلّ لقاء: ترتيب اللقاء داخل مادّته في جدول الأيّام
F = collections.defaultdict(list)
for x in days:
    for i in x['items']:
        if i['src']: F[re.match(r'amn-(markaz-\w+|\w+)-', i['src'])[1]].append((x['n'], i['src'][:-5]))
sheets, lev = [], None
for s in d.xpath('//section[@class="sheet"]'):
    a, b = [T(x).split(': ', 1)[1] for x in q(s, 'sh-meta')[0]]
    k = SUB[a]; dn, f = F[k].pop(0); assert ORD[dn-1] == b, (f, b)
    l = [[T(q(x, 'lvind')[0]), [[T(q(r, 'lvt')[0]), T(q(r, 'lvd')[0])] for r in q(x, 'lvrow')]] for x in q(s, 'lvblock')]
    assert lev in (None, l); lev = l; assert len(s.xpath('.//tbody/tr')) == 15
    sheets.append({'f': f, 'd': dn, 's': a, 't': T(q(s, 'sh-title')[0]), 'c': PAL[k]})
assert not any(F.values()) and len(sheets) == 52
order = {i['src'][:-5]: n for n, i in enumerate(i for x in days for i in x['items'] if i['src'])}
sheets.sort(key=lambda x: order[x['f']])
s0 = d.xpath('//section[@class="sheet"]')[0]; foot = [T(x) for x in q(s0, 'sh-foot')[0]]
H1, P = T(d.xpath('//h1')[0]), T(d.xpath('//div[@class="intro"]/p')[0]); i = P.index('اطبعي الأوراقَ')
ar = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
unit = L.parse('unit-mumin.html', L.HTMLParser(encoding='utf-8')).getroot()
rail = ''.join(L.tostring(x, encoding='unicode', with_tail=False) for x in q(unit, 'dy'))
data = {'sheets': sheets, 'lev': lev, 'club': T(q(s0, 'bclub')[0]), 'eye': T(q(s0, 'beyebrow')[0]), 'foot': foot, 'ord': ORD}
h1a, h1b = H1.split(' — ')
page = f'''<!DOCTYPE html>
<html data-s="allamni" lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T(d.xpath('//title')[0])}</title><link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="assets/lesson-v2/subjects.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/hero/hero.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/unit.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/sijil.css?v={V}"></head><body>
<header class="hero"><div class="hv" data-motion="2.4" data-scale=".84" data-tone="warm" aria-hidden="true"><img src="assets/lesson-v2/hero/boat.webp" alt="" fetchpriority="high"></div>
<div class="top"><a class="logo" href="unit-mumin.html"><img src="brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>العودة إلى الوحدة</span></a></div>
<div class="hc"><h1>{h1a}</h1><p>{h1b}</p></div></header>
<nav class="rail" aria-label="أيّام الوحدة"><div class="ri">{rail}</div></nav>
<div class="shell"><aside class="side"><nav id="ls" aria-label="لقاءات اليوم"></nav></aside>
<main id="main"><p class="ld how">{P[:i].strip()}</p><div id="sh"></div>
<section class="lv"><h2>وصفُ المستويات</h2><div>{''.join(f'<div><h3>{a}</h3><ol>' + ''.join(f'<li><i class="o o{n}"></i><p><b>{x}</b>{y}</p></li>' for n, (x, y) in enumerate(b, 1)) + '</ol></div>' for a, b in lev)}</div></section>
<section class="pr"><div><h2>الطباعة</h2><p>{P[i:]}</p></div><div><button type="button" class="btn" data-p="one">هذه الورقة</button><button type="button" data-p="day">أوراق اليوم</button><button type="button" data-p="all">أوراق الوحدة كلّها ({ar(len(sheets))})</button></div></section></main></div>
<footer><p>وحدة أنا مؤمن · نادي غرس القيم للطفولة</p>{L.tostring(q(unit, 'gq-dev-credit')[0], encoding='unicode', with_tail=False)}</footer>
<div id="paper" aria-hidden="true"></div>
<script id="data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>
<script src="assets/lesson-v2/sijil.js?v={V}"></script><script src="assets/lesson-v2/hero/hero.js?v={V}" defer></script></body></html>'''
open(OUT, 'w', encoding='utf-8', newline='\n').write(page)
norm = lambda t: set(re.findall(r'[\u0621-\u065F\u0670-\u06D3٠-٩]+', t))
print('أوراق', len(sheets), '· كلمات غابت:', sorted(norm(' '.join(d.body.itertext())) - norm(page)))
