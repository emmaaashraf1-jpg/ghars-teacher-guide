# -*- coding: utf-8 -*-
"""صور أنشطة «أنا مخلوق» مطابقةً لنصّ كلّ نشاط. python -X utf8 tools/lesson-v2/am/acts.py
المصدر: صور الأنشطة الأصليّة في assets/cards (تُهدَّأ بـphotos.grade) ومكتبة صور الوحدة units-art/makhluq-activities. الكلمات تُكتب فوق الصورة في unit.py.
أدوات المعالجة هي أدوات fam/acts.py وmk/acts.py نفسها، تُقرأ منهما بلا تشغيل صورهما."""
import re, sys
F = open('tools/lesson-v2/fam/acts.py', encoding='utf-8').read()
exec(F[:F.index("for n in ('family-lesson1'")]); exec('rng = np.random.default_rng(3)\n' + F[F.index('arr = lambda'):F.index('# ١: المصحف')])
K = open('tools/lesson-v2/mk/acts.py', encoding='utf-8').read(); exec(K[K.index('def photo('):K.index('def felt(')])
WHT = (250, 248, 243); LIB = 'units-art/makhluq-activities/'
sys.path.insert(0, 'tools/lesson-v2'); from photos import grade
def src(f, size=(1400, 1050)):
    im = ImageOps.fit(Image.open(f).convert('RGB'), size, Image.LANCZOS); return (grade(np.asarray(im, float) / 255)[0] * 255 + .5).astype(np.uint8)
org = lambda n: src(f'assets/cards/{n}-actful.jpg'); sv = lambda im, n: out_(im, 'am-allamni-lesson' + str(n))
import io
def sense(f, box_, pad=None):
    """قصّ بنسبة إطار البطاقة ١٫٧٥ بلا مطّ، أو الصورة كاملةً على أبيض"""
    p = Image.open(LIB + f).convert('RGB'); W, H = p.size
    if pad:
        h_ = int(H * 1.08); q = Image.new('RGB', (int(h_ * 1.75), h_), 'white'); q.paste(p, ((q.width - W) // 2, (h_ - H) // 2)); p = q
    else:
        cx, cy, w_ = box_; w_ *= W; p = p.crop([int(v) for v in (cx * W - w_ / 2, cy * H - w_ / 3.5, cx * W + w_ / 2, cy * H + w_ / 3.5)])
    b = io.BytesIO(); p.save(b, 'PNG'); return b
def ph(im, q, b): b.seek(0); return photo(im, q, b, (0, 0, 1, 1))
SENSE = [sense('sura-udhun.jpg', (.6, .5, .8)), sense('sura-ayn.jpg', (.29, .52, .46)), sense('sura-qalb.jpg', None, 1)]
def plain(im, poly, pts, tex, f=3):
    """يرفع ما في المضلّع ويملؤه بلون السطح نفسه: سطحٌ متدرّج يُقاس من مواضعه الخالية، ثمّ ملمسه"""
    m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(poly, np.int32)], 255); m = cv2.GaussianBlur(m, (0, 0), f)[..., None] / 255.
    B = np.array([[1, x / 1400, y / 1050] for x, y in pts]); V = np.array([np.median(im[y - 12:y + 12, x - 12:x + 12].reshape(-1, 3), 0) for x, y in pts]); c = np.linalg.lstsq(B, V, rcond=None)[0]
    yy, xx = np.mgrid[:im.shape[0], :im.shape[1]]; low = np.clip(np.stack([np.ones_like(xx), xx / 1400, yy / 1050], -1) @ c, V.min(0), V.max(0))
    return np.clip(im * (1 - m) + (low + tex) * m, 0, 255).astype(np.uint8)
