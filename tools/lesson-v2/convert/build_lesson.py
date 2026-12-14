# -*- coding: utf-8 -*-
"""يحوّل درسًا من وحدة «أنا مؤمن» إلى التصميم الجديد، بالنصّ كما هو، ولا يكتب في assets/lesson-v2.
التشغيل من جذر المشروع: python -X utf8 tools/lesson-v2/convert/build_lesson.py ohb-1 _ohb-lesson1-v2.html"""
import os, re, sys, shutil, subprocess, tempfile, html as H
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import palette
slug, out = sys.argv[1], sys.argv[2]; subj, n = slug.rsplit('-', 1); src = f'amn-{subj}-lesson{n}.html'
rd = lambda p: open(p, encoding='utf-8').read()
V = re.search(r'base\.css\?v=(\d+)', rd('amn-allamni-lesson1.html'))[1]
old = rd(src)
txt = lambda x: H.unescape(re.sub(r'<[^>]+>', '', x)).strip()
name = next(s[1] for s in palette.SUB if s[0] == subj)
title = txt(re.split(r'<br\s*/?>', re.search(r'(?s)<h1>(.*?)</h1>', old)[1])[-1])
with tempfile.TemporaryDirectory() as t:
    os.mkdir(t+'/_boat'); shutil.copy(src, t)
    r = subprocess.run([sys.executable, '-X', 'utf8', HERE+'/gen_lesson.py', t, src, slug], capture_output=True, text=True, encoding='utf-8', env={**os.environ, 'GH_HUB': name+'|'+title.split(':')[0]})
    assert r.returncode == 0 and 'tab failed' not in r.stdout+r.stderr, r.stdout[-800:]+r.stderr[-1500:]
    h = rd(f'{t}/_boat/{slug}.html')
