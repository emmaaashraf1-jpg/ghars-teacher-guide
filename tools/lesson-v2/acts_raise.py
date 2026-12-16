# -*- coding: utf-8 -*-
"""تعظيم النصّ الشرعيّ: الآيات في صور الأنشطة على حامل أو لوحة قائمة، لا مفرودة على المفرش. python -X utf8 tools/lesson-v2/acts_raise.py
الأصل من آخر نسخة قبل التعديل (BASE)، فتكرار التشغيل لا يراكم شيئًا."""
import io, os, subprocess, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'am'))
from acts_adab import *
BASE = 'f9cedfd4'
get = lambda f: np.array(Image.open(io.BytesIO(subprocess.check_output(['git', 'show', f'{BASE}:assets/lesson-v2/act/{f}.webp']))).convert('RGB'))
put = lambda im, f: Image.fromarray(im).save(f'{A}{f}.webp', quality=88, method=6)
K1 = get('kitabi-lesson1'); WOOD = K1[624:653, 212:820]   # خشب حامل اللوحة الحقيقيّ
def box(im, x0, y0, x1, y1, tex, r=8, **k):
    h, w = y1 - y0, x1 - x0; T = np.zeros(im.shape, np.float32); M = np.zeros(im.shape[:2], np.float32); T[y0:y1, x0:x1] = cv2.resize(tex, (w, h), interpolation=cv2.INTER_CUBIC)
    m = np.zeros((h * 4, w * 4), np.uint8); r *= 4; cv2.rectangle(m, (r, 0), (w * 4 - r, h * 4), 255, -1); cv2.rectangle(m, (0, r), (w * 4, h * 4 - r), 255, -1)
    for c in ((r, r), (w * 4 - r, r), (r, h * 4 - r), (w * 4 - r, h * 4 - r)): cv2.circle(m, c, r, 255, -1)
    M[y0:y1, x0:x1] = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA) / 255.; return lay(im, T, M, **k)
def rail(im, x0, y0, x1, y1):
    """حامل بطاقات خشبيّ: سطح علويّ فاتح ثمّ واجهة أغمق، وقدمان تحته"""
    for a in (x0 + 34, x1 - 94): im = box(im, a, y1 - 8, a + 60, y1 + 22, np.uint8(WOOD * .78), 5, k=.4, d=(3, 8), f=7)
    im = box(im, x0, y0, x1, y1, np.uint8(WOOD * .97), 9, k=.42, d=(3, 10), f=10); return box(im, x0 + 2, y0, x1 - 2, y0 + 13, np.uint8(np.clip(WOOD * 1.07, 0, 255)), 6, k=.3, d=(0, 3), f=3)
def card(im, x0, y0, x1, y1, tex, r=12, **k): return box(im, x0, y0, x1, y1, tex, r, **{**dict(k=.3, d=(3, 6), f=6), **k})
def poly(im, pts, g, tex):
    p = np.int32(pts); x0, y0 = np.maximum(p.min(0) - 25, 0); x1, y1 = p.max(0) + 25; x1, y1 = min(x1, 1400), min(y1, 1050)
    return clean(im, (x0, y0, x1, y1), lambda h, q: cv2.fillPoly(np.zeros(h.shape[:2], np.uint8), [p - (x0, y0)], 1) > 0, g, tex)
if __name__ == '__main__':
    # العائلة ١: الآيتان على اللوحة تحت عنوانيهما، ولا بطاقة آية على المفرش
    im = K1.copy()
    for q in ([(88, 852), (332, 856), (322, 968), (60, 962)], [(352, 854), (600, 858), (602, 972), (340, 966)]): im = poly(im, q, 9, (880, 700, 950, 1000))
    put(im, 'kitabi-lesson1')
    # العائلة ٤: أربع بطاقات آيات قائمة في حامل خشبيّ، وأمام كلّ آية بطاقة معناها
    k4 = get('kitabi-lesson4'); im = poly(k4, [(215, 488), (1272, 488), (1300, 965), (200, 965)], 9, (620, 682, 775, 742))
    G, B = k4[520:570, 800:1060], k4[520:570, 320:560]
    for i in range(4):
        x = 1025 - i * 262; im = card(im, x, 508, x + 246, 712, cv2.GaussianBlur(np.uint8(cv2.resize(G, (246, 204))), (0, 0), 1), 14); im = card(im, x + 8, 826, x + 238, 938, np.uint8(cv2.resize(B, (230, 112))), 12)
    im = rail(im, 212, 690, 1298, 752)
    for i in range(4):
        for y in range(784, 822, 13): cv2.circle(im, (1148 - i * 262, y), 3, (88, 110, 66), -1, cv2.LINE_AA)
    put(im, 'kitabi-lesson4')
    # العائلة، لساني ٥: بطاقة الآية قائمة في حاملها
    l5 = get('lisani-lesson5'); c = l5[140:590, 225:590].copy(); hs = np.zeros((1050, 1400), np.uint8); cv2.fillPoly(hs, [np.int32([(236, 588), (240, 290), (262, 235), (320, 195), (412, 152), (500, 195), (556, 235), (578, 290), (580, 588)])], 255, cv2.LINE_AA)
    T = np.zeros(l5.shape, np.float32); M = np.zeros((1050, 1400), np.float32); T[85:535, 225:590] = c; M[85:535, 225:590] = hs[140:590, 225:590] / 255.
    im = lay(l5, T, M, k=.4, d=(6, 8), f=9); im = rail(im, 212, 512, 598, 584); put(im, 'lisani-lesson5')
    # المسكن ١: بطاقات الآيات الأربع قائمة في حامل خشبيّ
    put(rail(get('mk-kitabi-lesson1'), 122, 678, 1392, 742), 'mk-kitabi-lesson1')
    # المسكن ٣: لوحة ترتيب الآيات قائمة على حاملها
    m3 = get('mk-kitabi-lesson3'); t = cv2.warpPerspective(m3, cv2.getPerspectiveTransform(np.float32([(76, 606), (912, 606), (922, 884), (34, 884)]), np.float32([(0, 0), (880, 0), (880, 330), (0, 330)])), (880, 330), flags=cv2.INTER_CUBIC)
    im = card(m3, 42, 530, 922, 860, t, 16, k=.4, d=(5, 8), f=10); put(rail(im, 26, 842, 938, 906), 'mk-kitabi-lesson3')
