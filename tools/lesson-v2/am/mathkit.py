# -*- coding: utf-8 -*-
"""الأرقام والأشكال والنقط، يشترك فيها maharati_cards.py وmarkaz_math_cards.py."""
import math
from cardkit import *
N = '٠١٢٣٤٥٦٧٨٩'; num = lambda n: ''.join(N[int(c)] for c in str(n))
CH = {'دائرة': Y, 'مربّع': G, 'مثلّث': R, 'مستطيل': U}   # لون كلّ شكل، ثابتٌ في اللقاءين ٤ و٦
def shp(n, f=None, s='none', w=0, x=''):
    a = f'fill="{f or CH[n]}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"{x}'
    return {'دائرة': f'<circle cx="50" cy="50" r="40" {a}/>', 'مربّع': f'<rect x="12" y="12" width="76" height="76" {a}/>',
            'مثلّث': f'<path d="M50 10 94 86H6Z" {a}/>', 'مستطيل': f'<rect x="4" y="24" width="92" height="52" {a}/>'}[n]
G4 = tuple(CH)
star = 'M' + 'L'.join(f'{50+(42 if i % 2 == 0 else 18)*math.sin(i*math.pi/5):.1f} {52-(42 if i % 2 == 0 else 18)*math.cos(i*math.pi/5):.1f}' for i in range(10)) + 'Z'
PIC['نجمة'] = f'<path d="{star}" fill="{Y}" stroke="{Y}" stroke-width="5" stroke-linejoin="round"/>'
PIC['ورقة شجر'] = p('M50 8C84 30 82 66 50 84 18 66 16 30 50 8Z', G) + ln('M50 24V94M50 46 66 36M50 46 34 36M50 62 66 52M50 62 34 52', '#456C48', 3)
def dots(n, f=None, k='', per=5, o=False):   # صفوف خمسة تبدأ من اليمين؛ o: دوائر فارغة
    f = f or CO[0]; rw = -(-n//per)
    if not n: return ''
    w = 24*min(n, per); a = f'fill="#fff" stroke="{f}" stroke-width="1.8"' if o else f'fill="{f}"'
    return f'<svg class="dt {k}" style="--c:{min(n, per)};--l:{rw}" viewBox="0 0 {w} {24*rw}" role="img" aria-label="{num(n)}">' + ''.join(f'<circle cx="{w-12-24*(i%per)}" cy="{12+24*(i//per)}" r="9" {a}/>' for i in range(n)) + '</svg>'
def many(x, n, per=3):   # n نسخ من رسمٍ واحد
    per = min(n, per); rw = -(-n//per); return f'<svg class="mn" viewBox="0 0 {100*per} {100*rw}" role="img" aria-label="{num(n)}">' + ''.join(f'<g transform="translate({100*(per-1-i%per)+8} {100*(i//per)+8}) scale(.84)">{PIC[x]}</g>' for i in range(n)) + '</svg>'
D1 = lambda n: f'<h2 class="dg">{num(n)}</h2>'
numcards = lambda L_, rows: grid(rows, 'pw mh nc', [f'<article class="c">{D1(n)}{dots(n)}</article>' for n in L_])
def trd(n, w=30):
    q = {4: (-34, -72, 68, 84), 10: (-52, -78, 104, 92)}.get(n, (-32, -78, 64, 92)); return tr(num(n), q, w)
hollow = lambda n: f'<svg class="ho" viewBox="{"-26 -52 52 62" if n == 0 else "-42 -84 84 100"}" role="img" aria-label="{num(n)} مفرّغًا"><text text-anchor="middle">{num(n)}</text></svg>'
def strips(f, a): return f'<figure class="st6"><img src="{W}{f}.jpg" alt="{a}">' + ''.join(f'<b>{num(i)}</b>' for i in range(1, 7)) + '</figure>'
def seqn(S_, O): return '<div class="nms"><div>' + ''.join('<b class="q">؟</b>' if x == '؟' else f'<b>{x}</b>' for x in S_) + '</div><div class="op">' + ''.join(f'<span><b>{x}</b><i></i></span>' for x in O) + '</div></div>'
link = lambda L_, M_, pc: '<div class="zz nz" style="--n:%d"><div>' % len(L_) + ''.join(f'<span><b>{num(n)}</b><i></i></span>' for n in L_) + '</div><div>' + ''.join(f'<span><i></i>{pc(n)}</span>' for n in M_) + '</div></div>'