# ٢: بطاقات مرقّمة وأرقام مغناطيسيّة لستّ مراحل (الأصل إطار بأربع خانات)
sv(src(LIB + 'bitaqat-muraqqama.jpg'), 2)
# ٤: لوحة «صِلْ» بصور أدوات التعلّم الثلاث وكلماتها (الأصل كتب وقلم)، والصورة أوّلًا من اليمين
im = flip(org('am-allamni-lesson4')); H, W = im.shape[:2]
fx = lambda x: W - x * W / 740; fy = lambda y: y * H / 555
Z = lambda x0, x1, y0, y1, d=0: [(fx(x1) , fy(y0)), (fx(x0), fy(y0)), (fx(x0 - d), fy(y1)), (fx(x1 + d), fy(y1))]
im = plain(im, Z(152, 588, 127, 493, 6), [(int(fx(x)), int(fy(y))) for x, y in ((365, 140), (365, 240), (365, 325), (365, 400), (365, 480), (330, 480), (395, 140))], rng.normal(0, 1.2, im.shape))
ROWS = [(134, 232), (252, 350), (370, 470)]
for (y0, y1), b_ in zip(ROWS, SENSE):
    im = ph(im, Z(165 - y0 / 40, 320 - y0 / 60, y0, y1, 2), b_)
    im = card(im, Z(418 + y0 / 60, 566 + y0 / 40, y0 + 6, y1 - 6, 2), (203, 164, 116), r=40)
    y = int(fy((y0 + y1) / 2))
    for x in np.linspace(fx(408), fx(334), 11): cv2.circle(im, (int(x), y), 5, (79, 107, 74), -1, cv2.LINE_AA)
