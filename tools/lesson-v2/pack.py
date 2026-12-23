"""حزمتا طباعة أركان اليومين (amn-print-d1/d2) بالتصميم الجديد. النصّ يُقرأ من src/ (يُعدَّل هناك لا في الناتج).
التشغيل من جذر الموقع: python -X utf8 tools/lesson-v2/pack.py"""
import re, html, sys
import lxml.html as L
V = 'k5'  # بادئة خاصّة لأنّ sw.js يحفظ الأصول برقمها
SRC, OUT = 'tools/lesson-v2/src/amn-print-d{}.html', 'amn-print-d{}.html'
T = lambda e: re.sub(r'\s+', ' ', e.text_content()).strip()
q = lambda e, k: e.xpath(f'.//*[contains(concat(" ",normalize-space(@class)," ")," {k} ")]')
inner = lambda e: (html.escape(e.text or '', quote=False) + ''.join(L.tostring(x, encoding='unicode') for x in e)).strip()
# شكل كلّ مجموعة بطاقات بترتيبها في الصفحة، و| تبدأ ورقة جديدة
LAY = {1: [['book', 'slot'], ['draw', '|board'], ['step'], ['three', 'three']], 2: [['word'], ['pair'], ['step'], ['invite', 'four']]}
DAY = {1: 'اليوم الأول', 2: 'اليوم الثاني'}
sys.path.insert(0, 'tools/lesson-v2/amn'); from corners import DAYS  # الأيام ٣ فما بعد
for d, D in DAYS.items(): LAY[d], DAY[d] = [a['lay'] for a in D['acts']], 'اليوم ' + D['name']
norm = lambda t: set(re.findall(r'[\u0621-\u065F\u0670-\u06D3٠-٩]+', t))

def card(e):
    """بطاقة كما في الأصل: صورة أو رسم أو رقم، ثمّ العنوان وسطره"""
    if 'wc' in e.get('class') or not len(e): return f'<div><b class="kt kb">{T(e)}</b></div>'
    im = e.xpath('.//img'); sv = e.xpath('./svg'); big = q(e, 'big') + q(e, 'nm'); t = q(e, 't'); s = q(e, 's'); n = ''
    x = T(t[0]) if t else ''
    m = re.match(r'([٠-٩]+) · (.*)', x)
    if m: n, x = f'<i class="no">{m[1]}</i>', m[2]
    v = f'<img src="{im[0].get("src")}" alt="{im[0].get("alt")}">' if im else L.tostring(sv[0], encoding='unicode', with_tail=False) if sv else f'<b class="kt kb">{T(big[0])}</b>' if big else ''
    return f'<div>{v}<p>{n}' + (f'<b class="kt">{x}</b>' if x else '') + (f'<span>{T(s[0])}</span>' if s else '') + '</p></div>'

for n in LAY:
    d = L.parse(SRC.format(n), L.HTMLParser(encoding='utf-8')).getroot()
    secs, nav = '', ''; end = ''
    for i, sh in enumerate(q(d, 'sheet'), 1):
        tag = q(sh, 'tag')[0]; corner = T(tag); k = re.search(r'#\w{6}', tag.xpath('.//i')[0].get('style'))[0]
        h1, sub, how = T(sh.xpath('.//h1')[0]), T(q(sh, 'sub')[0]), inner(q(sh, 'prompt')[0]); sub2 = sub.split(' — ', 1)[1]
        say = ''
        for x in q(sh, 'summary'):
            if 'المعنى المركزي' in T(x): end = inner(x); continue
            a = T(x); m = re.match(r'(.*?) (\[.*\])\.?$', a); say = f'<p class="say{" ay" if "\uFD3F" in a else ""}">{m[1]} <small>{m[2]}</small></p>'
        strip = f'<header><img src="brand/logo-ghars.webp" alt=""><div><small>{corner}</small><h3>{h1}</h3></div><div><p>{how}</p>{say}</div></header>'
        pages = [strip]; groups = [g for g in sh if g.get('class', '').split(' ')[0] in ('cutrow', 'colpg', 'frames', 'half')]; caps = [T(x) for x in sh.xpath('./h2')]
        assert len(groups) == len(caps) == len(LAY[n][i-1]), (n, i, len(groups), caps)
        for g, c, l in zip(groups, caps, LAY[n][i-1]):
            if l[0] == '|': l = l[1:]; pages.append('')
            pages[-1] += f'<h4>{c}</h4><div class="g {l}">' + ''.join(card(x) for x in g) + '</div>'
        paper = ''.join(f'<div class="a4"><div class="p pk">{x}<footer>{T(q(sh, "foot")[0])}</footer></div></div>' for x in pages)
        nav += f'<a href="#r{i}" style="--k:{k}">{corner.removeprefix("ركن ")}</a>'
        secs += f'<section id="r{i}" style="--k:{k}"><div class="tx"><small>{corner}</small><h2>{h1}</h2><p class="sb">{sub2}</p><p>{how}</p>{say}<button type="button" class="pb" data-one="r{i}">طباعة هذا الركن</button></div><div class="ps">{paper}</div></section>'
    tip = inner(q(d, 'tip')[0]); ttl = T(d.xpath('//title')[0]); lead, rest = tip.split(' اضغطي ', 1); press, use = rest.split('</b>. ', 1)
    eb, ec = re.match(r'<b>(.*?):</b>\s*(.*)', end).groups()
    page = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{ttl}</title><link rel="icon" href="brand/logo-ghars.webp">
<link rel="stylesheet" href="assets/lesson-v2/print.css?v={V}"><link rel="stylesheet" href="assets/lesson-v2/pack.css?v={V}"></head><body class="pack">
<div class="bar"><a class="lg" href="unit-mumin.html#d{n}"><img src="brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span>العودة إلى الوحدة</span></a>
<h1>أركان {DAY[n]}</h1><p class="u">أنا مؤمن</p><p>{lead} {use}</p><div class="act"><button type="button" class="go" onclick="print()">طباعة الحزمة كلّها</button><p>اضغطي {press}</b>.</p></div></div>
<nav class="nv" aria-label="أركان اليوم"><div>{nav}</div></nav>
<main>{secs}<section class="end"><h2>{eb}</h2><p>{ec}</p></section></main>
<script>addEventListener('click',function(e){{var b=e.target.closest('[data-one]');if(!b)return;var s=document.getElementById(b.dataset.one);document.body.classList.add('one');s.classList.add('me');addEventListener('afterprint',function(){{document.body.classList.remove('one');s.classList.remove('me')}},{{once:true}});print()}})</script></body></html>'''
    open(OUT.format(n), 'w', encoding='utf-8', newline='\n').write(page)
    old = norm(' '.join(d.body.itertext())); print(n, 'كلمات غابت:', sorted(old - norm(page)))
