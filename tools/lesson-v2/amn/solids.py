# -*- coding: utf-8 -*-
"""رسوم المجسّمات الأربعة وما يشبهها، يشترك فيها maharati_cards.py وmarkaz_math_cards.py في «أنا مؤمن»."""
from mathkit import *
SOL = {'كرة': (Y, '#F3D58D', '#CB9A2D'), 'مكعّب': (G, '#8DB48F', '#456C48'), 'مخروط': (R, '#DE8A77', '#9E3F2B'), 'هرم': (U, '#8FB9C8', '#40707F')}
def sol(n, col=1):   # المجسّم في مربّع ١٠٠، ملوّنًا أو مفرّغًا للتلوين
    m, l_, d = SOL[n] if col else ('#fff',)*3; s = '' if col else f' stroke="{K}" stroke-width="1.8" stroke-linejoin="round"'
    P = lambda q, f: f'<path d="{q}" fill="{f}"{s}/>'
    if n == 'كرة': return f'<circle cx="50" cy="50" r="40" fill="{m}"{s}/>' + (f'<path d="M87.600 36.300A40 40 0 0 1 36.300 87.600 50 50 0 0 0 87.600 36.300Z" fill="{d}" opacity=".55"/><ellipse cx="38" cy="31" rx="12" ry="8" transform="rotate(-35 38 31)" fill="{l_}"/>' if col else f'<path d="M22 40Q26 24 42 20" fill="none" stroke="{K}" stroke-width="1.6" stroke-linecap="round"/>')
    if n == 'مكعّب': return P('M50 8 88 28 50 48 12 28Z', l_) + P('M12 28 50 48V92L12 72Z', m) + P('M88 28 50 48V92L88 72Z', d)
    if n == 'مخروط': return P('M50 6 86 78A36 13 0 0 1 14 78Z', m) + (P('M50 6 86 78A36 13 0 0 1 58 90.700Z', d) if col else f'<path d="M14 78A36 13 0 0 1 86 78" fill="none" stroke="{K}" stroke-width="1.200" stroke-dasharray="3 2.600"/>')
    return P('M50 8 8 74 46 92Z', m) + P('M50 8 46 92 92 72Z', d)
S3 = lambda n, col=1: f'<svg class="sh" viewBox="0 0 100 100" role="img" aria-label="{n}">{sol(n, col)}</svg>'
PIC.update({
 'كرة لعب': c(50, 50, 42, '#F4EEE4') + p('M50 8A42 42 0 0 1 92 50Q70 42 50 50 42 28 50 8Z', R) + p('M8 50A42 42 0 0 0 50 92Q58 70 50 50 28 58 8 50Z', U) + p('M50 92A42 42 0 0 0 92 50Q70 42 50 50 58 70 50 92Z', Y) + '<circle cx="50" cy="50" r="42" fill="none" stroke="#B9AEA1" stroke-width="1"/>',
 'صندوق': p('M50 10 90 28 50 46 10 28Z', A) + p('M10 28 50 46V92L10 72Z', B) + p('M90 28 50 46V92L90 72Z', D) + p('M26 17.200 34 13.600 74 31.500V48L66 51.600V35.200Z', '#F0E3CF'),
 'هديّة': p('M50 12 88 30 50 48 12 30Z', '#7FAE82') + p('M12 30 50 48V92L12 73Z', G) + p('M88 30 50 48V92L88 73Z', '#456C48') + p('M27 37 35 41V85L27 81Z', '#F0DCA3') + p('M73 37 65 41V85L73 81Z', '#D9C07A') + p('M27 23 35 19 73 37 65 41ZM65 19 73 23 35 41 27 37Z', '#F0DCA3') + ln('M50 29Q34 8 28 18T50 29Q66 8 72 18T50 29', R, 4),
 'قمع البوظة': c(50, 27, 23, '#F3E1C4') + p('M31 17Q38 6 50 6 40 12 36 24Z', '#FBF3E6') + p('M24 36H76L50 96Z', B) + ln('M34 37 59 76M50 37 66 60M66 37 41 76M50 37 34 60', D, 1.8) + r(22, 32, 56, 7, D, 3),
 'قمع المرور': r(10, 82, 80, 9, '#9E3F2B', 2) + p('M44 10H56L76 82A26 6 0 0 1 24 82Z', R) + p('M39 30H61L66 47A18 4 0 0 1 34 47Z', '#F4EEE4') + p('M32 57H68L72 70A24 5 0 0 1 28 70Z', '#F4EEE4'),
 'خيمة': p('M50 10 6 78 48 92Z', '#E9D3AE') + p('M50 10 48 92 94 76Z', D) + p('M29 60 18 82 38 88.700Z', '#6B4A2C') + ln('M50 10V3', K, 2.4)})
PIC['سقف هرميّ'] = p('M22 52 50 62V94L22 82Z', '#F0E3CF') + p('M78 50 50 62V94L78 80Z', '#D9C4A2') + p('M31 68 41 72V90L31 86Z', D) + p('M50 6 10 52 49 68Z', '#C8553D') + p('M50 6 49 68 90 50Z', '#9E3F2B')
PIC['برتقالة'] = PIC.get('برتقالة') or c(50, 53, 39, '#E58A2E') + c(38, 40, 9, '#F2AA5C') + p('M50 16Q62 2 78 8 70 22 52 18Z', G) + c(50, 17, 3.4, '#6B4A2C')
