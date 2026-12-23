"""سجلّ ملاحظة الوحدة «أنا مؤمن» بتصميم صفحة الوحدة.
يقرأ الأوراق من src/sijil-amn.html (النصّ يُعدَّل هناك لا في الناتج) ويكتب sijil-amn.html؛ يُشغَّل بعد unit.py.
وحدة الليل والنهار: python -X utf8 tools/lesson-v2/sijil.py ln (لكلّ لقاء فيها مؤشّراته، فالوصف يتبدّل مع الورقة)، ونعمة العائلة: sijil.py fam (٢٣ لقاءً؛ أوراقُ ما عدا «علّمني ربي» يكتبها fam/sijil_src.py)، ونعمة المسكن: sijil.py mk، وأنا مخلوق: sijil.py am
التشغيل من جذر الموقع: python -X utf8 tools/lesson-v2/sijil.py"""
import re, json, collections, sys
import lxml.html as L
V = 's5'  # بادئة خاصّة لأنّ sw.js يحفظ الأصول برقمها
FAM = 'fam' in sys.argv[1:]
MK = 'mk' in sys.argv[1:]
AM = 'am' in sys.argv[1:]
LN = FAM or MK or AM or 'ln' in sys.argv[1:]
PX, UNIT, UPAGE, OUT, ROWS = ('am', 'أنا مخلوق', 'unit-makhluq.html', 'sijil-makhluq.html', 16) if AM else ('mk', 'نعمة المسكن', 'unit-maskan.html', 'sijil-maskan.html', 16) if MK else ('ln', 'الليل والنهار', 'unit-layl-nahar.html', 'sijil-layl-nahar.html', 16) if LN and not FAM else ('family', 'نعمة العائلة', 'unit-family.html', 'sijil-family.html', 16) if FAM else ('amn', 'أنا مؤمن', 'unit-mumin.html', 'sijil-amn.html', 15)
SRC = 'tools/lesson-v2/src/' + OUT
if LN: V = 'am1' if AM else 'mk3' if MK else 'fam3' if FAM else 'ln2'
PH = 'makhlouq' if AM else 'maskan' if MK else 'family' if FAM else 'layl'
SLUG = 'makhluq' if AM else 'maskan' if MK else 'family' if FAM else 'layl-nahar'; P3 = 'am' if AM else 'mk' if MK else 'fam' if FAM else 'ln'
d = L.parse(SRC, L.HTMLParser(encoding='utf-8')).getroot()
T = lambda e: re.sub(r'\s+', ' ', e.text_content()).strip()
q = lambda e, k: e.xpath(f'.//*[contains(concat(" ",normalize-space(@class)," ")," {k} ")]')
SUB = {'كتابي المنير': 'kitabi', 'علّمني ربي': 'allamni', 'أحبّك ربّي': 'ohb', 'قال رسولي': 'rasuli', 'أدب واقتداء': 'adab', 'لساني عربي': 'lisani', 'مهاراتي': 'maharati', 'مركز اللغة': 'markaz-lugha', 'مركز الرياضيات': 'markaz-math'}
PAL = {m[0]: m[1:] for m in re.findall(r':root\[data-s="([\w-]+)"\]\{--gi-ln:(#\w+);.*?--leaf:(#\w+);.*?--on:(#\w+)', open('assets/lesson-v2/subjects.css', encoding='utf-8').read())}
ORD = ['الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس', 'السابع', 'الثامن', 'التاسع', 'العاشر'] + (['الحادي عشر', 'الثاني عشر', 'الثالث عشر', 'الرابع عشر'] if AM else [])
ar = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
NAME = {**SUB, 'أحبك ربي': 'ohb'}
days = json.load(open(f'tools/lesson-v2/{P3}/days.json' if LN else 'tools/lesson-v2/gen/days.json', encoding='utf-8'))
# ملفّ كلّ لقاء: ترتيب اللقاء داخل مادّته في جدول الأيّام
F = collections.defaultdict(list)
for x in days:
    for i in x['items']:
        if FAM:
            if 'lesson' in i['src'] and 'markaz' not in i['src']: F[{'family': 'allamni', 'qal': 'rasuli'}.get(i['src'].split('-')[0], i['src'].split('-')[0])].append((x['n'], i['src'][:-5]))
        elif i['src'] and not (LN and 'lesson' not in i['src']) and not ((MK or AM) and 'markaz' in i['src']): F[re.match(PX + r'-(markaz-\w+|\w+)-', i['src'])[1]].append((x['n'], i['src'][:-5]))
sheets, lev = [], None
for s in d.xpath('//section[@class="sheet"]'):
    a, b = [T(x).split(': ', 1)[1] for x in q(s, 'sh-meta')[0]]
    t = T(q(s, 'sh-title')[0])
    if LN and a not in NAME: a, t = 'علّمني ربي', a  # ورقتان كُتب فيهما عنوان اللقاء مكان المادّة
    if LN: t = ar(t)
    k = NAME[a]; dn, f = F[k].pop(0); assert b in (ORD[dn-1], '_' * 10 if LN else ''), (f, b)
    l = [[T(q(x, 'lvind')[0]), [[T(q(r, 'lvt')[0]), T(q(r, 'lvd')[0])] for r in q(x, 'lvrow')]] for x in q(s, 'lvblock')]
    assert LN or lev in (None, l); lev = lev or l; assert len(s.xpath('.//tbody/tr')) == ROWS and len(l) == 4
    sheets.append({'f': f, 'd': dn, 's': a, 't': t, 'c': PAL[k], **({'lev': l} if LN else {})})