sv(im, 4)
for n in (6, 9): sv(flip(org(f'am-allamni-lesson{n}')), n)
sv(org('am-allamni-lesson12'), 12)
# العجلة تُرفع من أصلها، ويبقى البساط والسلّة والبطاقات
a1 = np.array(Image.open(A + 'am-a1.webp').convert('RGB'))
h = a1.astype(np.float32); h -= cv2.GaussianBlur(h, (0, 0), 9); g = np.random.default_rng(5); P = 48
w = np.hanning(P + 2)[1:-1]; w = np.sqrt(np.outer(w, w))[..., None].astype(np.float32); rug = np.zeros_like(h); k = np.zeros(h.shape[:2] + (1,), np.float32)
for y in range(0, 1050 - P + 1, P // 2):
    for x in range(0, 1400 - P + 1, P // 2):
        a, b, c, d = ((905, 860, 1010, 985), (1180, 420, 1290, 560), (60, 640, 108, 790))[g.choice(3, p=[.5, .42, .08])]; u, v = int(g.integers(a, c - P + 1)), int(g.integers(b, d - P + 1))
        rug[y:y + P, x:x + P] += h[v:v + P, u:u + P] * w; k[y:y + P, x:x + P] += w * w
rug /= np.sqrt(np.maximum(k, .2))
t = np.linspace(0, 2 * np.pi, 120); E_ = [(min(480 + 440 * np.cos(v), 888 if np.sin(v) < .75 else 880), 580 + 440 * np.sin(v)) for v in t]
E_ = [(x, max(y, 152 + abs(x - 560) * .06)) for x, y in E_]
bare = clean(a1, E_, tex=rug, f=9)
# ٣: بطاقات مخفيّة مقلوبة، وثلاث كُشفت: الأذن والعين والقلب
im = flip(bare)
Q = lambda cx, cy, w, h, s: [(cx - w / 2 + s, cy - h / 2), (cx + w / 2 + s, cy - h / 2), (cx + w / 2 - s, cy + h / 2), (cx - w / 2 - s, cy + h / 2)]
for (cx, cy), b_ in zip(((1080, 330), (790, 530), (1080, 740)), SENSE): im = ph(im, Q(cx, cy, 330, 200, -4), b_)
sv(im, 3)
# ١٠: أعواد المثلّجات نفسها
sv(src(LIB + 'aawaad-muthaljat.jpg'), 10)
# ١١: وعاء القرعة وقصاصاتها
sv(cv2.resize(bare[215:905, 480:1400], (1400, 1050), interpolation=cv2.INTER_CUBIC), 11)

# ───────── كتابي المنير: المصحف على حامله وحده، والأدوات كما في النشاط، والكلمات والآيات فوق الصورة في unit.py
kt = lambda n: org(f'am-kitabi-lesson{n}'); ks = lambda im, n: out_(im, f'am-kitabi-lesson{n}')
GRN = (46, 104, 84); CRM = (247, 242, 232); KR = (206, 182, 150); OCH = (184, 134, 60)
for n in (1, 3, 7, 9, 10): ks(kt(n), n)
# ٢: بطاقات المصابيح، والرابعة مصباح كسائرها
im = kt(2); a, b = np.float32([(548, 594), (726, 620), (700, 850), (498, 816)]), np.float32([(944, 646), (1146, 678), (1140, 908), (914, 874)])
M = cv2.getPerspectiveTransform(a, b); w = cv2.warpPerspective(im, M, (1400, 1050), flags=cv2.INTER_CUBIC); m = np.zeros(im.shape[:2], np.uint8); c = b.mean(0); cv2.fillPoly(m, [np.int32(c + (b - c) * .9)], 255)
m = cv2.GaussianBlur(m, (0, 0), 3)[..., None] / 255.; ks(np.clip(im * (1 - m) + w * m, 0, 255).astype(np.uint8), 2)
# ٤: أرقام الآيات ١–٥ بدل النقاط الأربع
im = kt(4)
for x in (135, 365, 594, 828, 1074): im = card(im, [(x - 108, 792), (x + 108, 792), (x + 114, 990), (x - 114, 990)], CRM, GRN, r=40, b=14)
ks(im, 4)
# ٥: رقم آية كلّ نعمة بدل النقاط
im = kt(5)
for q in ([(472, 566), (622, 572), (610, 722), (464, 710)], [(998, 612), (1166, 624), (1158, 776), (992, 764)], [(448, 776), (608, 790), (588, 958), (426, 946)], [(984, 826), (1160, 842), (1154, 1016), (976, 1002)]): im = card(im, q, CRM, GRN, r=44, b=14)
ks(im, 5)
# ٦: كتاب الأسئلة: في كلّ صفحة سؤال من أسئلة النشاط
im = kt(6)
for q in ([(424, 592), (758, 624), (722, 944), (340, 902)], [(786, 630), (1122, 654), (1122, 968), (746, 936)]): im = card(im, q, (250, 247, 239), GRN, r=30, b=10)
ks(im, 6)
# ٨: بطاقة علوم السورة في الصينيّة، والمصحف على الحامل وحده
im = kt(8); m = np.zeros(im.shape[:2], np.uint8); m[850:945, 945:1025] = 255; im = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)   # طرف الشريط
ks(card(im, [(1038, 494), (1338, 526), (1290, 936), (932, 896)], CRM, GRN, r=30), 8)

# ───────── لساني عربي: الأدوات كما في نصّ النشاط، والكلمات والحروف فوق الصورة في unit.py
ls = lambda n: org(f'am-lisani-lesson{n}'); lv = lambda im, n: out_(im, f'am-lisani-lesson{n}')
def paste(im, top, m, f=1.2):
    m = cv2.GaussianBlur(m, (0, 0), f)[..., None] / 255.; return np.clip(im * (1 - m) + top * m, 0, 255).astype(np.uint8)
def shade(im, poly, k=.35, f=9):
    m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(poly)], 255); m = cv2.GaussianBlur(m, (0, 0), f)[..., None] / 255.; return np.clip(im * (1 - k * m * np.array([.8, .95, 1.1])), 0, 255).astype(np.uint8)
def put(im, pic, q):
    """ينقل الشكل وحده (لا ورقته) من رسم مسطّح ٤٠٠×٥٠٠ إلى بطاقة موجودة بعد رفع شكلها"""
    q = np.float32(q); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (400, 0), (400, 500), (0, 500)]), q); c = q.mean(0); inn = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(inn, [np.int32(c + (q - c) * .88)], 255)
    md = np.median(im[inn > 0], 0); old = ((np.abs(im - md).max(-1) > 16) & (inn > 0)).astype(np.uint8) * 255; im = paste(im, np.broadcast_to(md, im.shape), cv2.dilate(old, np.ones((9, 9))), 2)
    d = np.abs(pic - np.median(pic[60:440, 45:355].reshape(-1, 3), 0)).max(-1); f_ = (np.clip((d - 14) / 30, 0, 1) * 255).astype(np.uint8); f_[:22] = f_[-22:] = 0; f_[:, :28] = f_[:, -28:] = 0
    return paste(im, cv2.warpPerspective(pic, M, (1400, 1050), flags=cv2.INTER_AREA), cv2.warpPerspective(f_, M, (1400, 1050), flags=cv2.INTER_AREA), .5)
