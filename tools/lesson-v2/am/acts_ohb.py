# -*- coding: utf-8 -*-
"""صور أنشطة «أحبّك ربّي» في «أنا مخلوق» مطابقةً لنصّ كلّ نشاط. python -X utf8 tools/lesson-v2/am/acts_ohb.py
تُركَّب من صور الموقع المعتمدة ومكتبة الوحدة. الكلمات تُكتب فوق الصورة في unit.py."""
import cv2, numpy as np
from PIL import Image
A = 'assets/lesson-v2/act/'; W_ = 'units-art/ws-am/'; L_ = 'units-art/makhluq-activities/'
rd = lambda f, s=None: np.array((lambda p: p.resize(s, Image.LANCZOS) if s else p)(Image.open(f).convert('RGB')))
out = lambda im, n: Image.fromarray(im).save(f'{A}am-ohb-lesson{n}.webp', quality=88, method=6)
WHT, CRM, GRN = (250, 248, 243), (247, 242, 232), (46, 104, 84)
def lay(im, top, m, k=.3, d=(10, 14), f=12):
    """يضع جزءًا فوق الصورة بظلّه"""
    m = np.clip(m.astype(np.float32), 0, 1)
    if k:
        s = cv2.GaussianBlur(np.float32(cv2.warpAffine(m, np.float32([[1, 0, d[0]], [0, 1, d[1]]]), (im.shape[1], im.shape[0]))), (0, 0), f)[..., None]; im = im * (1 - k * s)
    return np.clip(im * (1 - m[..., None]) + top * m[..., None], 0, 255).astype(np.uint8)
def quad(cx, cy, w, h, r=0):
    a = np.radians(r); c, s = np.cos(a), np.sin(a); return np.float32([(cx + x * c - y * s, cy + x * s + y * c) for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))])
def rr(w, h, r):
    k = 4; m = np.zeros((h * k, w * k), np.uint8); r *= k; cv2.rectangle(m, (r, 0), (w * k - r - 1, h * k - 1), 255, -1); cv2.rectangle(m, (0, r), (w * k - 1, h * k - r - 1), 255, -1)
    for x in (r, w * k - r - 1):
        for y in (r, h * k - r - 1): cv2.circle(m, (x, y), r, 255, -1)
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA) / 255.
def warp(im, pic, m, q, **k):
    h, w = pic.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(q)); sz = (im.shape[1], im.shape[0])
    return lay(im, cv2.warpPerspective(pic, M, sz, flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32), cv2.warpPerspective(np.float32(m), M, sz, flags=cv2.INTER_LINEAR), **k)
rng = np.random.default_rng(3)
def paper(w, h, col): return np.clip(np.float32(col) + cv2.GaussianBlur(rng.normal(0, 5, (h, w, 1)), (0, 0), .8)[..., None] + np.linspace(3, -5, h)[:, None, None], 0, 255)
def sheet(im, cx, cy, w, h, col, r=0, e=14, edge=None, **k):
    p = paper(w, h, col)
    if edge:
        i = 12; a = np.zeros((h, w), np.float32); a[i:h - i, i:w - i] = rr(w - 2 * i, h - 2 * i, min(max(e - 6, 4), min(w, h) // 2 - i - 1)); b = np.zeros((h, w), np.float32); b[i + 4:h - i - 4, i + 4:w - i - 4] = rr(w - 2 * i - 8, h - 2 * i - 8, min(max(e - 9, 3), min(w, h) // 2 - i - 5)); g = (a - b).clip(0)[..., None]; p = p * (1 - g) + np.float32(edge) * g
    return warp(im, p, rr(w, h, e), quad(cx, cy, w, h, r), **k)
def crop(f, box):
    p = Image.open(f).convert('RGB'); W, H = p.size; return p.crop([int(a * b) for a, b in zip(box, (W, H, W, H))])
def pic(im, fn, box, cx, cy, w, h, r=0, b=14, e=12, **k):
    """صورة مطبوعة بإطار أبيض، تُقصّ بنسبة الإطار بلا مطّ"""
    p = crop(fn, box); q = (w - 2 * b) / (h - 2 * b); W, H = p.size
    p = p.crop((int((W - H * q) / 2), 0, int((W + H * q) / 2), H)) if W / H > q else p.crop((0, int((H - W / q) / 2), W, int((H + W / q) / 2)))
    s = paper(w, h, WHT); i = np.asarray(p.resize((w - 2 * b, h - 2 * b), Image.LANCZOS), np.float32); m = rr(w - 2 * b, h - 2 * b, 5)[..., None]; s[b:h - b, b:w - b] = s[b:h - b, b:w - b] * (1 - m) + i * m
    return warp(im, s, rr(w, h, e), quad(cx, cy, w, h, r), **k)
def cut(f, rect=None, thr=14, size=None):
    """يفصل الشيء عن خلفيّته"""
    a = rd(f, size); H, W = a.shape[:2]; m = np.zeros((H, W), np.uint8); x0, y0, x1, y1 = rect or (int(W * .02), int(H * .02), int(W * .98), int(H * .98))
    cv2.grabCut(a[..., ::-1].copy(), m, (x0, y0, x1 - x0, y1 - y0), np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT); m = np.uint8((m == 1) | (m == 3)) * 255
    n, l, s, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(l == 1 + s[1:, 4].argmax()) * 255; m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)), (0, 0), 1) / 255.
    ys, xs = np.where(m > .5); y0, y1, x0, x1 = ys.min() - 3, ys.max() + 3, xs.min() - 3, xs.max() + 3; y0, x0 = max(y0, 0), max(x0, 0); return a[y0:y1, x0:x1], m[y0:y1, x0:x1]
