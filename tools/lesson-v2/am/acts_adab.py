# -*- coding: utf-8 -*-
"""صور أنشطة «أدب واقتداء» في «أنا مخلوق» مطابقةً لأدوات كلّ نشاط. python -X utf8 tools/lesson-v2/am/acts_adab.py
من صور الموقع نفسها: قصاصات ملوّنة بدل المقصّ، والسهم على الفردة اليمنى، وبطاقة الدعاء."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from acts_ohb import *
src = lambda n: rd(f'assets/cards/am-adab-lesson{n}-actful.jpg', (1400, 1050))
sv = lambda im, n: Image.fromarray(im).save(f'{A}am-adab-lesson{n}.webp', quality=88, method=6)
def clean(im, box, hit, g, tex):
    """يمحو ما يطابق اللون داخل المستطيل ويعيد نسيج القماش"""
    x0, y0, x1, y1 = box; p = im[y0:y1, x0:x1].copy(); m = cv2.dilate(np.uint8(hit(cv2.cvtColor(p, cv2.COLOR_RGB2HSV), p)) * 255, np.ones((g, g), np.uint8)); q = cv2.GaussianBlur(cv2.inpaint(p, m, 9, cv2.INPAINT_TELEA), (0, 0), 3)
    a, b, c, d = tex; t = im[b:d, a:c].astype(np.float32); t = t - cv2.GaussianBlur(t, (0, 0), 6); h, w = p.shape[:2]; t = np.pad(t, ((0, max(0, h - len(t))), (0, max(0, w - t.shape[1])), (0, 0)), 'symmetric')[:h, :w]; q = np.clip(q + t, 0, 255); k = cv2.GaussianBlur(m / 255., (0, 0), 2)[..., None]; im = im.copy(); im[y0:y1, x0:x1] = p * (1 - k) + q * k; return im
def big(m):
    """أكبر قطعة متّصلة وحدها (السهم دون حلقة الحذاء)"""
    _, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(np.uint8(m), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))); return l == 1 + st[1:, 4].argmax()
if __name__ == '__main__':
    im = clean(src(1), (505, 775, 925, 1040), lambda h, p: cv2.fillPoly(np.zeros(h.shape[:2], np.uint8), [np.int32([(522, 812), (700, 832), (795, 788), (908, 800), (912, 885), (850, 905), (893, 930), (893, 985), (838, 1010), (775, 998), (690, 905), (528, 866)]) - (505, 775)], 1) > 0, 11, (985, 870, 1120, 925)); im = cv2.seamlessClone(np.ascontiguousarray(im[920:1025, 915:1065]), im, np.full((105, 150), 255, np.uint8), (830, 990), cv2.NORMAL_CLONE)  # حافّة المفرش
    r_ = np.random.default_rng(12)
    C = ((196, 112, 78), (122, 146, 96), (236, 190, 66), (74, 122, 150), (206, 150, 130), (70, 112, 92))
    for i, (x, y) in enumerate(((575, 850), (665, 840), (755, 862), (845, 850), (610, 925), (705, 935), (800, 930), (880, 915), (535, 915), (655, 890), (760, 900), (842, 890))):
        n = int(r_.integers(3, 6)); t = np.sort(r_.uniform(0, 2 * np.pi, 1)[0] + np.arange(n) * 2 * np.pi / n + r_.uniform(-.28, .28, n)); pt = np.stack([x + 42 * np.cos(t), y + 32 * np.sin(t)], 1); m = np.zeros((1050, 1400), np.uint8); cv2.fillPoly(m, [np.int32(pt * 16)], 255, cv2.LINE_AA, 4)
        im = lay(im, np.float32(paper(1400, 1050, C[i % 6])), m / 255., k=.36, d=(3, 6), f=4)
    sv(im, 1)
    # ٢: تُدار فردتا الحذاء لتكون مقدّمتهما للأمام كما يلبسهما الطفل، والسهم على اليمنى
    s0 = src(2); gold = lambda h, p: big((h[..., 0] > 12) & (h[..., 0] < 32) & (h[..., 1] > 95)); bx = (195, 320, 499, 482); im = clean(s0, (195, 320, 497, 486), gold, 9, (560, 330, 740, 420))
    p = cv2.cvtColor(s0[bx[1]:bx[3], bx[0]:bx[2]], cv2.COLOR_RGB2HSV); am = cv2.GaussianBlur(np.float32(cv2.morphologyEx(np.uint8(gold(p, None)), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))), (0, 0), .8); ap = s0[bx[1]:bx[3], bx[0]:bx[2]]
    x0, y0, x1, y1 = 128, 430, 738, 984; im = cv2.seamlessClone(np.ascontiguousarray(im[y0:y1, x0:x1][::-1, ::-1]), im, np.full((y1 - y0, x1 - x0), 255, np.uint8), ((x0 + x1) // 2, (y0 + y1) // 2), cv2.NORMAL_CLONE)
    T = np.zeros((1050, 1400, 3), np.float32); M = np.zeros((1050, 1400), np.float32); dx, dy = 62, -20; T[bx[1] + dy:bx[3] + dy, bx[0] + dx:bx[2] + dx] = ap; M[bx[1] + dy:bx[3] + dy, bx[0] + dx:bx[2] + dx] = am; im = lay(im, T, M, k=.25, d=(3, 5), f=4); sv(im, 2)
    # ٣: بطاقة الدعاء معلّقة عاليًا على الحاجز، لا على الأرض ولا بجانب الحذاء (تعظيم النصّ الشرعيّ)
    im = clean(src(3), (800, 775, 1175, 965), lambda h, p: cv2.fillPoly(np.zeros(h.shape[:2], np.uint8), [np.int32([(808, 822), (1076, 788), (1170, 910), (880, 960)]) - (800, 775)], 1) > 0, 9, (430, 975, 590, 1030))
    R = lambda e: np.float32([(1192 + e, 122 + e), (1394 - e, 116 + e), (1394 - e, 288 - e), (1192 + e, 290 - e)])
    im = warp(im, paper(720, 600, (178, 128, 78)), rr(720, 600, 16), R(0)); im = warp(im, paper(720, 600, CRM), rr(720, 600, 8), R(9), k=.15); sv(im, 3)
