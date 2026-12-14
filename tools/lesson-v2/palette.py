# -*- coding: utf-8 -*-
"""لوحة المواد المعتمدة (2026-12-14): منقولة كما هي من _boat/v2c/build.py.
conv() تجعل كلّ درجة خضراء ثابتة متغيّرًا، وsubjects() تُخرج قيمته لكلّ مادّة."""
import re, math
def lin(c): c /= 255; return c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4
def gam(c): return 12.92*c if c <= .0031308 else 1.055*c**(1/2.4)-.055
def lch(r, g, b):
    r, g, b = lin(r), lin(g), lin(b)
    l = (.4122214708*r+.5363325363*g+.0514459929*b)**(1/3); m = (.2119034982*r+.6806995451*g+.1073969566*b)**(1/3); s = (.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    A = 1.9779984951*l-2.4285922050*m+.4505937099*s; BB = .0259040371*l+.7827717662*m-.8086757660*s
    return .2104542553*l+.7936177850*m-.0040720468*s, math.hypot(A, BB), math.degrees(math.atan2(BB, A)) % 360
def rgb(L, C, H):
    while True:
        a, b = C*math.cos(math.radians(H)), C*math.sin(math.radians(H))
        l, m, s = (L+.3963377774*a+.2158037573*b)**3, (L-.1055613458*a-.0638541728*b)**3, (L-.0894841775*a-1.2914855480*b)**3
        o = (4.0767416621*l-3.3077115913*m+.2309699292*s, -1.2684380046*l+2.6097574011*m-.3413193965*s, -.0041960863*l-.7034186147*m+1.7076147010*s)
        if all(-.0005 <= x <= 1.0005 for x in o) or C <= 0: return tuple(round(255*gam(min(1, max(0, x)))) for x in o)
        C -= .002
hexrgb = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

# ألوان الشعار: فيروزيّ #20A090 · ليمونيّ #BFCB2E · عسليّ #FBB040 · أحمر #E8461E · جذع #723B19
# المادّة: الاسم، اللحظة الكبيرة، نصّها، نصّها المساند، اللون الفاعل (أزرار/أرقام)، الورقة، الورقة على اللحظة
SUB = [
 ('kitabi', 'كتابي المنير', '#1F4D33', '#FFFFFF', '#D5E6D6', '#1F4D33', '#3F8A5A', '#9CCB9F'),
 ('allamni', 'علّمني ربي', '#0E7C74', '#FFFFFF', '#F0FBF9', '#0B6F69', '#20A596', '#A4E4DA'),
 ('ohb', 'أحبّك ربّي', '#FBBF55', '#4A2510', '#6B3A18', '#8F5A06', '#F7AE32', '#723B19'),
 ('rasuli', 'قال رسولي', '#723B19', '#FFFFFF', '#F6DFC6', '#723B19', '#A8672F', '#F3B562'),
 ('adab', 'أدب واقتداء', '#EE8136', '#3A1606', '#471B07', '#A2460C', '#F0802F', '#723B19'),
 ('lisani', 'لساني عربي', '#C9D04F', '#33350B', '#45480F', '#5F6610', '#BFCB2E', '#6A7212'),
 ('markaz-lugha', 'مركز اللغة', '#EEEFC4', '#33350B', '#4F5316', '#585E18', '#CBD55A', '#8B9427'),
 ('maharati', 'مهاراتي', '#BF2F1B', '#FFFFFF', '#FFF1EB', '#B02A17', '#E23F22', '#FFC2AC'),
 ('markaz-math', 'مركز الرياضيات', '#FAD5C1', '#4A1608', '#6B2512', '#A23A22', '#F08A6C', '#C23E1C')]
BLOCK = {'#22332F', '#1C3E3E', '#223130'}
W = 84                                                    # دفء ثابت للسطوح والحبر
def shade(src, s):
    L, C, H = lch(*src); hx = '#%02X%02X%02X' % tuple(src)
    D = hexrgb(s[5]); dl, dc, dh = lch(*D)
    if hx == '#1E2C29': return hexrgb(s[2])
    if hx in BLOCK: return D
    if L < .40: return rgb(L-.04, .014, 50)               # حبر دافئ
    if L > .78:
        if L < .845: L += .06
        return rgb(1-(1-L)*.62, min(.012, (1-L)*.16), W)  # أبيض دافئ
    if C < .022: return rgb(L-.01, .014, 55)
    if L > .62: return rgb(L, .03, dh)
    return D

KEEP = {'#723B19', '#269485', '#6DB8AC', '#53BDEB'}
toks = {}
def is_green(c):
    L, C, H = lch(*c); return .002 < C < .09 and 140 < H < 225 and L < .995
def tok(c): n = '--k%02X%02X%02X' % c; toks[n] = c; return n
def conv(t):
    def h(m):
        x = m.group().upper(); c = hexrgb(x)
        return m.group() if x in KEEP or not is_green(c) else 'rgb(var(%s))' % tok(c)
    def r(m):
        c = tuple(int(v) for v in m.group(1, 2, 3))
        return 'rgba(%d,%d,%d,%s)' % (*c, m.group(4)) if not is_green(c) else 'rgb(var(%s)/%s)' % (tok(c), m.group(4))
    t = re.sub(r'rgba\((\d+),\s*(\d+),\s*(\d+),\s*([\d.]+)\)', r, t)
    return re.sub(r'#[0-9A-Fa-f]{6}\b', h, t)


def deep(s):
    """لوحة الآية: درجة غامقة من لون المادّة، ومرجعها درجة فاتحة منه"""
    L, C, H = lch(*hexrgb(s[5])); l = .26 if L < .45 and C < .1 else .32   # المادّة الغامقة أصلًا تنزل أكثر ليبقى الفرق
    return tuple('#%02X%02X%02X' % rgb(*x) for x in ((l, min(C*.75, .06), H), (.86, min(C*.8, .07), H)))

def subjects():
    css = ['/* مولَّد من tools/lesson-v2/build.py: لوحة كلّ مادّة */']
    for s in SUB:
        v = ';'.join('%s:%d %d %d' % (n, *shade(c, s)) for n, c in sorted(toks.items()))
        css.append(':root[data-s="%s"]{--gi-ln:%s;--bark:%s;--bark2:%s;--leaf:%s;--leaf2:%s;--on:%s;--on2:%s;--onleaf:%s;%s}' % (s[0], s[5], *deep(s), s[6], s[6], s[3], s[4], s[7], v))
    return '\n'.join(css)+'\n'

norm = lambda t: re.sub(r'\s+', ' ', re.sub('[\u064b-\u0652\u0670]', '', t)).strip()
LEAF = {norm(s[1]): s[6] for s in SUB}