def obj(im, o, cx, cy, w, r=0, **k): p, m = o; return warp(im, p, m, quad(cx, cy, w, w * p.shape[0] / p.shape[1], r), **k)
# المفرش خاليًا: من نسيج الصورة المعتمدة نفسها، ومعه غصن الزيتون
B4 = rd(A + 'amn-adab-lesson2.webp', (1400, 1050)); h = B4.astype(np.float32); lo = cv2.GaussianBlur(h, (0, 0), 12); hi = h - lo; P = 96; w_ = np.hanning(P + 2)[1:-1]; w_ = np.sqrt(np.outer(w_, w_))[..., None].astype(np.float32)
tx, kk = np.zeros_like(h), np.zeros(h.shape[:2] + (1,), np.float32)
for y in range(-P // 2, 1050, P // 2):
    for x in range(-P // 2, 1400, P // 2):
        u, v = int(rng.integers(1190, 1400 - P)), int(rng.integers(30, 1020 - P)); a, b, c, d = max(y, 0), min(y + P, 1050), max(x, 0), min(x + P, 1400)
        tx[a:b, c:d] += (hi[v:v + P, u:u + P] * w_)[a - y:b - y, c - x:d - x]; kk[a:b, c:d] += (w_ * w_)[a - y:b - y, c - x:d - x]
tx /= np.sqrt(np.maximum(kk, .15)); pts = [(1300, 100), (1300, 500), (1300, 950), (90, 400), (90, 700), (90, 1000), (650, 500), (1100, 950), (250, 640)]
C_ = np.linalg.lstsq(np.array([[1, x / 1400, y / 1050] for x, y in pts]), np.array([np.median(B4[y - 20:y + 20, x - 20:x + 20].reshape(-1, 3), 0) for x, y in pts]), rcond=None)[0]
yy, xx = np.mgrid[:1050, :1400]; LIN = np.stack([np.ones_like(xx), xx / 1400, yy / 1050], -1) @ C_ + tx
ol = np.zeros((1050, 1400), np.float32); cv2.fillPoly(ol, [np.int32([(0, 0), (215, 0), (215, 215), (0, 215)])], 1); ol = cv2.GaussianBlur(ol, (0, 0), 8)[..., None]; LIN = np.clip(LIN * (1 - ol) + B4 * ol, 0, 255).astype(np.uint8)
# الجدار والطاولة خاليين
SC = rd(A + 'base/screen.webp', (1400, 1050)).astype(np.float32); ty = 693
CL = [(22, np.median(SC[:, 8:40], 1)), (988, np.median(SC[:, 975:1003], 1)), (1375, np.median(SC[:, 1352:1396], 1))]; CL[0][1][:330] = np.median(SC[:330, 268:320], 1)
for _, c in CL: c[:ty - 6] = cv2.GaussianBlur(c[:ty - 6, None], (1, 81), 0)[:, 0]; c[ty + 6:840] = cv2.GaussianBlur(c[ty + 6:840, None], (1, 31), 0)[:, 0]
X0 = np.arange(1400); WAL = np.stack([np.stack([np.interp(X0, [k for k, _ in CL], [c[y, j] for _, c in CL]) for j in range(3)], -1) for y in range(1050)]); hi = SC[846:926] - cv2.GaussianBlur(SC[846:926], (0, 0), 8); tl = np.concatenate([hi[::-1], hi])
WAL[ty + 3:835] += tl[-(835 - ty - 3):] * np.linspace(.4, 1, 835 - ty - 3)[:, None, None]; WAL[:ty] += rng.normal(0, 1.2, (ty, 1400, 1)); k_ = np.clip((np.arange(1050) - 828) / 14, 0, 1)[:, None, None]; WAL = WAL * (1 - k_) + SC * k_
k_ = np.clip((262 + 30 - X0) / 30, 0, 1)[None, :, None] * np.clip((330 - np.arange(1050)) / 40, 0, 1)[:, None, None]; WAL = np.clip(WAL * (1 - k_) + SC * k_, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    # ١: آلة تصوير من الورق، تخرج منها صورة الأذن، وحولها العين واليد، والسمّاعة
    im = LIN.copy(); hp = cut(L_ + 'sawt-amwaj.jpg', (170, 250, 720, 680), size=(1400, 1050))
    im = pic(im, L_ + 'sura-udhun.jpg', (.18, .05, 1, .95), 800, 735, 330, 400, 0)
    im = sheet(im, 905, 170, 190, 90, GRN, e=20); im = sheet(im, 640, 180, 110, 60, (190, 92, 62), e=14)
    im = sheet(im, 800, 390, 640, 400, (92, 140, 110), e=46); im = sheet(im, 800, 570, 440, 26, (34, 62, 52), e=13, k=0)
    for r_, c_ in ((142, WHT), (122, (52, 78, 72)), (84, (30, 50, 52)), (46, (58, 92, 100))): im = sheet(im, 800, 375, 2 * r_, 2 * r_, c_, e=r_ - 1, k=.25 if r_ > 130 else .12, d=(3, 5), f=6)
    im = sheet(im, 772, 345, 34, 34, (214, 228, 226), e=16, k=0); im = sheet(im, 1030, 255, 92, 54, (238, 222, 180), e=12, k=.2, d=(3, 4), f=5)
    im = pic(im, L_ + 'sura-ayn.jpg', (.03, .08, .5, .98), 1185, 800, 350, 270, 6); im = pic(im, L_ + 'aada-aljism.jpg', (.06, .1, .33, .51), 440, 800, 280, 290, -7)
    im = obj(im, hp, 225, 470, 360, -8, k=.35); out(im, 1)
    # ٢: مسرح الفلّين، وصور المخلوقات على أعواد تظهر من خلفه
    im = WAL.copy(); sy = 868
    def stick(im, f, box, cx, cy, r=0):
        a = np.radians(r); x, y = cx - 250 * np.sin(a), cy + 250 * np.cos(a); p = paper(34, 330, (222, 186, 138)); im = warp(im, p, rr(34, 330, 16), quad(x, y, 34, 330, r), k=.2, d=(6, 6), f=6); return pic(im, f, box, cx, cy, 212, 212, r, b=11, e=24, k=.25, d=(6, 8), f=8)
    im = sheet(im, 730, (110 + sy) // 2, 1010, sy - 110, (238, 232, 220), e=18, k=.35, d=(14, 10), f=18); im = sheet(im, 730, 390, 890, 420, (196, 206, 198), e=14, k=0)
    g = np.zeros((1050, 1400), np.float32); cv2.rectangle(g, (285, 180), (1175, 600), 1, -1); s_ = np.ones_like(g); cv2.rectangle(s_, (305, 205), (1190, 620), 0, -1); im = np.clip(im * (1 - .3 * (cv2.GaussianBlur(s_, (0, 0), 14) * g)[..., None]), 0, 255).astype(np.uint8)
    for f_, b_, cx, cy, r_ in ((W_ + 'shams.jpg', (.2, .1, .8, .9), 1058, 395, 3), (W_ + 'sahaba.jpg', (0, .1, 1, .95), 838, 378, -3), (W_ + 'bahr.jpg', (.1, .1, .9, 1), 618, 400, 3), (W_ + 'bathra.jpg', (.1, .05, .9, .95), 402, 385, -3)): im = stick(im, f_, b_, cx, cy, r_)
    f0 = sy - 590; im = sheet(im, 730, 590 + f0 // 2, 1010, f0, (238, 232, 220), e=14, k=.22, d=(0, -5), f=8)
    for i in range(11): im = warp(im, paper(94, 74, GRN if i % 2 == 0 else (226, 190, 120)), (lambda m: (cv2.fillPoly(m, [np.int32([(0, 0), (94, 0), (94, 22), (47, 74), (0, 22)])], 1, cv2.LINE_AA), m)[1])(np.zeros((74, 94), np.float32)), quad(258 + i * 94.4, 148, 94, 74), k=.2, d=(2, 4), f=4)
    out(im, 2)
    # ٣: أوراق ملوّنة وعلى كلّ ورقة صورة نعمة
    im = LIN.copy(); N = [(W_ + 'bayt.jpg', (.05, .1, .95, .95), (126, 166, 132)), (W_ + 'fawakih.jpg', (0, .02, 1, 1), (232, 186, 96)), (W_ + 'thawb.jpg', (.02, .02, .98, 1), (126, 164, 184)), (W_ + 'haqiba.jpg', (.02, .0, .98, 1), (214, 132, 104)), (W_ + 'sareer.jpg', (0, 0, 1, 1), (226, 200, 160)), (W_ + 'asal.jpg', (0, 0, 1, 1), (92, 140, 136))]
    for i, (f, b_, c_) in enumerate(N):
        cx, cy, r_ = 1130 - (i % 3) * 385, 325 + (i // 3) * 450, (3, -2, 4, -3, 2, -4)[i]; im = sheet(im, cx, cy, 335, 395, c_, r_, e=8); a = np.radians(r_); im = pic(im, f, b_, cx + 28 * np.sin(a), cy - 28 * np.cos(a), 285, 265, r_, b=12, e=8, k=.18, d=(3, 5), f=6)
    out(im, 3)
    # ٥: كرسيّ المعلّم، وعلى الطاولة بطاقتا الاسمين وقطع البزل
    im = rd(L_ + 'jidhaa-shajara.jpg', (1400, 1050)); g = im.astype(np.float32); st = np.zeros((1050, 1400, 3), np.float32); st[:] = np.median(g[440:470, 700:715].reshape(-1, 3), 0)
    fl0, fl1 = np.median(g[640:670, 745:765].reshape(-1, 3), 0), np.median(g[985:1010, 440:520].reshape(-1, 3), 0); r_ = np.clip((np.arange(1050) - 575) / 420, 0, 1)[:, None, None]; st = np.where(np.arange(1050)[:, None, None] > 575, fl0 * (1 - r_) + fl1 * r_, st); sh = np.median(g[385:398, 470:488].reshape(-1, 3), 0); st[:560, :492] = sh; st = cv2.GaussianBlur(np.float32(st), (0, 0), 4)
    m = np.zeros((1050, 1400), np.float32); cv2.fillPoly(m, [np.int32([(400, 402), (506, 402), (514, 470), (522, 560), (530, 640), (548, 712), (536, 800), (516, 905), (400, 930)])], 1); im = lay(im, st + rng.normal(0, 1.5, (1050, 1400, 1)), cv2.GaussianBlur(m, (0, 0), 1.5), k=0)
    JG = np.zeros((420, 560), np.uint8); cv2.rectangle(JG, (60, 60), (480, 360), 255, -1); cv2.circle(JG, (500, 210), 46, 255, -1); cv2.circle(JG, (270, 345), 46, 0, -1); cv2.circle(JG, (270, 38), 44, 255, -1); JG = cv2.GaussianBlur(JG, (0, 0), 2) / 255.
    def jig(im, cx, cy, w, h, c, s=0, r=0): q = quad(cx, cy, w, h, r); q[:2] += (s, 0); im = warp(im, paper(560, 420, np.float32(c) * .72), JG, q + (0, 6), k=.3, d=(6, 6), f=5); return warp(im, paper(560, 420, c), JG, q, k=0)
    for q in ([(888, 350), (1142, 338), (1152, 510), (890, 520)], [(1140, 345), (1392, 352), (1398, 528), (1142, 512)]): im = warp(im, sheet(np.full((340, 500, 3), 247, np.uint8), 250, 170, 500, 340, CRM, e=26, edge=GRN, k=0), rr(500, 340, 26), q, k=.3, d=(8, 8), f=8)
    im = jig(im, 800, 476, 108, 44, (126, 166, 132), 8, 4); im = jig(im, 1245, 546, 112, 40, (232, 186, 96), 8, 8); im = jig(im, 1100, 544, 112, 42, (92, 140, 136), -4, -4)
    im = warp(im, paper(260, 180, CRM), rr(260, 180, 16), [(538, 520), (666, 500), (674, 590), (546, 614)], k=.2, d=(3, 4), f=4); out(cv2.resize(im[322:1022, 467:1400], (1400, 1050), interpolation=cv2.INTER_CUBIC), 5)
    # ٦: أقلام الأمثلة، وعن يمين كلّ قلم صورته
    im = LIN.copy(); q, qm = cut(W_ + 'qalam.jpg'); _s = cv2.cvtColor(q, cv2.COLOR_RGB2HSV); qm = qm * cv2.GaussianBlur(np.float32(cv2.morphologyEx(np.uint8((_s[..., 1] > 62) | (_s[..., 2] < 105)), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))), (0, 0), .8); a = np.degrees(np.arctan2(q.shape[0] * .9, q.shape[1] * .95)); M = cv2.getRotationMatrix2D((q.shape[1] / 2, q.shape[0] / 2), -a, 1); M[:, 2] += (200, 100); sz = (q.shape[1] + 400, q.shape[0] + 200)
    qh = cv2.warpAffine(q, M, sz, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); mh = cv2.warpAffine(np.float32(qm), M, sz); ys, xs = np.where(mh > .5); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min() - 2, ys.max() + 3; qh, mh = qh[y0:y1, x0:x1], mh[y0:y1, x0:x1]; K = 1.06; H_ = int((y1 - y0) * K); n = qh.shape[1]; a_, b_ = int(n * .135), int(n * .875); ws = (int(a_ * K), 500, int((n - b_) * K))
    J = lambda z: np.concatenate([cv2.resize(p, (w, H_), interpolation=cv2.INTER_CUBIC) for p, w in zip((z[:, :a_], z[:, a_:b_], z[:, b_:]), ws)], 1); PN, PM = J(qh), np.clip(J(mh), 0, 1); hsv = cv2.cvtColor(PN, cv2.COLOR_RGB2HSV).astype(np.float32); bd = np.zeros(PN.shape[:2], np.float32); bd[:, ws[0] - 26:ws[0] + 500] = 1; bd *= (hsv[..., 1] > 150) & (hsv[..., 0] > 15); bd = cv2.GaussianBlur(bd, (0, 0), .8)[..., None]
    for cy, hue, sat, f_, bx in ((365, 22, .62, 'dawaa.jpg', (0, .02, 1, .98)), (615, 52, .3, 'raghif.jpg', (.05, 0, .95, 1)), (865, 8, .5, 'kitab.jpg', (0, 0, 1, 1))):
        c = hsv.copy(); c[..., 0] = hue; c[..., 1] *= sat; c[..., 2] = np.clip(c[..., 2] * (.86 if hue == 52 else 1.02), 0, 255); p = cv2.cvtColor(np.uint8(c), cv2.COLOR_HSV2RGB) * bd + PN * (1 - bd); im = warp(im, p, PM, quad(512, cy, p.shape[1], H_, 0), k=.32, d=(8, 14), f=9); im = pic(im, W_ + f_, bx, 1165, cy, 310, 225, (2, -2, 2)[(cy - 365) // 250], k=.3)
    im = sheet(im, 815, 135, 250, 140, CRM, 2, e=20, edge=GRN); im = sheet(im, 1125, 135, 250, 140, CRM, -2, e=20, edge=GRN); out(im, 6)
    # ٧: العجلة، والأسئلة في دوائر عليها وبجانبها
    im = rd(A + 'am-a1.webp', (1400, 1050)); g = im.astype(np.float32); hi = g - cv2.GaussianBlur(g, (0, 0), 9); P = 48; w_ = np.hanning(P + 2)[1:-1]; w_ = np.sqrt(np.outer(w_, w_))[..., None].astype(np.float32); tx = np.zeros_like(g); kk = np.zeros(g.shape[:2] + (1,), np.float32)
    for y in range(400, 1000 - P, P // 2):
        for x in range(850, 1400 - P, P // 2): a, b, c, d = ((905, 860, 1010, 985), (1180, 420, 1290, 560))[rng.integers(0, 2)]; u, v = int(rng.integers(a, c - P + 1)), int(rng.integers(b, d - P + 1)); tx[y:y + P, x:x + P] += hi[v:v + P, u:u + P] * w_; kk[y:y + P, x:x + P] += w_ * w_
    tx /= np.sqrt(np.maximum(kk, .2)); pt = [(1200, 470), (1255, 520), (920, 820), (950, 900), (1060, 930), (885, 860)]; C_ = np.linalg.lstsq(np.array([[1, x / 1400, y / 1050] for x, y in pt]), np.array([np.median(g[y - 10:y + 10, x - 10:x + 10].reshape(-1, 3), 0) for x, y in pt]), rcond=None)[0]
    m = np.zeros((1050, 1400), np.float32); cv2.fillPoly(m, [np.int32([(890, 490), (1030, 464), (1180, 485), (1245, 545), (1305, 600), (1340, 700), (1165, 915), (1000, 820), (955, 770)])], 1); im = lay(im, np.stack([np.ones_like(xx), xx / 1400, yy / 1050], -1) @ C_ + tx, cv2.GaussianBlur(m, (0, 0), 4), k=0)
    dsc = lambda im, cx, cy, D, **k: sheet(im, cx, cy, D, D, WHT, e=D // 2 - 1, edge=(196, 168, 122), **k)
    for x, y in ((330, 330), (670, 330), (330, 690), (670, 690)): im = dsc(im, x, y, 218, k=.22, d=(4, 6), f=6)
    im = dsc(im, 1170, 610, 226); im = dsc(im, 1130, 665, 226); im = dsc(im, 1060, 650, 250); out(im, 7)
    # ٨: مزهريّة فيها ثلاث ورود كُتبت عليها الثمرات، وأمامها مكبّر الصوت وبطاقتا الاسمين
    im = WAL.copy(); sy = 885; fz, fm = cut(W_ + 'zahra.jpg'); print('flower', fz.shape); V = (560, sy)
    im = lay(im, np.zeros_like(im, np.float32), np.zeros(im.shape[:2], np.float32), k=0); hh = int(fz.shape[0] * .525); hd, hm = fz[:hh], fm[:hh]; hv = cv2.cvtColor(hd, cv2.COLOR_RGB2HSV).astype(np.float32)
    y_ = np.linspace(0, 1, 60); wd = 92 + 78 * np.sin(np.pi * np.clip(y_ * 1.02 + .02, 0, 1)) ** 1.3 - 18 * y_; Yv = 610 + y_ * (sy + 30 - 610); pl = np.concatenate([np.stack([V[0] - wd, Yv], 1), np.stack([V[0] + wd, Yv], 1)[::-1]]); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(pl)], 255, cv2.LINE_AA); cv2.ellipse(m, (V[0], sy + 28), (int(wd[-1]), 16), 0, 0, 360, 255, -1, cv2.LINE_AA)
    sd = np.zeros(im.shape[:2], np.float32); cv2.ellipse(sd, (V[0] + 60, sy + 34), (190, 26), 0, 0, 360, 1, -1); im = np.clip(im * (1 - .34 * cv2.GaussianBlur(sd, (0, 0), 16)[..., None]), 0, 255).astype(np.uint8); u = (xx - V[0]) / 170.; lt = 1.06 - .34 * np.clip(u + .25, 0, 2) ** 1.6 - .14 * np.clip(-u - .45, 0, 2); im = lay(im, np.float32((226, 216, 198)) * lt[..., None] + rng.normal(0, 1.5, (1050, 1400, 1)), m / 255., k=.2, d=(12, 4), f=14)
    for e_, c_ in (((93, 20), (212, 200, 180)), ((80, 14), (112, 98, 80))): m = np.zeros(im.shape[:2], np.uint8); cv2.ellipse(m, (V[0], 610), e_, 0, 0, 360, 255, -1, cv2.LINE_AA); im = lay(im, np.full(im.shape, c_, np.float32), m / 255., k=0)
    for (cx, cy), hu, sa in zip(((225, 365), (560, 245), (895, 365)), (14, 165, 22), (.62, .55, .72)):
        t_ = np.linspace(0, 1, 60); bx_, by_ = V[0] + (cx - V[0]) * .14, 612; X_ = (1 - t_) ** 2 * cx + 2 * t_ * (1 - t_) * (cx * .45 + V[0] * .55) + t_ ** 2 * bx_; Y_ = (1 - t_) ** 2 * cy + 2 * t_ * (1 - t_) * 520 + t_ ** 2 * by_; m = np.zeros(im.shape[:2], np.uint8); cv2.polylines(m, [np.int32(np.stack([X_, Y_], 1))], False, 255, 15, cv2.LINE_AA); m2 = np.zeros_like(m); cv2.polylines(m2, [np.int32(np.stack([X_ - 3, Y_], 1))], False, 255, 5, cv2.LINE_AA)
        im = lay(im, np.full(im.shape, (88, 132, 70), np.float32), m / 255., k=.15, d=(10, 8), f=8); im = lay(im, np.full(im.shape, (126, 168, 98), np.float32), cv2.GaussianBlur(m2, (0, 0), 1.5) / 255. * .8, k=0)
        c = hv.copy(); pk = (c[..., 0] > 140) & (c[..., 1] > 60); pk = cv2.GaussianBlur(np.float32(pk), (0, 0), 1)[..., None]; c[..., 0] = hu; c[..., 1] *= sa; c[..., 2] = np.clip(c[..., 2] * 1.05, 0, 255); p = cv2.cvtColor(np.uint8(c), cv2.COLOR_HSV2RGB) * pk + hd * (1 - pk); im = obj(im, (p, hm), cx, cy, 400, k=.22, d=(12, 12), f=14); im = sheet(im, cx, cy, 236, 236, CRM, e=117, k=.2, d=(2, 4), f=6)
    for cx in (1010, 1250): im = sheet(im, cx, sy - 138, 216, 150, CRM, e=18, edge=GRN, k=.3, d=(10, 10), f=9)
    MC = np.zeros((150, 470, 3), np.float32); mm = np.zeros((150, 470), np.float32); cv2.fillPoly(mm, [np.int32([(110, 38), (450, 54), (462, 75), (450, 96), (110, 112)])], 1, cv2.LINE_AA); v_ = np.abs(np.arange(150) - 68)[:, None] / 60.; MC[:] = (np.float32((70, 78, 76)) * (1.5 - v_[..., None])); hb = np.zeros_like(mm); cv2.circle(hb, (76, 75), 62, 1, -1, cv2.LINE_AA); yy_, xx_ = np.mgrid[:150, :470]; d_ = np.hypot(xx_ - 58, yy_ - 52) / 90; gr = np.float32((178, 182, 180)) * (1.18 - .6 * d_[..., None]); gr *= np.where(((xx_ + yy_) % 9 < 2) | ((xx_ - yy_) % 9 < 2), .74, 1)[..., None]; MC = MC * (1 - hb[..., None]) + gr * hb[..., None]; cv2.rectangle(MC, (122, 36), (142, 116), (196, 160, 92), -1); im = warp(im, np.clip(MC, 0, 255), np.maximum(mm, hb), quad(1120, sy + 12, 340, 108, -4), k=.36, d=(8, 14), f=9); out(im, 8)
