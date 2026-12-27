# -*- coding: utf-8 -*-
"""أوراق «الليل والنهار» تملأ ورقة A4 (print-lf.css والصنف lf)، ومعها رسومٌ مفرّغة لما يُلوَّن. يعمل بعد print.py على الناتج، ولا يعيد نفسه:
python -X utf8 tools/lesson-v2/ln/fill_sheets.py"""
import re
F = 'a1a a2b a3a a3b a4b a5a d1 d2 d3 d4 d5 d_a d_b k2b l1b l2a l2b l3a l4a l4b m_a m_b mizan o1a o1b o2a p_a p_b r_b'.split()
CLS = {'a1a': 'fit', 'a3a': 'fit', 'a5a': 'c3', 'o1a': 'c3', 'm_b': 'one'}   # أصنافٌ لشبكة البطاقات: أصغر من خانة اللوحة، ثلاثة أعمدة، بعرض الورقة
L = '<link rel="stylesheet" href="assets/lesson-v2/print-ln.css?v=n1">'
def rd(f): return open(f,encoding='utf8',newline='').read()
def wr(f,h): open(f,'w',encoding='utf8',newline='').write(h)
if 'print-lf' in rd('ln-print-a1a.html'): raise SystemExit('طُبّق من قبل')
for x in F:
    f = f'ln-print-{x}.html'; h = rd(f); assert h.count(L) == 1 and h.count('<body class="sk">') == 1, f
    h = h.replace(L, L + '<link rel="stylesheet" href="assets/lesson-v2/print-lf.css?v=f1">').replace('<body class="sk">', '<body class="sk lf">')
    if x in CLS: assert '<div class="cards">' in h, f; h = h.replace('<div class="cards">', f'<div class="cards {CLS[x]}">')
    wr(f, h)
K='fill="none" stroke="#0B6F69" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"'
sv=lambda b,l:f'<svg viewBox="8 8 48 48" role="img" aria-label="{l}"><g {K}>{b}</g></svg>'
OUT={'hilal':sv('<path d="M38 13a20 20 0 1 0 13 28A17 17 0 0 1 38 13Z"/>','هلال للتلوين'),
 'badr':sv('<circle cx="32" cy="32" r="20"/><circle cx="25" cy="26" r="4"/><circle cx="39" cy="35" r="5"/><circle cx="27" cy="41" r="2.6"/><circle cx="38" cy="22" r="2"/>','بدر للتلوين'),
 'shams':sv('<circle cx="32" cy="32" r="11"/>'+''.join(f'<path d="M32 16V11" transform="rotate({a} 32 32)"/>' for a in range(0,360,45)),'شمس للتلوين'),
 'najm':sv('<path d="M32 12l5.6 12.3 13.4 1.5-10 9 2.8 13.2L32 41.300l-11.800 6.700 2.800-13.200-10-9 13.400-1.500Z"/>','نجمة للتلوين')}
OUT['qamar']=OUT['badr']
def swap(f,start,end,m):
    h=rd(f);i=h.index(start);j=h.index(end,i);b=h[i:j]
    for k,v in m.items():
        b,n=re.subn(r'<div class="ph"><img src="units-art/ws-am/'+k+r'\.jpg".*?</span></div>',lambda _:v,b);assert n==1,(f,k,n)
    wr(f,h[:i]+b+h[j:])
HALF='<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="18" fill="none" stroke="#0B6F69" stroke-width="3"/><path d="M32 14 a18 18 0 0 1 0 36z" fill="none" stroke="#0B6F69" stroke-width="3"/></svg>'
swap('ln-print-d4.html','<!-- 4)','</body>',{k:OUT[k] for k in('hilal','badr')})
h=rd('ln-print-d4.html');assert h.count(HALF)==1
h=h.replace(HALF,sv('<circle cx="32" cy="32" r="20"/><path d="M32 12v40"/>','نصف القمر للتلوين'))
a='<img src="units-art/ws-am/felt-dhikr-nawm.jpg" alt="أدعو ربي"';assert h.count(a)==1
wr('ln-print-d4.html',h.replace(a,'<img src="units-art/ws-am/felt-shukr.jpg" alt="أدعو ربي"'))
swap('ln-print-d1.html','آياتُ السماء — تُلوَّن','class="foot"',{k:OUT[k] for k in('shams','qamar','najm')})
h=rd('ln-print-d2.html')
for y,s in((70,21),(98,13)):
    q=f'<text x="150" y="{y}"';assert h.count(q)==1;h=h.replace(q,f'<text x="312" y="{y}"')
wr('ln-print-d2.html',h)
OUT['nabat']=sv('<path d="M22 40h20l-2.500 14h-15ZM20.500 36h23v4h-23ZM32 36V22M32 27C22 27 18 21 18 14C27 14 32 19 32 27ZM32 23C32 15 37 11 46 11C46 19 41 23 32 23Z"/>','نبات للتلوين')
swap('ln-print-d2.html','نِعَمُ الشمس — تُلوَّن','class="foot"',{'nabat':OUT['nabat']})
B='<path d="M20 8 a10 10 0 0 0 0 20 a8 8 0 0 1 0 -20z" fill="#C79A3B"/><line x1="20" y1="30" x2="20" y2="34" stroke="#8a6a4a" stroke-width="3"/>'
N='<path d="M20 6a10 10 0 0 0-6 18c1.500 1.200 2 2.500 2 4h8c0-1.500.5-2.800 2-4a10 10 0 0 0-6-18Z" fill="#fff" stroke="#C79A3B" stroke-width="2"/><path d="M16.500 31h7M18 34h4" stroke="#8a6a4a" stroke-width="2.4" stroke-linecap="round"/>'
for f in('ln-print-a5a.html','ln-print-d_a.html'):
    h=rd(f);assert h.count(B)==1,f;wr(f,h.replace(B,N))
h=rd('ln-print-l2b.html');wr('ln-print-l2b.html',h.replace('<div class="letters">','<div class="letters one">'))