assert not any(F.values()) and len(sheets) == (58 if AM else 17 if MK else 23 if FAM else 19 if LN else 52)
order = {i['src'][:-5]: n for n, i in enumerate(i for x in days for i in x['items'] if i['src'])}
sheets.sort(key=lambda x: order[x['f']])
s0 = d.xpath('//section[@class="sheet"]')[0]; foot = [T(x) for x in q(s0, 'sh-foot')[0]]
H1, P = T(d.xpath('//h1')[0]), T(d.xpath('//div[@class="intro"]/p')[0])
if LN: P = re.sub(r'\((\d+) ', lambda m: f'({ar(m[1])} ', P)
i = P.index('اطبعي الأوراقَ')
unit = L.parse(UPAGE, L.HTMLParser(encoding='utf-8')).getroot()
rail = ''.join(L.tostring(x, encoding='unicode', with_tail=False) for x in q(unit, 'dy') if int(x.get('data-d')) in {y['d'] for y in sheets})
data = {'sheets': sheets, 'lev': lev, 'club': T(q(s0, 'bclub')[0]), 'eye': T(q(s0, 'beyebrow')[0]), 'foot': foot, 'ord': ORD, **({'key': f'ghars-sijil-{SLUG}:v1', 'day': f'gq-{SLUG}-day', 'rows': ROWS} if LN else {})}
h1a, h1b = H1.split(' — ')
COVER = f'<div class="hv mm" data-k="{PH}-lake" aria-hidden="true"><img src="assets/unit-photo/{PH}-lake.webp" alt="" fetchpriority="high"></div>' if LN else '<div class="hv" data-motion="2.4" data-scale=".84" data-tone="warm" aria-hidden="true"><img src="assets/lesson-v2/hero/boat.webp" alt="" fetchpriority="high"></div>'
HCSS, PCSS = ('', f'<link rel="stylesheet" href="assets/lesson-v2/hero/lake.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/hero/photo-unit.css?v={V}">') if LN else (f'<link rel="stylesheet" href="assets/lesson-v2/hero/hero.css?v={V}">', '')
MOTION = '<script src="assets/unit-photo/unit-photo.js?v=2" defer></script>' if LN else f'<script src="assets/lesson-v2/hero/hero.js?v={V}" defer></script>'
DAYB = '<button type="button" data-p="day">أوراق اليوم</button>'
page = f'''<!DOCTYPE html>
<html data-s="allamni" lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T(d.xpath('//title')[0])}</title><link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="assets/lesson-v2/subjects.css?v={V}">{HCSS}<link rel="stylesheet" href="assets/lesson-v2/unit.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/sijil.css?v={V}">{PCSS}</head><body>
<header class="hero">{COVER}
<div class="top"><a class="logo" href="{UPAGE}"><img src="brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>العودة إلى الوحدة</span></a></div>
<div class="hc"><h1>{h1a}</h1><p>{h1b}</p></div></header>
<nav class="rail" aria-label="أيّام الوحدة"><div class="ri">{rail}</div></nav>
<div class="shell"><aside class="side"><nav id="ls" aria-label="لقاءات اليوم"></nav></aside>
<main id="main"><p class="ld how">{P[:i].strip()}</p><div id="sh"></div>
<section class="lv"><h2>وصفُ المستويات</h2><div>{''.join(f'<div><h3>{a}</h3><ol>' + ''.join(f'<li><i class="o o{n}"></i><p><b>{x}</b>{y}</p></li>' for n, (x, y) in enumerate(b, 1)) + '</ol></div>' for a, b in lev)}</div></section>
<section class="pr"><div><h2>الطباعة</h2><p>{P[i:]}</p></div><div><button type="button" class="btn" data-p="one">هذه الورقة</button>{DAYB}<button type="button" data-p="all">أوراق الوحدة كلّها ({ar(len(sheets))})</button></div></section></main></div>
<footer><p>وحدة {UNIT} · نادي غرس القيم للطفولة</p>{L.tostring(q(unit, 'gq-dev-credit')[0], encoding='unicode', with_tail=False)}</footer>
<div id="paper" aria-hidden="true"></div>
<script id="data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>
<script src="assets/lesson-v2/sijil.js?v={V}"></script>{MOTION}</body></html>'''
open(OUT, 'w', encoding='utf-8', newline='\n').write(page)
norm = lambda t: set(re.findall(r'[\u0621-\u065F\u0670-\u06D3٠-٩]+', t))
print('أوراق', len(sheets), '· كلمات غابت:', sorted(norm(' '.join(d.body.itertext())) - norm(page)))
