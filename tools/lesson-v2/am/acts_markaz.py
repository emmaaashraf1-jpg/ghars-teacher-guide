# -*- coding: utf-8 -*-
"""صور «النشاط بلمحة» لمراكز «أنا مخلوق» من أدوات كلّ مركز. python -X utf8 tools/lesson-v2/am/acts_markaz.py
الأرقام من مسارات acts_maharati.py. العدّ والترتيب من اليمين."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from acts_maharati import *
sv = lambda im, n: Image.fromarray(im).save(f'{A}am-markaz-math-lesson{n}.webp', quality=88, method=6)
def num(v, cx, cy, h):
    """مسار أيّ عدد إلى ١٩"""
    if v < 10: return strokes(v, cx, cy, h)
    u = v - 10; return strokes(1, cx - h * (.17 if u == 0 else .3), cy, h) + strokes(u, cx + h * (.2 if u == 0 else .26), cy, h)
def digit(im, v, cx, cy, h, t, c=GRN): return flat(im, mask(num(v, cx, cy, h), t), c)
def ell(im, cx, cy, rx, ry, c, **k): return poly(im, cs(cx, cy, rx, ry, 0, 360, 120), c, **k)
def balloon(im, x, y, c, rx=66, ry=80):
    yy_, xx_ = np.mgrid[:1050, :1400].astype(np.float32); d = ((xx_ - x) / rx) ** 2 + ((yy_ - y) / ry) ** 2; m = np.clip((1 - d) * 34, 0, 1); z = np.sqrt(np.clip(1 - d, 0, 1)); l = .66 + .42 * z - .2 * ((yy_ - y) / ry) - .14 * ((xx_ - x) / rx)
    h = np.exp(-(((xx_ - x + rx * .38) / (rx * .16)) ** 2 + ((yy_ - y + ry * .5) / (ry * .22)) ** 2)); im = poly(im, [(x - 12, y + ry + 13), (x + 12, y + ry + 13), (x, y + ry - 6)], c); return lay(im, np.clip(np.float32(c) * l[..., None] + 120 * h[..., None], 0, 255), m, k=.3, d=(8, 14), f=10)
def tube(im, cx, cy, L, H, r, segs):
    """إصبع لاصق أو قلم سبورة: أجزاء (بداية، نهاية، سمك، لون) من ٠ إلى ١"""
    sh = np.interp(np.linspace(0, 1, 74), (0, .25, .5, 1), (.8, 1.1, 1.02, .68)).astype(np.float32)[:, None]; a = np.radians(r)
    for s, e, k, c in segs:
        w, h = int(L * (e - s)), int(H * k); d = L * ((s + e) / 2 - .5); im = warp(im, np.float32(c) * np.repeat(cv2.resize(sh, (1, h))[:, :, None], w, 1), rr(w, h, min(8, h // 3, w // 3)), quad(cx + d * np.cos(a), cy + d * np.sin(a), w, h, r), k=.22, d=(4, 8), f=6)
    return im
def cube(im, cx, cy, s, top, l, r, c=(244, 238, 226)):
    """مكعّب أرقام بثلاثة أوجه"""
    h, o, t = s * .78, s * .5, s * .42; A_, B_, C__, D_ = (cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h); up = lambda p: (p[0] + o, p[1] - t); Q = [(A_, B_, C__, D_), (up(A_), up(B_), B_, A_), (B_, up(B_), up(C__), C__)]
    g = np.zeros((1050, 1400), np.float32); cv2.fillPoly(g, [np.int32([D_, C__, up(C__), (cx + h + o + 34, cy + h - t + 40), (cx + h + 20, cy + h + 30), (cx - h + 24, cy + h + 30)])], 1); im = np.clip(im * (1 - .34 * cv2.GaussianBlur(g, (0, 0), 12)[..., None]), 0, 255).astype(np.uint8)
    for q, v_, k in zip(Q, (top, l, r), (1., 1.04, .82)):
        f = np.full((1050, 1400, 3), c, np.uint8); f = digit(f, v_, 700, 525, 520, 74); f = f[125:925, 300:1100].astype(np.float32) * k; e = np.ones((800, 800), np.float32); im = warp(im, f, e, q, k=0)
    return im
if __name__ == '__main__':
    # ١: بالونات ٧–١٥، وصورة من ستّ بطاقات مرقّمة ١–٦ ينتظر آخرها موضعه
    im = LIN.copy()
    for i in range(9):
        x, y = 1316 - i * 148, 150 + 26 * (i % 2); im = balloon(im, x, y, (TER, YEL, OLV, BLU)[i % 4]); im = flat(im, mask([np.float64([(x, y), (x + .1, y)])], 88), WHT, .86); im = digit(im, 7 + i, x, y, 46, 8)
    im = sheet(im, 805, 690, 1130, 600, CRM, e=20, edge=GRN); ph = np.asarray(Image.open(L_ + 'mashhad-tabiaa.jpg').convert('RGB')); H, W = ph.shape[:2]; w0 = min(W, int(H * 1020 / 490)); h0 = int(w0 * 490 / 1020); ph = ph[(H - h0) // 2:(H + h0) // 2, (W - w0) // 2:(W + w0) // 2]
    for i in range(6):
        p = cv2.resize(ph[:, int(w0 * (5 - i) / 6):int(w0 * (6 - i) / 6)], (166, 490), interpolation=cv2.INTER_AREA).astype(np.float32); x, y, r = 805 + 426 - 170.5 * i, 690, 0
        if i == 5: im = sheet(im, x, y, 160, 484, (226, 218, 200), e=8, k=0); x, y, r = 130, 720, -5
        im = warp(im, p, rr(166, 490, 8), quad(x, y, 166, 490, r), k=.28, d=(4, 7), f=6); im = flat(im, mask([np.float64([(x, y + 185), (x + .1, y + 185)])], 88), WHT, .95); im = digit(im, i + 1, x, y + 185, 50, 8)
    sv(im, 1)
    # ٢: نموذج الساعة من نقطة البداية، والملقاط ومعدودات البطاقة
    BS = rd(A + 'amn-maharati-lesson1.webp', (1400, 1050)).astype(np.float32); im = LIN.copy(); h, w = 310, 515; m = np.zeros((h, w), np.float32); cv2.rectangle(m, (24, 24), (w - 25, h - 25), 1, -1); m = cv2.GaussianBlur(m, (0, 0), 8)[..., None]; a, b = BS[100:410, 165:680], im[230:540, 780:1295].astype(np.float32); e = np.ones((h, w), bool); e[30:-30, 30:-30] = False; im[230:540, 780:1295] = np.clip(b * (1 - m) + a * np.median(b[e], 0) / np.median(a[e], 0) * m, 0, 255)
    cx, cy, R = 415, 590, 385; im = ell(im, cx, cy, R, R, (206, 172, 128), k=.36, d=(8, 14), f=12); im = ell(im, cx, cy, R - 26, R - 26, WHT, k=.12)
    for v in range(1, 13):
        t = np.radians(v * 30 - 90); x, y = cx + 282 * np.cos(t), cy + 282 * np.sin(t)
        if v == 1: im = ell(im, cx + 345 * np.cos(t), cy + 345 * np.sin(t), 13, 13, OLV, k=0)
        if v < 10: im = sheet(im, x, y, 106, 106, CRM, e=52, k=.26, d=(3, 5), f=5); im = digit(im, v, x, y, 58, 10)
        else: im = flat(im, np.clip(mask([np.float64(circ(x, y, 50))], 3), 0, 1), (176, 168, 150))
    for p, t in (((cx + 92, cy - 54), 17), ((cx, cy - 178), 12)): im = lay(im, np.broadcast_to(np.float32(GRN), im.shape), mask([np.float64([(cx, cy), p])], t), k=.2, d=(3, 5), f=4)
    im = ell(im, cx, cy, 20, 20, TER, k=.2)
    for i, v in enumerate((10, 11, 12)): x = 1270 - 190 * i; im = sheet(im, x, 130, 128, 128, CRM, (4, -4, 3)[i], e=62, k=.3, d=(4, 7), f=6); im = digit(im, v, x, 130, 62, 10)
    im = sheet(im, 1280, 770, 190, 250, CRM, 3, e=22, edge=GRN); im = digit(im, 5, 1280, 770, 120, 19); im = ell(im, 975, 790, 168, 168, (206, 172, 128), k=.36, d=(6, 12), f=10); im = ell(im, 975, 790, 146, 146, (190, 152, 106), k=0)
    for k_, (x, y) in enumerate(((975, 715), (1045, 765), (1018, 850), (932, 850), (905, 765))): im = ball(im, x, y, 36, (TER, YEL, OLV, TER, YEL)[k_])
    sv(im, 2)
    # ٣: مكعّب الأرقام، وقفّاز العدّ بثلاث أصابع مرفوعة، وورقة الأرقام والدائرة على ٣
    im = LIN.copy(); im = cube(im, 1150, 270, 130, 3, 5, 1); SA = (204, 172, 124)
    G = lambda *p: np.float64(p); palm = np.zeros((1050, 1400), np.float32); palm[690:950, 1035:1285] = rr(250, 260, 70); im_ = mask([G((1098, 740), (1066, 520)), G((1162, 740), (1160, 480)), G((1226, 740), (1252, 525))], 58); cuff = np.zeros_like(palm); cuff[900:1010, 1070:1250] = rr(180, 110, 18)
    im = clay(im, cuff, (176, 112, 82), 46); im = clay(im, np.clip(np.maximum(palm, im_), 0, 1), SA, 60); im = clay(im, mask([G((1258, 735), (1262, 790), (1236, 812))], 56), SA, 56); im = clay(im, mask([G((1062, 830), (1092, 785), (1150, 800))], 58), SA, 58)
    im = sheet(im, 500, 475, 860, 780, WHT, e=24, edge=GRN); g = [(2, 5, 1, 4), (6, 3, 2, 5), (4, 1, 6, 3), (5, 2, 3, 1)]; jr = np.random.default_rng(5); J_ = jr.uniform(-18, 18, (4, 4, 2))
    for r_ in range(4):
        for c_ in range(4):
            x, y = 800 - 200 * c_ + J_[r_, c_, 0], 203 + 182 * r_ + J_[r_, c_, 1]; im = digit(im, g[r_][c_], x, y, 108 + 14 * ((r_ + c_) % 2), 15, (GRN, TER, BLU, (150, 112, 60))[(r_ * 3 + c_) % 4])
            if (r_, c_) in ((1, 1), (2, 3)): im = flat(im, mask([np.float64(cs(x, y, 82, 88, -70, 305, 80))], 8), (40, 44, 46))
    im = tube(im, 520, 955, 420, 60, -3, ((0, .06, .24, (40, 44, 46)), (.05, .14, .6, (60, 66, 66)), (.13, .8, 1, (248, 246, 240)), (.78, 1, 1.04, (52, 60, 62)))); sv(im, 3)
    # ٤: ورقة الأشكال المتعدّدة، والعدسة على المثلّث، وبطاقات الأشكال الأربعة
    im = LIN.copy(); im = sheet(im, 520, 540, 900, 900, WHT, e=24, edge=GRN); SQ = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; TR = [(-1.12, .9), (1.12, .9), (0, -1.05)]
    def shp(im, k, x, y, s, c, r=0): return poly(im, rot([(a * s, b * s) for a, b in {'c': cs(0, 0, 1.05, 1.05), 's': SQ, 'r': [(-1.5, -.8), (1.5, -.8), (1.5, .8), (-1.5, .8)], 't': TR}[k]], x, y, r), c, k=.16, d=(2, 4), f=4)
    for k, x, y, s, c, r in (('c', 850, 220, 62, YEL, 0), ('s', 640, 215, 56, BLU, 0), ('t', 420, 225, 66, OLV, 0), ('r', 205, 215, 48, TER, 0), ('r', 810, 400, 54, OLV, 0), ('t', 590, 410, 56, TER, 0), ('c', 390, 415, 54, BLU, 0), ('s', 195, 410, 60, YEL, 0), ('s', 850, 590, 64, TER, 0), ('c', 205, 610, 64, OLV, 0), ('c', 712, 610, 46, TER, 0), ('r', 200, 800, 56, BLU, 0), ('t', 850, 785, 64, BLU, 0), ('r', 840, 910, 40, YEL, 0), ('s', 420, 890, 46, OLV, 0), ('t', 585, 915, 42, YEL, 0)): im = shp(im, k, x, y, s, c, r)
    x, y = 480, 630; im = tube(im, x + 225 * np.cos(np.radians(48)), y + 225 * np.sin(np.radians(48)), 210, 46, 48, ((0, 1, 1, (184, 140, 92)),)); im = ell(im, x, y, 148, 148, (196, 152, 102), k=.36, d=(8, 14), f=10); im = ell(im, x, y, 124, 124, (236, 244, 242), k=0); im = shp(im, 't', x, y + 8, 82, TER); gl = np.clip(mask([np.float64(cs(x, y, 104, 104, 200, 250, 30))], 12), 0, 1); im = flat(im, cv2.GaussianBlur(gl, (0, 0), 2), (255, 255, 255), .8)
    for i, (k, s, c) in enumerate((('c', 66, YEL), ('s', 62, BLU), ('r', 54, OLV), ('t', 68, TER))): im = sheet(im, 1185, 160 + 244 * i, 300, 218, CRM, (2, -2, 1.5, -1.5)[i], e=20, edge=GRN); im = shp(im, k, 1185, 160 + 244 * i, s, c)
    sv(im, 4)
    # ٥: أكواب ١–١٠ في صفّ، وأعواد النقاط في أكوابها، وثلاثة أعواد تنتظر، والمكعّب
    im = LIN.copy(); WD_ = (226, 196, 152); im = sheet(im, 700, 560, 1370, 70, (176, 138, 94), e=12, k=.38, d=(6, 12), f=9)
    def stick(im, cx, cy, L, n, r, c, g=29):
        im = sheet(im, cx, cy, L, 46, WD_, r, e=22, k=.3, d=(4, 7), f=5); a = np.radians(r)
        for j in range(n): d = L / 2 - 26 - j * g; im = ell(im, cx + d * np.cos(a), cy + d * np.sin(a), 9.5, 9.5, c, k=0)
        return im
    for i in range(10):
        x = 1400 - 88 - i * 136; v = i + 1; c = (TER, GRN, BLU)[i % 3]
        if v <= 7: im = stick(im, x, 305, 310, v, -90, c, 24)
        im = poly(im, [(x - 60, 345), (x + 60, 345), (x + 48, 560), (x - 48, 560)], (OLV, (214, 178, 120), (150, 176, 190), (206, 140, 108))[i % 4], k=.34, d=(5, 9), f=7); im = sheet(im, x, 349, 128, 16, WHT, e=7, k=.18, d=(1, 3), f=3); im = sheet(im, x, 455, 88, 96, WHT, e=14, k=.12, d=(2, 3), f=3); im = digit(im, v, x, 455, 58, 10)
    for v, x, y, r, c in ((8, 1010, 700, -4, GRN), (9, 1030, 800, 3, BLU), (10, 1000, 905, -2, TER)): im = stick(im, x, y, 420, v, r, c)
    im = cube(im, 370, 830, 130, 8, 2, 5); sv(im, 5)