PR = re.search(r'(?s)class="btn-print sm"[^>]*>(<svg.*?</svg>)', rd('amn-allamni-lesson1.html'))[1]
def sub1(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
L = lambda f: f'<link rel="stylesheet" href="assets/lesson-v2/{f}?v={V}">'
J = lambda f, d='': f'<script src="assets/lesson-v2/{f}?v={V}"{d}></script>'
h = re.sub(r'(?s)<style>.*?</style>', lambda m: L('base.css'), h, count=1)
h = re.sub(r'(?s)<script(?! src="\.\./brand)[^>]*>.*?</script>', '', h)
h, c = re.subn(r'(<section[^>]*class=")panel\b', r'\1panel v2', h); assert c == 11, c
h = sub1(h, '</head>', "<script>if(self!==top)document.documentElement.classList.add('embed')</script>"+''.join(map(L, ('guide.css', 'tabs.css', 'real.css', 'subjects.css', 'theme.css', 'hero/hero.css')))+'<style>'+rd(HERE+'/extra.css')+'</style></head>')
h = sub1(h, '<html lang="ar" dir="rtl">', f'<html data-s="{subj}" lang="ar" dir="rtl">')
GS = ''.join(f'<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/{x}.min.js" defer></script>' for x in ('gsap', 'ScrollTrigger'))
GS = "<script>if(!document.documentElement.classList.contains('embed'))document.write('"+GS.replace('</script>', '<\\/script>')+"')</script>"
h = sub1(h, '</body>', J('base.js')+J('guide.js')+J('real.js')+GS+J('motion.js', ' defer')+J('hero/hero.js', ' defer')+'</body>')
h = h.replace('"../', '"')
h, c = re.subn(r'(?s)<video autoplay.*?</video>', '<div class="hv" data-motion="2.4" data-scale=".84" data-tone="warm" aria-hidden="true"><img src="assets/lesson-v2/hero/boat.webp" alt="" fetchpriority="high"></div>', h, count=1); assert c == 1
h = re.sub(r'href="(kitabi|lisani|ohb|adab|rasuli|maharati|allamni|markaz-lugha|markaz-math)-(\d+)\.html', r'href="amn-\1-lesson\2.html', h).replace('href="unit.html', 'href="unit-mumin.html')
day = re.search(r'unit-mumin\.html#d(\d+)', h)[1]
h = sub1(h, 'onclick="event.preventDefault();var h=this.href;', f"onclick=\"event.preventDefault();var h=this.href;try{{localStorage.setItem('gq-makhluq-day','{day}')}}catch(e){{}}")
def leaf(m):
    k = palette.norm(m[4].split('·')[-1]); assert k in palette.LEAF, k
    return m[1]+m[2]+palette.LEAF[k]+m[3]+m[4]
h = re.sub(r'(style="(?:--c|--pc):)()#[0-9A-Fa-f]{6}(">(?:(?!</small>).)*?<small>)([^<]+)', leaf, h)
# بيانات الغلاف من الدرس نفسه
meta = dict(p.split(':', 1) for p in txt(re.search(r'(?s)class="c-meta">(.*?)</div>', old)[1]).split(' · ') if ':' in p)
meta = {k.strip(): v.strip() for k, v in meta.items()}
bd = txt(re.search(r'(?s)class="c-badge">(.*?)</span>', old)[1])
o1 = txt(re.search(r'(?s)<h1>(.*?)<br', old)[1]); ordn = o1.split('—')[-1].strip()
extra = ' · '.join(bd.split(' · ')[1:])
h, c = re.subn(r'(<div class="hc"><span class="tg"><i></i>)[^<]*', lambda m: m[1]+f'{name} · {ordn}'+(f' · {extra}' if extra else ''), h); assert c == 1
h, c = re.subn(r'<dt>المرحلة</dt><dd>[^<]*', '<dt>المرحلة</dt><dd>'+meta['المرحلة'], h); assert c == 1
h = sub1(h, '<b>دليل المعلمة</b>وحدة أنا مؤمن', '<b>دليل المعلمة</b>وحدة أنا مؤمن · الفصل الدراسي الأول')
# عنوانٌ نصفه الثاني هو الفكرة المركزيّة نفسها: يبقى النصف الأوّل عنوانًا والفكرة تحته، بلا تكرار
a, _, b = title.partition(':'); p = txt(re.search(r'(?s)<div class="hc">.*?<p>(.*?)</p>', h)[1])
if b and palette.norm(b).strip(' .') == palette.norm(p).strip(' .'): h = re.sub(r'(<div class="hc">.*?<h1>).*?(</h1>)', lambda m: m[1]+a.strip()+m[2], h, count=1, flags=re.S)
foot = re.search(r'(?s)<footer>.*?</footer>', rd('amn-allamni-lesson1.html'))[0]
foot = sub1(foot, 'علّمني ربي · اللقاء الأول — الإيمان بالله', f'{name} · {ordn} — {title}')
h, c = re.subn(r'(?s)<footer class="foot">.*?</footer>', lambda m: '</main></div>\n'+foot, h); assert c == 1
h, c = re.subn(r'</footer>\s*</main>\s*</div>', '</footer>', h); assert c == 1
# رابط الطباعة داخل الفقرة يصير زرًّا كباقي أزرار الطباعة
h = re.sub(r'<a href="([^"]+)"(?: target="_blank")+ rel="noopener"><i class="gi" data-i="طباعة / PDF"[^>]*></i>([^<]*)</a>', lambda m: f'<br><a class="btn-print sm" href="{m[1]}" target="_blank" rel="noopener">{PR}{m[2].replace('↗', '').rstrip()}</a>', h)
assert '_boat' not in h and 'نموذج تجريب' not in h
# لا تضيع كلمة: كلّ نصّ في تبويبات الدرس القديم موجود في الجديد، عدا عناوين أعمدة صارت بنيةً
from collections import Counter
def pan(x):
    x = re.sub(r'(?s)<(script|style).*?</\1>', '', x); r = {}
    for k in 'ptahdir p1 p2 p3 pilaj p4 p5 p6 p7 p8 p9'.split():
        m = re.search(r'<(div|section)[^>]*\bid="%s"[^>]*>' % k, x); d = 0
        for q in re.finditer(r'<(/?)%s\b[^>]*>' % m[1], x[m.start():]):
            d += -1 if q[1] else 1
            if d == 0: r[k] = x[m.start():m.start()+q.end()]; break
    return r
words = lambda x: Counter(re.findall(r'[\w\u064b-\u0670]+', H.unescape(re.sub(r'<[^>]+>', ' ', x))))
links = lambda x: {u for u in re.findall(r'(?:href|src)="([^"#][^"]*)"', x)}
OK = set('① ② ③ د المؤشر المؤشّر بيان المعنى المصطلح'.split()); A, B = pan(old), pan(h); bad = 0
for k in A:
    m = {w: q for w, q in (words(A[k])-words(B[k])).items() if w not in OK}; l = links(A[k])-links(B[k])-{'assets/voc-web-book.png'}
    if m or l: bad += 1; print('ناقص', k, m, l)
open(out, 'w', encoding='utf-8', newline='\n').write(h)
miss = [u for u in links(h) if not re.match(r'https?:|mailto:|data:', u) and not os.path.exists(re.split(r'[?#]', u)[0])]
print('تمّ', out, len(h), '| تبويبات ناقصة النصّ:', bad, '| روابط لا ملفّ لها:', miss)
