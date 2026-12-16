# -*- coding: utf-8 -*-
"""صور أنشطة «مهاراتي» في «أنا مخلوق» مطابقةً لنصّ كلّ نشاط. python -X utf8 tools/lesson-v2/am/acts_maharati.py
الأرقام تُرسم من مسار القلم نفسه (DG) فتصلح للتتبّع والصلصال والتلوين. العدّ والترتيب من اليمين."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from acts_ohb import *
sv = lambda im, n: Image.fromarray(im).save(f'{A}am-maharati-lesson{n}.webp', quality=88, method=6)
OLV, TER, SND, BLU, YEL, RED = (122, 146, 96), (196, 112, 78), (232, 222, 200), (74, 122, 176), (236, 190, 66), (200, 74, 62); INK = (70, 82, 78)
# مسارات الأرقام في مربّع ١×١
cs = lambda cx, cy, rx, ry, a=0, b=360, n=24: [(cx + rx * np.cos(np.radians(t)), cy + ry * np.sin(np.radians(t))) for t in np.linspace(a, b, n)]
DG = {0: [cs(.5, .55, .07, .07)], 1: [[(.42, 0), (.5, .3), (.55, .65), (.56, 1)]],
      2: [[(.9, .0), (.86, .14), (.7, .23), (.48, .22), (.3, .12), (.2, 0)], [(.2, 0), (.34, .3), (.42, .65), (.43, 1)]],
      3: [[(1., .0), (.97, .13), (.84, .2), (.7, .14), (.63, .02)], [(.63, .02), (.59, .15), (.45, .21), (.28, .14), (.14, 0)], [(.14, 0), (.28, .3), (.36, .65), (.37, 1)]],
      4: [[(.78, .02), (.5, .06), (.3, .2), (.36, .36), (.66, .42)], [(.66, .42), (.36, .5), (.2, .7), (.28, .9), (.52, .97), (.84, .9)]],
      5: [cs(.5, .56, .3, .38, -90, 270, 40)], 6: [[(.18, .02), (.24, .13), (.42, .16), (.68, .08)], [(.68, .08), (.66, .4), (.7, .72), (.8, 1)]],
      7: [[(.08, 0), (.32, .45), (.5, 1)], [(.5, 1), (.68, .45), (.92, 0)]], 8: [[(.5, 0), (.32, .55), (.08, 1)], [(.5, 0), (.68, .55), (.92, 1)]],
      9: [cs(.42, .24, .24, .22, 0, 360, 30), [(.66, .2), (.67, .5), (.71, .78), (.8, 1)]]}
def sp(p, n=60):
    """منحنى ناعم يمرّ بالنقاط"""
    p = np.float64(p)
    if len(p) > 12: return p
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(q) - 2):
        t = np.linspace(0, 1, n)[:, None]; a, b, c, d = q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o)
def strokes(n, cx, cy, h, w=None):
    w = w or h * .68
    if n == 10: return strokes(1, cx - h * .17, cy, h, w) + strokes(0, cx + h * .2, cy, h, w)
    return [sp(p) * (w, h) + (cx - w / 2, cy - h / 2) for p in DG[n]]
def mask(ps, t, fill=False):
    k = 4; m = np.zeros((1050 * k, 1400 * k), np.uint8)
    for p in ps: cv2.polylines(m, [np.int32(p * k)], False, 255, int(t * k), cv2.LINE_AA)
    return cv2.resize(m, (1400, 1050), interpolation=cv2.INTER_AREA) / 255.
def flat(im, m, c, a=1, **k): return lay(im, np.broadcast_to(np.float32(c), im.shape), m * a, **{'k': 0, **k})
def dots(im, ps, gap=15, r=4, c=INK):
    m = np.zeros((4200, 5600), np.uint8)
    for p in ps:
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; n = max(int(round(d[-1] / gap)), 1)
        for t in np.linspace(0, d[-1], n + 1): cv2.circle(m, (int(np.interp(t, d, p[:, 0]) * 4), int(np.interp(t, d, p[:, 1]) * 4)), int(r * 4), 255, -1, cv2.LINE_AA)
    return flat(im, cv2.resize(m, (1400, 1050), interpolation=cv2.INTER_AREA) / 255., c)
def clay(im, m, c, t):
    """حبل صلصال: تدوير من بُعد الحافّة، وملمس خفيف"""
    b = np.uint8(m > .5); d = cv2.GaussianBlur(cv2.distanceTransform(b, cv2.DIST_L2, 5), (0, 0), 1.6); z = np.sqrt(np.clip(1 - (1 - np.clip(d / (t / 2), 0, 1)) ** 2, 0, 1)) * t / 2
    gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) / 8; n = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1); l = (.42 * gx + .62 * gy) * n + .66 * n
    s = cv2.GaussianBlur((.6 + .55 * np.clip(l, 0, 1) + cv2.GaussianBlur(rng.normal(0, 1, m.shape).astype(np.float32), (0, 0), 3) * .12).astype(np.float32), (0, 0), 1)[..., None]
    return lay(im, np.clip(np.float32(c) * s, 0, 255), m, k=.36, d=(5, 8), f=6)
def ball(im, x, y, r, c): return clay(im, mask([np.float64([(x, y), (x + .1, y)])], 2 * r), c, 2 * r)
def poly(im, pts, c, **k):
    m = np.zeros((4200, 5600), np.uint8); cv2.fillPoly(m, [np.int32(np.float64(pts) * 4)], 255, cv2.LINE_AA); return lay(im, paper(1400, 1050, c), cv2.resize(m, (1400, 1050), interpolation=cv2.INTER_AREA) / 255., **{'k': .24, 'd': (4, 6), 'f': 5, **k})
rot = lambda pts, cx, cy, r: [(cx + x * np.cos(np.radians(r)) - y * np.sin(np.radians(r)), cy + x * np.sin(np.radians(r)) + y * np.cos(np.radians(r))) for x, y in pts]
circ = lambda x, y, r: cs(x, y, r, r, 0, 360, 80)
def pencil():
    q, qm = cut(W_ + 'qalam.jpg'); h_ = cv2.cvtColor(q, cv2.COLOR_RGB2HSV); qm = qm * cv2.GaussianBlur(np.float32(cv2.morphologyEx(np.uint8((h_[..., 1] > 62) | (h_[..., 2] < 105)), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))), (0, 0), .8)
    a = np.degrees(np.arctan2(q.shape[0] * .9, q.shape[1] * .95)); M = cv2.getRotationMatrix2D((q.shape[1] / 2, q.shape[0] / 2), -a, 1); M[:, 2] += (200, 100); sz = (q.shape[1] + 400, q.shape[0] + 200)
    q, qm = cv2.warpAffine(q, M, sz, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(np.float32(qm), M, sz); ys, xs = np.where(qm > .5); return q[ys.min() - 2:ys.max() + 3, xs.min():xs.max()], np.clip(qm[ys.min() - 2:ys.max() + 3, xs.min():xs.max()], 0, 1)
PQ, PQM = pencil(); n_ = PQ.shape[1]; a_, b_ = int(n_ * .135), int(n_ * .86); H_ = 98; J = lambda z: np.concatenate([cv2.resize(z[:, :a_], (190, H_), interpolation=cv2.INTER_CUBIC), cv2.resize(z[:, a_:b_], (560, H_), interpolation=cv2.INTER_CUBIC)], 1)
CN, CM = J(PQ), np.clip(J(PQM), 0, 1); hv = cv2.cvtColor(CN, cv2.COLOR_RGB2HSV).astype(np.float32); bd = np.zeros(CN.shape[:2], np.float32); bd[:, 164:] = 1; bd *= (hv[..., 1] > 150) & (hv[..., 0] > 15); bd = cv2.GaussianBlur(bd, (0, 0), .8)[..., None]
td = cv2.GaussianBlur(np.float32(hv[..., 2] < 105) * (np.arange(750) < 110), (0, 0), 1.5)[..., None]
def color_pencil(im, c, cx, cy, w, r):
    g = cv2.cvtColor(CN, cv2.COLOR_RGB2GRAY).astype(np.float32)[..., None]; g = g / np.median(g[40:60, 400:500]); p = np.clip(np.float32(c) * g, 0, 255); p = p * bd + CN * (1 - bd); p = p * (1 - td) + np.float32(c) * .8 * td
    return warp(im, p, CM, quad(cx, cy, w, w * H_ / 750, r), k=.34, d=(5, 10), f=7)
def put_pencil(im, tx, ty, w, r):
    """قلم رصاص وسنّه عند (tx,ty)؛ السنّ إلى اليسار عند r=0"""
    a = np.radians(r); return warp(im, PQ, PQM, quad(tx + w / 2 * np.cos(a), ty + w / 2 * np.sin(a), w, w * PQ.shape[0] / PQ.shape[1], r), k=.34, d=(6, 12), f=8)
def scribble(im, m, c):
    """تلوين يدويّ بخطوط القلم"""
    n = cv2.GaussianBlur(rng.normal(0, 1, (1050, 1400)).astype(np.float32), (0, 0), sigmaX=9, sigmaY=.9); n = cv2.warpAffine(n, cv2.getRotationMatrix2D((700, 525), 38, 1.45), (1400, 1050), borderMode=cv2.BORDER_REFLECT); return flat(im, m * np.clip(.84 + n / n.std() * .13, .5, 1), c)
if __name__ == '__main__':
    X6 = [1400 - 130 - i * 228 for i in range(6)]
    # ١: ورقة تتبّع الأرقام ١–٦ والقلم، وتحتها الأرقام والأعداد بالصلصال
    im = LIN.copy(); im = sheet(im, 700, 200, 1330, 310, WHT, e=22, edge=GRN)
    for i, x in enumerate(X6): im = dots(im, strokes(i + 1, x, 200, 190))
    s = strokes(1, X6[0], 200, 190)[0]; im = flat(im, mask([s], 9), (60, 60, 58)); im = put_pencil(im, 860, 428, 330, 1)
    for i, x in enumerate(X6):
        c = (OLV, YEL, TER)[i % 3]; im = sheet(im, x, 755, 208, 520, CRM, e=22); im = clay(im, mask(strokes(i + 1, x, 625, 150), 32), c, 32)
        for j in range(i + 1): im = ball(im, x + (48 if i else 0) - 96 * (j % 2) if not (i % 2 == 0 and j == i) else x, 790 + 78 * (j // 2), 30, c)
    sv(im, 1)
    # ٢: بازل الرقم والمعدود ٧–١٠، وتحته الصلصال
    im = LIN.copy(); wd = (222, 196, 158)
    def piece(im, x, y, w, h, tab):
        k = 4; m = np.zeros((4200, 5600), np.uint8); cv2.rectangle(m, (int((x - w / 2) * k), int((y - h / 2) * k)), (int((x + w / 2) * k), int((y + h / 2) * k)), 255, -1)
        cv2.circle(m, (int((x - w / 2 - 14) * k), int(y * k)), 30 * k, 255, -1) if tab else cv2.circle(m, (int((x + w / 2 - 5) * k), int(y * k)), 33 * k, 0, -1)
        m = cv2.resize(m, (1400, 1050), interpolation=cv2.INTER_AREA) / 255.; g = cv2.GaussianBlur(rng.normal(0, 1, (1050, 1400)).astype(np.float32), (0, 0), sigmaX=40, sigmaY=1.4); return lay(im, np.clip(np.float32(wd) + (g / g.std() * 4)[..., None], 0, 255), m, k=.36, d=(6, 10), f=8)
    for i, v in enumerate((7, 8, 9, 10)):
        x, y = (1050, 360)[i % 2], (175, 455)[i // 2]; g = 46 if v == 10 else 4; y += 14 if v == 10 else 0
        im = piece(im, x - 110 - g, y, 360, 220, False); im = piece(im, x + 180, y, 210, 220, True); im = flat(im, mask(strokes(v, x + 188, y, 138), 17), GRN)
        for j in range(v): im = sheet(im, x - g - 110 + 124 - 18 - 59 * (j % 5), y - 38 + 76 * (j // 5), 46, 46, (OLV, TER)[j // 5], e=22, k=.2, d=(2, 3), f=3)
    im = sheet(im, 700, 830, 1240, 330, CRM, e=26, edge=GRN); im = clay(im, mask(strokes(7, 1170, 830, 190), 40), TER, 40)
    for j in range(7): im = ball(im, 950 - 112 * j, 830, 42, (OLV, YEL)[j % 2])
    sv(im, 2)
    # ٣: ورقة الأرقام ٠ و١ و٢ بألوانها والألوان الثلاثة
    im = LIN.copy(); im = sheet(im, 700, 400, 1240, 640, WHT, e=26, edge=GRN)
    for v, x, c, t in ((0, 1110, YEL, 0), (1, 720, RED, 0), (2, 330, BLU, 0)):
        ps = strokes(v, x, 400 if v else 385, 420 if v else 520, 300 if v else 620); T = 84; m = mask(ps, T); 
        if v == 0: m = mask([np.float64([(1110, 400), (1110.1, 400)])], 170)
        im = scribble(im, m, c); e = cv2.GaussianBlur(m, (0, 0), 1) ; o = (cv2.dilate(m.astype(np.float32), np.ones((7, 7))) - cv2.erode(m.astype(np.float32), np.ones((3, 3)))).clip(0, 1); im = flat(im, cv2.GaussianBlur(o, (0, 0), .8), INK)
    for x, c in ((1110, YEL), (720, RED), (330, BLU)): im = color_pencil(im, c, x, 880, 330, -5)
    sv(im, 3)
    # ٤: أوراق تتبّع الأشكال الأربعة، والمثلّث يُتتبَّع الآن بالقلم من نقطة البداية
    im = LIN.copy(); ln = lambda *p: [np.float64([p[i], p[i + 1]]) for i in range(len(p) - 1)]
    for x, y, r in ((1030, 270, 1.5), (390, 270, -1.5), (1030, 780, -1.5), (390, 780, 1.5)): im = sheet(im, x, y, 560, 460, WHT, r, e=16)
    tri = [(390, 115), (215, 410), (565, 410), (390, 115)]; sh = [([np.float64(cs(1030, 270, 155, 155, -90, 270, 90))], (1030, 115)), (ln(*tri), tri[0]), (ln((1165, 645), (895, 645), (895, 915), (1165, 915), (1165, 645)), (1165, 645)), (ln((600, 670), (180, 670), (180, 890), (600, 890), (600, 670)), (600, 670))]
    for ps, st in sh: im = dots(im, ps, 18, 5); im = flat(im, mask([np.float64([st, (st[0] + .1, st[1])])], 30), OLV)
    im = flat(im, mask([np.float64([tri[0], tri[1]]), np.float64([tri[1], (400, 410)])], 10), GRN); im = flat(im, mask([np.float64([tri[0], (390.1, 115)])], 30), OLV); im = put_pencil(im, 400, 410, 400, 28); sv(im, 4)
    # ٥: ورقة الرول ٠–٤، والكرات والملقاط والألوان
    BS = rd(A + 'amn-maharati-lesson1.webp', (1400, 1050)).astype(np.float32); im = LIN.copy()
    def patch(im, x0, y0, x1, y1, dx, dy, ell=None):
        """ينقل الجزء بمفرشه وظلّه، وتذوب حوافّه في المفرش"""
        h, w = y1 - y0, x1 - x0; m = np.zeros((h, w), np.float32); cv2.ellipse(m, (w // 2, h // 2), (w // 2 - 24, h // 2 - 24), 0, 0, 360, 1, -1) if ell else cv2.rectangle(m, (24, 24), (w - 25, h - 25), 1, -1); m = cv2.GaussianBlur(m, (0, 0), 8)[..., None]
        a, b = BS[y0:y1, x0:x1], im[dy:dy + h, dx:dx + w].astype(np.float32); e = np.ones((h, w), bool); e[30:-30, 30:-30] = False; g = np.median(b[e], 0) / np.median(a[e], 0); im = im.copy(); im[dy:dy + h, dx:dx + w] = np.clip(b * (1 - m) + a * g * m, 0, 255); return im
    im = patch(im, 730, 0, 1215, 420, 900, 0, True); im = patch(im, 165, 100, 680, 410, 440, 60)
    for i, c in enumerate((YEL, RED, BLU)): im = color_pencil(im, c, 325, 130 + 82 * i, 250, -4)
    im = sheet(im, 700, 700, 1290, 530, CRM, e=4)
    for x in (48, 1352):
        c = np.clip(np.sin(np.linspace(.25, 2.9, 62)), 0, 1)[None, :, None] * .42 + .62; im = warp(im, np.float32(CRM) * np.repeat(c, 566, 0), rr(62, 566, 10), quad(x, 700, 62, 566), k=.36)
    for i in range(5):
        x = 1190 - i * 245; im = scribble(im, mask(strokes(i, x, 565, 175), 30 if i else 52), (YEL, RED, BLU, OLV, TER)[i])
        if i < 4: im = sheet(im, x - 122, 700, 4, 440, (206, 190, 158), e=2, k=0)
        for j in range(i):
            px, py = x + (46 - 92 * (j % 2) if i > 1 and not (i == 3 and j == 2) else 0), 765 + 100 * (j // 2); im = sheet(im, px, py, 88, 88, (190, 182, 164), e=43, k=0); im = sheet(im, px, py, 82, 82, CRM, e=40, k=0)
            if not (i == 4 and j == 3): im = ball(im, px, py, 34, (TER, SND, OLV)[j % 3])
    sv(im, 5)
    # ٦: قلعة الأشكال: مستطيلات الأبراج، ومثلّثات الأسقف، ومربّعات النوافذ، ودوائر الزينة
    im = LIN.copy(); im = sheet(im, 480, 530, 800, 960, WHT, e=14); R = lambda im, x, y, w, h, c, r=0: sheet(im, x, y, w, h, c, r, e=3, k=.24, d=(4, 6), f=5)
    G1, G2, G3 = (150, 176, 128), (96, 138, 112), (206, 150, 70); im = R(im, 480, 700, 330, 420, G1)
    for x in (225, 735): im = R(im, x, 660, 180, 500, G2); im = poly(im, [(x - 115, 410), (x + 115, 410), (x, 215)], TER)
    im = R(im, 480, 410, 190, 270, G2); im = poly(im, [(360, 275), (600, 275), (480, 80)], TER); im = R(im, 480, 820, 130, 180, G3)
    for x, y in ((480, 400), (225, 520), (225, 680), (735, 520), (735, 680)): im = R(im, x, y, 74, 74, YEL)
    for x in (365, 480, 595): im = poly(im, circ(x, 610, 30), G3)
    for k_, (x, y, r) in enumerate(((1030, 150, -8), (1210, 130, 10), (1325, 270, 24))): im = poly(im, circ(x, y, 50), (YEL, TER, OLV)[k_])
    for x, y, r, c in ((1050, 350, 12, G2), (1215, 400, -14, YEL)): im = R(im, x, y, 100, 100, c, r)
    for x, y, r, c in ((1080, 545, -10, G1), (1280, 590, 18, TER)): im = R(im, x, y, 84, 190, c, r + 70)
    for x, y, r, c in ((1040, 730, -12, TER), (1215, 760, 20, OLV)): im = poly(im, rot([(-72, 55), (72, 55), (0, -70)], x, y, r), c)
    cy_ = np.interp(np.linspace(0, 1, 74), (0, .25, .5, 1), (.8, 1.1, 1.02, .68))[:, None, None]; Q = lambda d: (1150 + d * np.cos(np.radians(-12)), 930 + d * np.sin(np.radians(-12)))   # إصبع اللاصق
    for d, w, h, c, e in ((-128, 40, 44, (250, 249, 244), 18), (-92, 46, 60, (238, 236, 228), 6), (30, 210, 74, GRN, 10), (30, 110, 74, CRM, 2), (142, 26, 66, (60, 84, 76), 8)): im = warp(im, np.float32(c) * np.repeat(cv2.resize(cy_[:, :, 0].astype(np.float32), (1, h))[:, :, None], w, 1), rr(w, h, e), quad(*Q(d), w, h, -12), k=.22 if c != CRM else 0, d=(4, 8), f=6)
    sv(im, 6)
