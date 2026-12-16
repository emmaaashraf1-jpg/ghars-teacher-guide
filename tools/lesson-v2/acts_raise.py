# -*- coding: utf-8 -*-
"""تعظيم النصّ الشرعيّ: الآيات في صور الأنشطة على حامل أو لوحة قائمة، لا مفرودة على المفرش. python -X utf8 tools/lesson-v2/acts_raise.py
الأصل من آخر نسخة قبل التعديل (BASE)، فتكرار التشغيل لا يراكم شيئًا."""
import io, os, subprocess, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'am'))
from acts_adab import *
BASE = 'f9cedfd4'
get = lambda f, b=BASE: np.array(Image.open(io.BytesIO(subprocess.check_output(['git', 'show', f'{b}:assets/lesson-v2/act/{f}.webp']))).convert('RGB'))
put = lambda im, f: Image.fromarray(im).save(f'{A}{f}.webp', quality=88, method=6)
K1 = get('kitabi-lesson1'); WOOD = K1[624:653, 212:820]   # خشب حامل اللوحة الحقيقيّ
def box(im, x0, y0, x1, y1, tex, r=8, **k):
    h, w = y1 - y0, x1 - x0; T = np.zeros(im.shape, np.float32); M = np.zeros(im.shape[:2], np.float32); T[y0:y1, x0:x1] = cv2.resize(tex, (w, h), interpolation=cv2.INTER_CUBIC)
    m = np.zeros((h * 4, w * 4), np.uint8); r *= 4; cv2.rectangle(m, (r, 0), (w * 4 - r, h * 4), 255, -1); cv2.rectangle(m, (0, r), (w * 4, h * 4 - r), 255, -1)
    for c in ((r, r), (w * 4 - r, r), (r, h * 4 - r), (w * 4 - r, h * 4 - r)): cv2.circle(m, c, r, 255, -1)
    M[y0:y1, x0:x1] = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA) / 255.; return lay(im, T, M, **k)
def rail(im, x0, y0, x1, y1, ft=22):
    """حامل بطاقات خشبيّ: سطح علويّ فاتح ثمّ واجهة أغمق، وقدمان تحته"""
    for a in (x0 + 34, x1 - 94) if ft else (): im = box(im, a, y1 - 8, a + 60, y1 + ft, np.uint8(WOOD * .78), 5, k=.4, d=(3, 8), f=7)
    im = box(im, x0, y0, x1, y1, np.uint8(WOOD * .97), 9, k=.42, d=(3, 10), f=10); return box(im, x0 + 2, y0, x1 - 2, y0 + 13, np.uint8(np.clip(WOOD * 1.07, 0, 255)), 6, k=.3, d=(0, 3), f=3)
def card(im, x0, y0, x1, y1, tex, r=12, **k): return box(im, x0, y0, x1, y1, tex, r, **{**dict(k=.3, d=(3, 6), f=6), **k})
def poly(im, pts, g, tex):
    p = np.int32(pts); x0, y0 = np.maximum(p.min(0) - 25, 0); x1, y1 = p.max(0) + 25; x1, y1 = min(x1, 1400), min(y1, 1050)
    return clean(im, (x0, y0, x1, y1), lambda h, q: cv2.fillPoly(np.zeros(h.shape[:2], np.uint8), [p - (x0, y0)], 1) > 0, g, tex)