for n in (2, 3, 4, 6, 9, '10a', 11): lv(ls(n), n)
# ١: سيّارة الشرطة بمصباحيها
im = ls(1)
cv2.rectangle(im, (1222, 696), (1278, 702), (70, 74, 72), -1, cv2.LINE_AA); cv2.rectangle(im, (1226, 682), (1248, 696), (52, 92, 158), -1, cv2.LINE_AA); cv2.rectangle(im, (1252, 682), (1274, 696), (178, 58, 48), -1, cv2.LINE_AA); lv(im, 1)
# ٥: كأس كلّ فريق بلا خيط بين الكأسين، وبطاقة الكلمة
im = ls(5); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(896, 506), (934, 486), (938, 474), (952, 468), (966, 478), (968, 496), (956, 506), (944, 504), (902, 528)])], 255)
im = paste(im, np.roll(im, (36, 10), (0, 1)), m, 1.5)   # قاع الكأس من جزئه السليم فوق موضع الخيط
im = clean(im, [(478, 636), (700, 590), (850, 520), (903, 500), (913, 532), (870, 556), (705, 620), (482, 668)], tex=None, f=2); lv(im, 5)
# ٧: أوامر النشاط بترتيبها من اليمين: نقف، نجلس، ندور، نقفز
im = ls(7); C7 = [[(122, 618), (357, 613), (344, 861), (84, 854)], [(430, 613), (663, 609), (679, 854), (425, 856)], [(733, 609), (957, 604), (998, 851), (745, 854)], [(1038, 606), (1279, 603), (1329, 851), (1076, 854)]]
flat = [cv2.warpPerspective(im, cv2.getPerspectiveTransform(np.float32(q), np.float32([(0, 0), (400, 0), (400, 500), (0, 500)])), (400, 500), flags=cv2.INTER_CUBIC) for q in C7]
st, tn, si, _ = flat; bg = np.median(st[60:440, 45:80].reshape(-1, 3), 0); jp = np.empty_like(st); jp[:] = bg.astype(np.uint8); s_ = cv2.resize(st[25:475, 100:300], None, fx=.82, fy=.82, interpolation=cv2.INTER_AREA); h_, w_ = s_.shape[:2]; jp[30:30 + h_, 200 - w_ // 2:200 - w_ // 2 + w_] = s_
cv2.line(jp, (95, 452), (305, 452), OCH, 9, cv2.LINE_AA)
for x in (88, 312): cv2.arrowedLine(jp, (x, 395), (x, 285), OCH, 11, cv2.LINE_AA, tipLength=.38)
for q, p in zip(C7, (jp, tn, si, st)): im = put(im, p, q)
im = clean(im, R(360, 680, 422, 760), R(676, 676, 732, 760), [(988, 670), (1036, 684), (1046, 712), (1048, 732), (1038, 760), (988, 760)], f=2); lv(im, 7)
# ٨: قلمان كبير وصغير بدل المكعّبين
im = ls(8); raw = im.copy()
def stretch(im, x0, x1, u0, u1, y0, y1):
    w = im.copy(); w[y0:y1, x0:x1] = cv2.resize(raw[y0:y1, u0:u1], (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC); m = np.zeros(im.shape[:2], np.uint8); m[y0 + 6:y1 - 3, x0 + 8:x1 - 8] = 255; return paste(im, w, m, 9)
im = stretch(im, 398, 660, 650, 742, 690, 938); im = stretch(im, 838, 1016, 1012, 1066, 740, 932)
P4 = ls(4); pq = np.float32([(1111, 651), (1120, 651), (1146, 687), (1241, 894), (1236, 907), (1218, 908), (1117, 699)]); mp = np.zeros((1050, 1400), np.uint8); cv2.fillPoly(mp, [np.int32(pq)], 255, cv2.LINE_AA)
def pencil(im, cx, cy, k):
    a = np.degrees(np.arctan2(907 - 651, 1228 - 1115)); M = cv2.getRotationMatrix2D((1172, 780), a - 4, k); M[:, 2] += (cx - 1172, cy - 780)
    w = cv2.warpAffine(P4, M, (1400, 1050), flags=cv2.INTER_CUBIC); m = cv2.warpAffine(mp, M, (1400, 1050)); im = paste(im, im * .62, np.roll(m, (9, 4), (0, 1)), 6); return paste(im, w, m, .8)
im = pencil(im, 558, 838, 1.16); im = pencil(im, 925, 838, .62); lv(im, 8)
# ١٠: حرف اللام بخطّ الأطفال على بطاقته
lv(card(ls(10), [(614, 652), (812, 644), (826, 822), (624, 834)], CRM, GRN, r=40, b=14), 10)
# ١٢: كأسان للفريقين بدل الحبل
im = ls(12); im = clean(im, [(812, 470), (900, 440), (1080, 440), (1165, 520), (1160, 650), (1070, 690), (1060, 760), (900, 832), (835, 822), (840, 780), (980, 740), (820, 640)], f=5)
cup = np.zeros((1050, 1400), np.uint8); cv2.ellipse(cup, (700, 258), (131, 57), 0, 0, 360, 255, -1, cv2.LINE_AA); cv2.fillPoly(cup, [np.int32([(574, 262), (828, 262), (783, 516), (768, 533), (700, 542), (628, 532), (611, 516)])], 255, cv2.LINE_AA)
T_ = np.float32([[1, 0, 300], [0, 1, 160]]); im = shade(im, [(905, 660), (1085, 660), (1180, 712), (1050, 724), (920, 706)], .3, 12); im = paste(im, cv2.warpAffine(ls(12), T_, (1400, 1050)), cv2.warpAffine(cup, T_, (1400, 1050)), 1); lv(im, 12)
# ١٣: ستّ بطاقات أسهم، وتحت كلّ سهم اسم اتّجاهه
im = ls(13); t = np.linspace(0, 2 * np.pi, 120)
im = plain(im, [(702 + 488 * np.cos(v), 554 + 430 * np.sin(v)) for v in t], [(480, 190), (930, 190), (225, 430), (1185, 520), (470, 880), (890, 910), (590, 440), (820, 540)], np.asarray(FELT) * 1.3)
for i, cx in enumerate((969, 704, 439)):
    for j, cy in enumerate((405, 700)):
        im = card(im, R(cx - 112, cy - 132, cx + 112, cy + 132), CRM, GRN, r=34, b=12); y = cy - 34
        if i == 0: cv2.arrowedLine(im, (cx - 62, y) if j == 0 else (cx + 62, y), (cx + 62, y) if j == 0 else (cx - 62, y), GRN, 20, cv2.LINE_AA, tipLength=.42)
        else:
            d = 1 if j == 0 else -1
            if i == 1:   # أمام وخلف: سهم مبسوط على الأرض
                f = lambda u, v: (int(cx + u * (1 - .0035 * (v + 60))), int(y + 52 - (v + 60) * .72)); A_ = [(-24, -60), (24, -60), (24, 15), (62, 15), (0, 85), (-62, 15), (-24, 15)]
                G_ = [f(u, v) for u, v in ((-92, -70), (92, -70), (92, 95), (-92, 95))]; cv2.fillPoly(im, [np.int32(G_)], (226, 214, 190), cv2.LINE_AA); cv2.fillPoly(im, [np.int32([f(u, v if d == 1 else 25 - v) for u, v in A_])], GRN, cv2.LINE_AA)
            else: cv2.arrowedLine(im, (cx, y + 62 * d), (cx, y - 62 * d), GRN, 20, cv2.LINE_AA, tipLength=.42)
lv(im, 13)
