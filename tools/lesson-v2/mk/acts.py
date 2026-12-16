# -*- coding: utf-8 -*-
"""تصحيح صور أنشطة نعمة المسكن من أصولها المحفوظة في act/base/ لتطابق نصّ كلّ نشاط: ترتيب من اليمين، وبطاقات فارغة تُكتب كلماتها فوق الصورة (unit.py).
أدوات المعالجة (clean/card) هي أدوات fam/acts.py نفسها، تُقرأ منه بلا تشغيل صور العائلة."""
import re
F = open('tools/lesson-v2/fam/acts.py', encoding='utf-8').read()
exec(F[:F.index("for n in ('family-lesson1'")]); exec('rng = np.random.default_rng(3)\n' + F[F.index('arr = lambda'):F.index('# ١: المصحف')])
TEAL, WHT = (46, 104, 108), (250, 248, 243); mk = lambda n: arr('mk-' + n); sv = lambda im, n: out_(im, 'mk-' + n)
box = lambda cx, cy, w, h, s=0: R(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, s)
def photo(im, q, src, crop, r=20):
    """صورة حقيقيّة بإطار أبيض في مكان البطاقة"""
    im = card(im, q, WHT, r=r); q = np.float32(q); c = q.mean(0); q = c + (q - c) * np.float32([.95, .915])
    p = Image.open(src).convert('RGB'); W, H = p.size; p = np.array(p.crop([int(v * k) for v, k in zip(crop, (W, H, W, H))]).resize((560, 320), Image.LANCZOS))
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [560, 0], [560, 320], [0, 320]]), q); sz = (im.shape[1], im.shape[0])
    a = np.zeros((320, 560), np.float32); cv2.rectangle(a, (14, 0), (546, 320), 1, -1); cv2.rectangle(a, (0, 14), (560, 306), 1, -1)
    for x, y in ((14, 14), (546, 14), (14, 306), (546, 306)): cv2.circle(a, (x, y), 14, 1, -1)
    t = cv2.warpPerspective(p, M, sz, flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpPerspective(a, M, sz, flags=cv2.INTER_AREA)[..., None]
    return np.clip(im * (1 - a) + t * a, 0, 255).astype(np.uint8)
def felt(n, *rects, p=40):
    """ملمس المفرش من رقع صغيرة عشوائيّة من مواضعه الخالية (x0,y0,x1,y1)، بحوافّ متداخلة فلا يتكرّر نقش ولا يظهر فاصل"""
    im = arr(n).astype(np.float32); h = im - cv2.GaussianBlur(im, (0, 0), 9); g = np.random.default_rng(5)
    w = np.hanning(p + 2)[1:-1]; w = np.sqrt(np.outer(w, w))[..., None].astype(np.float32); out = np.zeros_like(im); k = np.zeros(im.shape[:2] + (1,), np.float32); ar = np.float64([(c - a - p) * (d - b - p) for a, b, c, d in rects]); H, W = im.shape[:2]
    for y in range(0, H - p + 1, p // 2):
        for x in range(0, W - p + 1, p // 2):
            a, b, c, d = rects[g.choice(len(rects), p=ar / ar.sum())]; u, v = int(g.integers(a, c - p)), int(g.integers(b, d - p))
            out[y:y + p, x:x + p] += h[v:v + p, u:u + p] * w; k[y:y + p, x:x + p] += w * w
    return out / np.sqrt(np.maximum(k, .2))
# أدب: ثلاثة عناوين كما في النشاط، والدخول من اليمين
im = clean(flip(mk('adab-lesson1')), R(502, 826, 690, 968), R(724, 826, 910, 968), tex=weave('mk-adab-lesson1', 800, 940, 140, 420))
for x in (1160, 700, 292): im = card(im, box(x, 895, 330, 118), CRM, GRN, r=34)
sv(im, 'adab-lesson1')
# علّمني ٣: أسماء الأجزاء على اللوحات، والراحة أوّلًا من اليمين
im = flip(mk('allamni-lesson3'))
for x in (1100, 705, 322): im = card(im, box(x, 250, 216, 124), CRM, OCH, r=34)
sv(im, 'allamni-lesson3')
# علّمني ٤: المخلوق بطاقة اسم، والصورة لمسكنه وحده (ضابط النشاط)
im = mk('allamni-lesson4'); C = 'assets/cards/mk-'
for q in ([(798, 366), (1090, 366), (1104, 530), (800, 530)], [(800, 554), (1112, 554), (1128, 734), (804, 734)], [(806, 756), (1132, 756), (1152, 936), (808, 936)]): im = card(im, q, CRM, GRN, r=30)
for q, s, c in (([(294, 366), (572, 366), (570, 530), (276, 530)], 'nest-home', (.05, .1, .95, .8)), ([(264, 554), (568, 554), (566, 734), (246, 734)], 'hive-home', (.05, .1, .95, .8)), ([(236, 756), (562, 756), (558, 936), (220, 936)], 'web-home', (.05, .1, .95, .8))): im = photo(im, q, C + s + '.jpg', c)
sv(im, 'allamni-lesson4')
# كتابي ١: أربع بطاقات آيات وستّ بطاقات أعمال، ولا مصحف بين البطاقات
T = felt('mk-kitabi-lesson1', (1332, 760, 1384, 960), (215, 430, 345, 530), (936, 440, 1012, 540))
im = clean(mk('kitabi-lesson1'), [(985, 420), (1328, 412), (1398, 730), (1385, 1016), (16, 1016), (66, 720), (126, 572), (950, 572)], tex=T, f=9)
for i in range(4): im = card(im, box(1225 - i * 312, 636, 290, 188, -4), CRM, GRN, r=34)
for i in range(6): im = card(im, box(1268 - i * 214, 870, 196, 150, -3), CRM, OCH, r=44, w=330)
sv(im, 'kitabi-lesson1')
sv(mk('kitabi-lesson2'), 'kitabi-lesson2')
# كتابي ٣: معاني الآيات الثلاثة ظاهرة كلّها
im = clean(mk('kitabi-lesson3'), [(918, 480), (1340, 480), (1392, 990), (930, 990)], tex=weave('mk-kitabi-lesson3', 915, 985, 200, 800))
for k, y in enumerate((578, 738, 902)): im = card(im, box(1142 + k * 8, y, 350 + k * 10, 132, -5), CRM, GRN, r=34)
sv(im, 'kitabi-lesson3')
# كتابي ٤: على كلّ لوحة نطاق آياتها ومعناها الجامع
im = mk('kitabi-lesson4')
for x, d in ((1122, 8), (703, 0), (294, -8)): im = card(im, box(x, 598, 262, 164), CRM, GRN, r=40); im = card(im, box(x + d, 810, 352, 242, -5), CRM, OCH, r=34)
sv(im, 'kitabi-lesson4')
# كتابي ٥: بطاقة السورة وبطاقات المقاطع بدل الكتاب والنجوم
im = clean(mk('kitabi-lesson5'), [(848, 176), (1205, 170), (1322, 600), (1345, 890), (950, 890), (900, 690)], tex=felt('mk-kitabi-lesson5', (1000, 895, 1300, 950), (892, 690, 950, 800)))
im = card(im, [(836, 196), (1268, 168), (1328, 668), (908, 690)], CRM, GRN, r=30, b=12, w=520)
for x, y in ((1268, 786), (1126, 792), (984, 798)): im = card(im, box(x, y, 130, 144, -3), CRM, OCH, r=40, w=220)
sv(im, 'kitabi-lesson5')
sv(mk('lisani-lesson1'), 'lisani-lesson1'); sv(mk('lisani-lesson2'), 'lisani-lesson2'); sv(mk('maharati-lesson1'), 'maharati-lesson1'); sv(mk('allamni-lesson2'), 'allamni-lesson2')
# مهاراتي ٢: اليوم مرتّب من اليمين، و«المدرسة» بدل ركن اللعب
im = flip(mk('maharati-lesson2')); sv(card(im, [(76, 588), (334, 588), (326, 890), (54, 890)], CRM, GRN, r=34), 'maharati-lesson2')
# أحبّك ربّي ١: معنى كلّ اسم فوق قطعته بدل الرموز
im = mk('ohb-lesson1')
for x, w, e in ((1038, 306, TEAL), (702, 296, (116, 148, 72)), (362, 306, (190, 168, 130))): im = card(im, box(x, 500, w, 212, -4), CRM, e, r=34)
sv(im, 'ohb-lesson1')
# أحبّك ربّي ٢: بطاقة المعنى بجانب كلّ مفتاح وبطاقة الاسم تحته، بلون قفله
im = mk('ohb-lesson2')
for x, e in ((1058, (132, 160, 84)), (692, (214, 146, 34)), (318, TEAL)): im = card(im, box(x + 175, 735, 208, 150), CRM, e, r=38, w=300); im = card(im, box(x + 70, 928, 330, 100), CRM, e, r=34)
sv(im, 'ohb-lesson2')
import shutil; shutil.copy(A + 'qal-rasuli-lesson1.webp', A + 'mk-rasuli-lesson1.webp')