def tilt(im, a, fn):
    """يطبّق fn في إطار مُدار لبطاقات موضوعة مائلة، ثمّ يردّ المتغيّر وحده"""
    h, w = im.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), a, 1); r = cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); q = np.uint8(fn(r, lambda p: cv2.transform(np.float32([p]), M)[0]))
    m = np.float32(np.abs(q.astype(int) - r).max(2) > 0); V = lambda t: cv2.warpAffine(t, M, (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    k = np.clip(cv2.GaussianBlur(V(m), (0, 0), .8), 0, 1)[..., None]; return np.uint8(im * (1 - k) + np.clip(V(q), 0, 255) * k)
def five():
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
def more():
    """الدفعة الثانية: أحاديث وأدعية وأسماء الله في بقيّة الوحدات"""
    g = lambda f: get(f, '281db225'); Rl = lambda f, *r: put(__import__('functools').reduce(lambda im, q: rail(im, *q), r, g(f)), f)
    # بطاقتا «الكريم» و«لله» على لوحة السورة
    im = g('kitabi-lesson3'); h = cv2.cvtColor(im, cv2.COLOR_RGB2HSV); pl = np.uint8((h[..., 0] > 110) & (h[..., 0] < 160) & (h[..., 1] > 45)); pl[:585] = 0; pl[830:] = 0; pl[:, :905] = 0; out = im.copy()
    cs = sorted(sorted(cv2.findContours(cv2.morphologyEx(pl, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[-2:], key=lambda c: c[:, 0, 1].min()); P_ = []
    for c in cs:
        x, y, w, hh = cv2.boundingRect(c); m = np.zeros(im.shape[:2], np.uint8); cv2.drawContours(m, [cv2.convexHull(c)], -1, 255, -1); P_.append((im[y:y + hh, x:x + w].copy(), cv2.GaussianBlur(m, (0, 0), 1)[y:y + hh, x:x + w]))
    # المسح: لون المفرش من حول البطاقتين (نصفه السفليّ ضوء ثابت) ونسيجه من رقعة نظيفة
    M = np.zeros(im.shape[:2], np.uint8); [cv2.drawContours(M, [cv2.convexHull(c)], -1, 255, -1) for c in cs]; M = cv2.dilate(M, np.ones((45, 45), np.uint8)); sm = cv2.resize(im, (350, 262), interpolation=cv2.INTER_AREA); lo = cv2.inpaint(sm, np.uint8(cv2.resize(M, (350, 262)) > 0) * 255, 5, cv2.INPAINT_TELEA)
    lo = cv2.GaussianBlur(cv2.resize(lo, (1400, 1050), interpolation=cv2.INTER_CUBIC).astype(np.float32), (0, 0), 9); t = im[850:975, 600:860].astype(np.float32); t = t - cv2.GaussianBlur(t, (0, 0), 12); t = np.concatenate([t, t[::-1]], 0); t = np.concatenate([t, t[:, ::-1]], 1); t = np.tile(t, (5, 3, 1))[:1050, :1400]
    k = cv2.GaussianBlur(M.astype(np.float32) / 255, (0, 0), 5)[..., None]; out = np.uint8(np.clip(im * (1 - k) + (lo + t) * k, 0, 255))
    for (p, m), x in zip(P_, (718, 416)):
        T = np.zeros(im.shape, np.float32); M = np.zeros(im.shape[:2], np.float32); T[208:298, x:x + 276] = cv2.resize(p, (276, 90), interpolation=cv2.INTER_AREA); M[208:298, x:x + 276] = cv2.resize(m, (276, 90), interpolation=cv2.INTER_AREA) / 255.; out = lay(out, T, M, k=.25, d=(2, 4), f=4)
    put(out, 'kitabi-lesson3')
    Rl('mk-kitabi-lesson3', (952, 946, 1362, 988, 14)); Rl('mk-kitabi-lesson4', (72, 926, 1334, 982, 18))
    Rl('am-rasuli-lesson1', (332, 590, 1308, 646, 16), (292, 926, 1358, 970, 14)); Rl('am-rasuli-lesson2', (900, 490, 1382, 544, 16)); Rl('am-rasuli-lesson3', (462, 360, 1318, 412, 14), (10, 952, 1392, 1006, 16))
    Rl('am-ohb-lesson8', (882, 802, 1376, 846, 10)); Rl('am-ohb-lesson6', (672, 186, 1270, 224, 10)); put(rail(g('amn-adab-lesson2'), 344, 832, 828, 876, 12), 'am-ohb-lesson4')
    Rl('mk-ohb-lesson1', (112, 892, 1318, 950, 18)); Rl('mk-ohb-lesson2', (206, 956, 1310, 1000, 12)); Rl('ln-ohb-lesson1', (196, 918, 1206, 970, 16)); Rl('ln-adab-lesson1', (290, 626, 1200, 656, 0), (290, 898, 1200, 940, 14))
    # ستّ بطاقات الأعمال على حامل بثلاثة رفوف
    im = poly(g('ln-ohb-lesson2'), [(968, 336), (1150, 330), (1335, 382), (1338, 560), (1335, 905), (1300, 914), (1140, 890), (968, 884)], 9, (560, 850, 760, 960))
    for y in (360, 542, 724):
        for x in (1160, 978): im = card(im, x, y, x + 172, y + 150, np.uint8(paper(172, 150, (250, 248, 244))), 10)
        im = rail(im, 964, y + 138, 1346, y + 168, 0 if y < 700 else 12)
    put(im, 'ln-ohb-lesson2')
    im = g('ln-rasuli-lesson1'); K = cv2.resize(im[640:860, 1150:1260], (322, 250), interpolation=cv2.INTER_CUBIC); K = cv2.GaussianBlur(K, (0, 0), 1.2)
    im = poly(im, [(1050, 780), (1345, 700), (1290, 936), (1040, 862)], 9, (560, 850, 860, 895)); im = card(im, 1034, 600, 1356, 850, K, 18); put(rail(im, 1014, 832, 1376, 880, 14), 'ln-rasuli-lesson1')
    im = card(g('amn-allamni-lesson5'), 384, 658, 630, 816, np.uint8(paper(246, 158, (244, 242, 238))), 12); put(rail(im, 368, 800, 646, 842, 12), 'amn-allamni-lesson5')
    def tl(r, T):
        q = T([(235, 738), (632, 655), (675, 660), (1075, 580)]); return rail(r, int(q[:, 0].min()) - 24, int(q[:, 1].mean()) - 20, int(q[:, 0].max()) + 24, int(q[:, 1].mean()) + 28, 14)
    put(tilt(g('amn-rasuli-lesson2'), -11.4, tl), 'amn-rasuli-lesson2')
    Rl('amn-rasuli-lesson4', (88, 686, 1122, 724, 12))
    for n in (4, 5, 7): Rl(f'amn-kitabi-lesson{n}', (70, 628, 1160, 680, 16))
    for n in (6, 10): Rl(f'amn-kitabi-lesson{n}', (80, 418, 1130, 456, 10))
    Rl('amn-kitabi-lesson8', (158, 740, 1030, 804, 16))
if __name__ == '__main__': five(); more()
