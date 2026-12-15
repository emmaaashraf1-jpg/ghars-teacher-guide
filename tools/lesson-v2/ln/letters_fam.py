"""أجسام حروف أوراق العائلة (ث · و · ش) بصورتها المدرسيّة ومسارها من اليمين، تُكتب في src/cards. يُشغَّل مرّة: python -X utf8 tools/lesson-v2/ln/letters_fam.py"""
import re
P = {'ث': ('M240 40 C247 98 214 118 124 118 C36 118 2 98 8 44', (240, 40), [(98, 8), (124, -12), (150, 8)]),
     'و': ('M90 78 C97 36 30 20 26 60 C24 94 62 94 90 78 C95 116 64 141 4 138', (90, 78), []),
     'ش': ('M330 40 C334 94 286 94 284 48 C284 94 238 94 236 48 C238 112 232 160 124 160 C34 160 6 122 14 70', (330, 40), [(258, 4), (284, -16), (310, 4)])}
def draw(c, x, y, k, w, band, line, dot=None, ring=None, r=9, start='#A2460C', dash='.1 11', lw=4):
    """شريط الحرف ومساره المنقّط ونقطة البداية؛ dot نقاط مملوءة، ring دوائر فارغة تُملأ"""
    d, s, n = P[c]; o = f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{d}" stroke="{band}" stroke-width="{w}"/><path d="{d}" stroke="{line}" stroke-width="{lw}" stroke-dasharray="{dash}"/>'
    for a, b in n: o += f'<circle cx="{a}" cy="{b}" r="{r}" ' + (f'fill="{dot}"/>' if dot else f'stroke="{ring}" stroke-width="2.4" stroke-dasharray="3 5"/>')
    return o + (f'<circle cx="{s[0]}" cy="{s[1]}" r="6" fill="{start}"/>' if start else '') + '</g>'
T = '#0d6e6e'
def put(f, i, new, vb=None):
    p = f'tools/lesson-v2/src/cards/fam-print-{f}.html'; s = open(p, encoding='utf-8').read(); m = [m for m in re.finditer(r'(<svg[^>]*>)(.*?)(</svg>)', s, re.S) if 'aria-label="' in m[1]][i]
    h = re.sub(r'viewBox="[^"]*"', f'viewBox="{vb}"', m[1]) if vb else m[1]; texts = re.findall(r'<text.*?</text>', m[2], re.S)
    s = s[:m.start()] + h + new(texts) + '</svg>' + s[m.end():]; open(p, 'w', encoding='utf-8', newline='\n').write(s); print(f, re.search('aria-label="([^"]*)', h)[1], '|', [re.sub('<[^>]+>', '', t) for t in texts])
def at(t, x, y, a='middle'): t = re.sub(r' x="[^"]*" y="[^"]*"', f' x="{x}" y="{y}"', t, count=1); return re.sub(r'text-anchor="\w+"', f'text-anchor="{a}"', t)
B = dict(band='#CBB27A', line='#6B4E2A'); SAND = '<rect x="8" y="8" width="{}" height="{}" rx="16" fill="#f2e6c8"/>'
if __name__ == '__main__':
    put('fgl1a', 0, lambda t: draw('ث', 78, 52, .85, 22, '#D9E2C0', T, ring='#A2460C', r=15) + at(t[0], 180, 20), '0 0 360 190')
    put('fgl1b', 0, lambda t: draw('ث', 92, 92, 1.4, 26, '#D9E2C0', T, ring='#A2460C', r=14) + at(t[0], 266, 36) + at(t[1], 470, 154), '0 0 520 340')
    put('fgl3a', 0, lambda t: draw('و', 130, 18, 1.35, 20, '#D9E2C0', T) + at(t[0], 302, 126) + at(t[1], 210, 236), '0 0 420 250')
    put('fgl3b', 0, lambda t: draw('و', 140, 8, 1.3, 22, '#F1ECE5', '#C79A3B') + at(t[1], 302, 114), '0 0 420 220')
    put('fgl5a', 0, lambda t: draw('ش', 30, 34, .66, 22, '#F1ECE5', T, dot='#cf6f5f', r=11), '0 0 280 160')
    put('fgl5b', 0, lambda t: draw('ش', 62, 58, 1, 24, '#F1ECE5', '#C79A3B', ring='#cf6f5f', r=12) + at(t[1], 346, 20), '0 0 460 240')
    put('fs1b', 0, lambda t: SAND.format(504, 264) + draw('ث', 106, 62, 1.25, 26, dot=T, r=11, **B), '0 0 520 280')
    put('fs2b', 0, lambda t: draw('ث', 112, 46, 1.2, 28, '#E3DBD2', '#6A5D55', ring='#C79A3B', r=13), '0 0 520 230')
    put('fs3a', 0, lambda t: SAND.format(464, 234) + draw('و', 160, 22, 1.4, 22, start=T, **B), '0 0 480 250')
    put('fs5a', 0, lambda t: '<rect x="6" y="6" width="688" height="248" rx="14" fill="#faf5e8"/>' + draw('ش', 90, 60, 1, 22, dot='#cf6f5f', r=11, start=T, **B) + at(t[0], 486, 106) + at(t[1], 610, 206), '0 0 700 260')
    put('fs5b', 0, lambda t: '<rect x="6" y="6" width="688" height="328" rx="18" fill="#faf7f0"/>' + draw('ش', 116, 84, 1.36, 26, '#E3DBD2', T, ring='#cf6f5f', r=13), '0 0 700 340')
