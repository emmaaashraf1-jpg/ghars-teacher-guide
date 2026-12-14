# مولّد استمارتَي التقييم ٤–٦ (الفصلان ١ و٢). التشغيل من جذر الموقع: python tools/assessment/build.py
# المؤشّرات في indicators.json، وهي من الاستمارتين الرسميّتين بلا إضافة.
import io, re, html, json
ROOT = ''
DATA = json.load(io.open('tools/assessment/indicators.json', encoding='utf-8'))
TERMS = {1: 'الأول', 2: 'الثاني'}
# المجال: لون الورقة، لون النصّ، لون شريط العنوان
DOM = [('المعرفية', '#25A593', '#0B6F69', '#E6F3F0'), ('اللغوية', '#BFCB2E', '#5F6610', '#F3F4DC'),
       ('الحركية', '#F7AE32', '#8F5A06', '#FDF1DA'), ('الاجتماعية', '#E23F22', '#B02A17', '#FBE8E3'),
       ('الإدراكية', '#F0802F', '#A2460C', '#FCEADD')]
PAGES = [(0, 1), (2, 3), (4,)]
LEAF = '<svg class="leaf" viewBox="0 0 24 24"><path d="M3 21C2 9 9 3 21 3c0 12-6 19-18 18Z" fill="{c}"/><path d="M4 20 15 9" stroke="#fff" stroke-width="1.3" stroke-linecap="round" opacity=".75"/></svg>'

def table(i, rows):
    name, leaf, ink, tint = DOM[i]
    h = f'<table style="--leaf:{leaf};--ink2:{ink};--tint:{tint}"><colgroup><col class="a"><col class="r"><col class="r"><col class="r"><col class="n"></colgroup>'
    h += f'<thead><tr><th class="dom">{LEAF.format(c=leaf)}المهارة {name}</th><th>دائمًا</th><th>أحيانًا</th><th>إطلاقًا</th><th class="nt">التوصيات</th></tr></thead><tbody>'
    for r in rows:
        r = html.escape(re.sub(r'\s+', ' ', r))
        r = re.sub(r'\s*(\([^()]*[^()\s][^()]*\))$', r' <small>\1</small>', r) if not r.startswith('يعدّ') else r
        r = r.replace('( ) – ( )', '(<b class="gap"></b>) – (<b class="gap"></b>)')
        h += f'<tr><td class="i">{r}</td>' + '<td class="c"><i></i></td>' * 3 + '<td class="note"></td></tr>'
    return h + '</tbody></table>'

def build(n):
    d = DATA[str(n)]; term = TERMS[n]; title = f'سجل قياس مهارات الطفل للفصل الدراسي {term}'
    ps = ''
    for k, pg in enumerate(PAGES):
        rows = sum(len(d[i]) for i in pg)
        rh = round(min(12.6, (200, 221, 200)[k] / rows), 2)  # الصفوف تملأ الصفحة
        head = f'''<header class="mast"><img class="lg" src="{ROOT}brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><div class="tt"><h1>سجل قياس مهارات الطفل</h1><p>للفصل الدراسي {term}</p></div><img class="hr" src="brand/logo-hrsd.png" alt="الموارد البشرية والتنمية الاجتماعية"></header>
<div class="who"><span>اسم الطفل/ة:<b></b></span><span>مقدمة الرعاية:<b></b></span><span class="age">الفئة: ٤ – ٦ سنوات</span></div>''' if k == 0 else \
            f'<header class="run"><img src="{ROOT}brand/logo-ghars.webp" alt=""><span>{title}</span><span class="nm">اسم الطفل/ة:<b></b></span></header>'
        tail = '<div class="sign"><div><span>توقيع المعلمة</span></div><div><span>توقيع المديرة</span></div></div>' if k == 2 else ''
        ps += f'<section class="pg p{k+1}" style="--rh:{rh}mm">{head}<main>' + ''.join(table(i, d[i]) for i in pg) + f'{tail}</main><footer><span>نادي غرس القيم للطفولة</span><span>صفحة {"١٢٣"[k]} من ٣</span></footer></section>'
    css = io.open('tools/assessment/form.css', encoding='utf-8').read()
    io.open(f'child-assessment-5-6-term{n}.html', 'w', encoding='utf-8', newline='\n').write(
        f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=830"><title>{title} · ٤–٦ سنوات — غرس القيم</title><style>{css}</style></head><body><div class="bar"><button onclick="print()">طباعة أو حفظ PDF</button></div>{ps}</body></html>')
    print(n, [len(x) for x in d], sum(map(len, d)))
for n in TERMS: build(n)
