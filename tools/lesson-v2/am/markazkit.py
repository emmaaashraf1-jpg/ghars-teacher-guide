# -*- coding: utf-8 -*-
"""أدوات بطاقات المراكز المشتركة بين fam/markaz_cards.py وmk/markaz_cards.py: مسارات الحروف، والشبكات، والحلقات."""
from mathkit import *
cell = lambda b, k='': f'<div class="{k}">{b}</div>'
LV = 'م = مستقل · ت = بتلميح · س = بمساعدة مباشرة'
PATH = {'ث': ('-62 -84 124 100', ('M46,-34 C50,-14 40,0 0,0 C-40,0 -50,-12 -46,-32',), ((26.5, -3, 164), (-38.4, -7.7, -145)), ((46, -34),), ((0, -66), (12, -46), (-12, -46)))}   # المسار من ملفّ «كتابة الأحرف الهجائية»
PATH['و'] = ('-42 -60 84 96', ('M18,-14 C-2,-8 -12,-22 -4,-36 C6,-52 28,-44 28,-22 C28,8 8,26 -28,24',), ((-6.6, -28.8, -82), (28, -19.8, 92), (-4.1, 21.9, 165)), ((18, -14),), ())
PATH['ش'] = ('-70 -98 144 146', ('M62,-30 C64,-12 60,0 50,0 C40,0 37,-10 37,-26 C37,-8 32,0 23,0 C13,0 10,-10 10,-26 C12,10 6,34 -24,34 C-52,34 -58,16 -52,-8',), ((53.5, -.6, 161), (33.7, -6.9, 117), (10.3, -18.1, 89), (-8.8, 31.2, 157), (-53.5, 14.5, -101)), ((62, -30),), ((36, -76), (48, -56), (24, -56)))
def road_(l, say):   # مسار الحرف كبيرًا: يصفّ الطفل القطع على المسار، ثمّ يضع النقاط في دوائرها
    vb, D_, AW, ST, DT = PATH[l]
    return sheet_('rd', f'<svg viewBox="{vb}" role="img" aria-label="مسار حرف {l}"><g fill="none" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{d}" stroke="#E3EBA0" stroke-width="15"/>' for d in D_) + ''.join(f'<path d="{d}" stroke="{CO[0]}" stroke-width="1" stroke-dasharray="3 2.6"/>' for d in D_) + ''.join(f'<circle cx="{x}" cy="{y}" r="8" stroke="#B5311A" stroke-width="1" stroke-dasharray="2.6 2"/>' for x, y in DT) + '</g>' +
        ''.join(f'<path d="M-3.4-3.6 3.4 0-3.4 3.6Z" fill="{CO[0]}" transform="translate({x} {y}) rotate({r_})"/>' for x, y, r_ in AW) + ''.join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#B5311A"/>' for x, y in ST) + f'</svg><p>{say}</p>')
board = lambda L_: sheet_('g12 lwh bk', ''.join(cell(l) for l in L_.split()))
quad = lambda C, k='': sheet_('q4 ' + k, ''.join(f'<article>{x}</article>' for x in C))
six = lambda L_: sheet_('q6', ''.join(f'<article><b>{l}</b></article>' for l in L_.split()))
six_ = lambda C, k='': sheet_('q6 ' + k, ''.join(f'<article>{x}</article>' for x in C))
POS = ('أوّل الكلمة', 'وسط الكلمة', 'آخر الكلمة')
NOTE = 'يُسجَّل مرّة واحدة بعد التطبيق الفردي، ولا يتحوّل المركز إلى اختبار.'; NOTE2 = 'يُسجَّل مرّة واحدة في بطاقة الملاحظة، ولا يتحوّل المركز إلى اختبار.'
MC = lambda: (CO[0], '#2E6E8C', '#585E18', '#6E4A8C', '#8A5A2B')
ring = lambda n: f'<article><i>{num(n) if n else ""}</i></article>'
rings = lambda R_: sheet_('rg', ''.join(ring(n) for n in R_))
srch = lambda L_, s: sheet_('g12 lwh', ''.join(f'<div style="color:{MC()[(i*s+i//3) % 5]}">{num(n)}</div>' for i, n in enumerate(L_)))
PATH['ت'] = (PATH['ث'][0], PATH['ث'][1], PATH['ث'][2], PATH['ث'][3], ((13, -50), (-13, -50)))
PATH['ه'] = ('-52 -62 104 112', ('M0,-44 C-6,-30 -34,-20 -34,6 C-34,28 -16,38 2,38 C22,38 34,24 34,6 C34,-18 14,-28 0,-44',), ((-28.6, -14.5, 121), (-13.2, 34.8, 25), (31.4, -8.5, -106)), ((0, -44),), ())
rows3 = lambda C, k='': sheet_('w3 ' + k, ''.join(f'<article>{x}</article>' for x in C))
