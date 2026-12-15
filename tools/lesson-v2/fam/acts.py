# -*- coding: utf-8 -*-
"""تصحيح صور أنشطة العائلة من أصولها المحفوظة في act/base/: ترتيب من اليمين، ولوحة «عائلة النبي ﷺ» بعمودين كما في النشاط."""
from PIL import Image, ImageOps
import numpy as np, os, shutil, cv2
A = 'assets/lesson-v2/act/'
def base(n):
    b = f'{A}base/{n}.webp'
    if not os.path.exists(b): shutil.copy(f'{A}{n}.webp', b)
    return Image.open(b).convert('RGB')
save = lambda im, n: im.save(f'{A}{n}.webp', quality=88, method=6)
for n in ('family-lesson1', 'family-lesson4'): save(ImageOps.mirror(base(n)), n)
im = np.array(base('family-lesson5')); rng = np.random.default_rng(3)
# رموز رؤوس الأعمدة تُرفع، ومكانها اسم العمود نصًّا فوق الصورة
m = np.zeros(im.shape[:2], np.uint8)
for x0, x1, y0, y1 in ((532, 664, 276, 394),): m[y0:y1, x0:x1] = 255
p = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA).astype(np.float32); q = cv2.GaussianBlur(p, (0, 0), 9)
tex = im[470:562, 560:610].astype(np.float32); tex -= cv2.GaussianBlur(tex, (0, 0), 6)
ti = np.tile(np.concatenate([tex, tex[:, ::-1]], 1), (12, 15, 1))[:im.shape[0], :im.shape[1]]
a = cv2.GaussianBlur(m, (0, 0), 2)[..., None] / 255.; im = np.clip(im * (1 - a) + (q + ti) * a, 0, 255).astype(np.uint8)
# العمود الثاني صورة الأوّل معكوسةً بلونٍ ورديّ، فيحلّ العمودان محلّ الثلاثة بلا وصلة ظاهرة
o = im.copy(); X0, X1 = 415, 1326; c = (X0 + X1) // 2; H = im.shape[0]
half = cv2.resize(im[:, X0:731], (c - X0, H), interpolation=cv2.INTER_CUBIC); r2 = half[:, ::-1].copy()
w = np.zeros(r2.shape[:2], np.float32); w[405:832, 8:c - X0 - 38] = 1; w = cv2.GaussianBlur(w, (0, 0), 1.2)[..., None]
r2 = np.clip(r2 * (1 - w) + r2 * np.array([1.0, .94, .985]) * w, 0, 255).astype(np.uint8)
a = np.zeros(im.shape[:2], np.float32); a[246:862, X0 + 2:X1 - 4] = 1; a = cv2.GaussianBlur(a, (0, 0), 2)[..., None]
g = o.astype(int); leaf = ((g[..., 1] > g[..., 0] + 12) & (g[..., 1] > g[..., 2] + 25)).astype(np.float32); leaf[:, :1270] = 0; leaf = np.clip(cv2.GaussianBlur(leaf, (0, 0), 1.2) * 1.6, 0, 1)[..., None]
n = o.copy(); n[:, X0:c] = half; n[:, c:c + r2.shape[1]] = r2
a = a * (1 - leaf); out = np.clip(o * (1 - a) + n * a, 0, 255).astype(np.uint8)
save(Image.fromarray(out[:, ::-1]), 'family-lesson5')

# ───────── بقيّة المواد: ما خالف نصّ النشاط يُستبدَل ببطاقات ورقيّة فارغة تُكتب كلماتها فوق الصورة ─────────
arr = lambda n: np.array(base(n)); out_ = lambda im, n: save(Image.fromarray(im), n)
flip = lambda im: im[:, ::-1].copy()
def donor(n, y0, y1, x0, x1):
    f = np.array(base(n))[y0:y1, x0:x1].astype(np.float32); f -= cv2.GaussianBlur(f, (0, 0), 7); f = np.concatenate([f, f[:, ::-1]], 1); f = np.concatenate([f, f[::-1]], 0)
    return np.tile(f, (1050 // f.shape[0] + 1, 1400 // f.shape[1] + 1, 1))[:1050, :1400]
FELT = donor('ohb-lesson4', 812, 928, 120, 760)
def weave(n, y0, y1, x0, x1):
    """نسيج بلا تكرار ظاهر: ضوضاء عشوائيّة مرشّحة بعيّنة القماش نفسها"""
    f = np.array(base(n))[y0:y1, x0:x1].astype(np.float32).mean(-1); f -= cv2.GaussianBlur(f, (0, 0), 7); w = f * np.outer(np.hanning(f.shape[0]), np.hanning(f.shape[1])).astype(np.float32)
    t = cv2.filter2D(np.random.default_rng(7).standard_normal((1050, 1400)).astype(np.float32), -1, w); return (t / t.std() * f.std())[..., None]
LINEN = weave('qal-rasuli-lesson2', 455, 690, 84, 134)
def clean(im, *polys, f=2.5, tex=None):
    """يرفع ما في المضلّعات ويكمل البساط مكانه: لون متدرّج من الحواف ثمّ ملمس اللبّاد."""
    m = np.zeros(im.shape[:2], np.uint8)
    for p in polys: cv2.fillPoly(m, [np.array(p, np.int32)], 255)
    s = 8; small = cv2.resize(im, None, fx=1/s, fy=1/s, interpolation=cv2.INTER_AREA); ms = (cv2.resize(m, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_AREA) > 0).astype(np.uint8)
    x = small.astype(np.float32); ring = (cv2.dilate(ms, np.ones((7, 7))) > 0) & (ms == 0); md = np.median(x[ring], 0)
    ms[ring & (np.abs(x - md).max(-1) > 16)] = 1; x[ms > 0] = md   # ما ليس بساطًا (بطاقة، ظلّ، خشب) لا يلوّن ما تحته
    for _ in range(1500):
        b = cv2.blur(x, (3, 3)); x[ms > 0] = b[ms > 0]
    low = cv2.GaussianBlur(cv2.resize(x, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC), (0, 0), 5)
    a = cv2.GaussianBlur(m, (0, 0), f)[..., None] / 255.
    return np.clip(im * (1 - a) + (low + (FELT if tex is None else tex)) * a, 0, 255).astype(np.uint8)
def card(im, q, fill=(247, 242, 232), edge=None, w=420, r=26, b=12):
    """بطاقة ورقيّة بمنظور الصورة: أركانها q من أعلى اليسار مع عقارب الساعة."""
    q = np.float32(q); ww = np.linalg.norm(q[1] - q[0]); hh = np.linalg.norm(q[3] - q[0]); h = int(w * hh / ww); S = 2
    def rr(d, rad):
        z = np.zeros((h * S, w * S), np.uint8); d *= S; rad *= S; p = [(d + rad, d + rad), (w * S - d - rad, d + rad), (w * S - d - rad, h * S - d - rad), (d + rad, h * S - d - rad)]
        cv2.fillPoly(z, [np.array([p[0], p[1], p[2], p[3]])], 255); cv2.rectangle(z, (d, d + rad), (w * S - d, h * S - d - rad), 255, -1); cv2.rectangle(z, (d + rad, d), (w * S - d - rad, h * S - d), 255, -1)
        for c in p: cv2.circle(z, c, rad, 255, -1, cv2.LINE_AA)
        return z.astype(np.float32) / 255
    A_ = rr(0, r); n = cv2.GaussianBlur(rng.normal(0, 1, (h * S, w * S)).astype(np.float32), (0, 0), 1.6) * 5
    T = np.ones((h * S, w * S, 3), np.float32) * np.float32(fill)
    if edge is not None: e = (A_ - rr(b, max(r - b, 4)))[..., None]; k = (A_ - rr(5, r - 5))[..., None]; T = T * (1 - e) + np.float32(edge) * e; T = T * (1 - k) + np.float32((250, 247, 240)) * k
    T += n[..., None] + np.linspace(3, -5, h * S, dtype=np.float32)[:, None, None]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w * S, 0], [w * S, h * S], [0, h * S]]), q); sz = (im.shape[1], im.shape[0])
    t = cv2.warpPerspective(T, M, sz, flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpPerspective(A_, M, sz, flags=cv2.INTER_AREA)
    sh = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, 5], [0, 1, 8]]), sz), (0, 0), 7) * .34 + cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, 1], [0, 1, 3]]), sz), (0, 0), 1.6) * .3
    x = im * (1 - sh[..., None]) + np.float32((70, 50, 36)) * sh[..., None]
    return np.clip(x * (1 - a[..., None]) + t * a[..., None], 0, 255).astype(np.uint8)
R = lambda x0, y0, x1, y1, s=0: [(x0 + s, y0), (x1 - s, y0), (x1, y1), (x0, y1)]
GRN, MAR, OCH, CRM = (45, 92, 68), (122, 48, 52), (190, 146, 70), (247, 242, 232)
# ١: المصحف لا يُوضع بين البطاقات؛ مكانه بطاقة عنوان السورة
im = clean(arr('kitabi-lesson1'), [(972, 476), (1378, 506), (1382, 1000), (905, 975), (900, 930)])
out_(card(im, [(992, 520), (1345, 526), (1360, 915), (962, 900)], CRM, GRN), 'kitabi-lesson1')
# ٢: خمس بطاقات لمعاني السورة بدل صور المناظر
im = clean(arr('kitabi-lesson2'), [(225, 505), (1130, 505), (1222, 1000), (140, 1000)])
for q in ([(225, 560), (500, 560), (485, 730), (200, 730)], [(548, 560), (828, 560), (832, 730), (540, 730)], [(876, 560), (1150, 560), (1172, 730), (884, 730)], [(345, 785), (650, 785), (642, 965), (322, 965)], [(708, 785), (1014, 785), (1032, 965), (712, 965)]): im = card(im, q, CRM, GRN, r=34)
out_(im, 'kitabi-lesson2')
# ٣: أسماء الله بالبنفسجيّ كما في النشاط، ولكلّ فئة عدد ألفاظها
im = arr('kitabi-lesson3'); hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV); g = hsv[580:970, 910:1340]; k = (g[..., 0] > 78) & (g[..., 0] < 115) & (g[..., 1] > 45); g[..., 0] = np.where(k, 146, g[..., 0]); g[..., 1] = np.where(k, np.minimum(g[..., 1], 120), g[..., 1]); im = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
out_(clean(im, R(500, 821, 905, 972), R(932, 821, 1335, 972)), 'kitabi-lesson3')
# ٥: ستّ بطاقات للنعم، بلا جرس ولا مصحف بين الأغراض
im = clean(arr('kitabi-lesson5'), [(150, 445), (1345, 445), (1375, 955), (50, 935)])
for y0, y1, e in ((462, 662, 0), (706, 922, 34)):
    for j in range(3): x = 130 + j * 400; d = (j - 1) * 14; im = card(im, [(x - e * .6 + d, y0), (x + 350 + e * .6 * (j - .5) + d, y0), (x + 350 + e * .6 * (j - .5) + d * 2 + 6, y1), (x - e * .6 + d * 2 - 6, y1)], CRM, GRN)
out_(im, 'kitabi-lesson5')
# قصّة الأمانة: أربع بطاقات بعناوين القصّة نفسها، وأسهمها من اليمين
im = flip(arr('ohb-lesson4'))
for x0, x1 in ((1064, 1394), (720, 1032), (366, 682), (8, 330)): im = card(im, R(x0, 356, x1, 800), CRM, MAR, r=30, b=10)
out_(im, 'ohb-lesson4')
out_(flip(arr('am-ohb-mawaqif')), 'ohb-lesson3')
# الحديث: عناوين فوق الصواني، وبطاقات مواقف النشاط نفسها
b0 = arr('qal-rasuli-lesson2'); T3 = [(276, 90, 526, 238), (576, 90, 824, 238), (868, 90, 1118, 238)]
im = clean(b0, *[R(*[v + d for v, d in zip(x, (-16, -16, 16, 18))]) for x in ((520, 445, 879, 691), (913, 445, 1272, 691), (114, 711, 478, 971), (926, 711, 1294, 971))], tex=LINEN * .8)
for q in T3: im = card(im, R(*q), CRM, GRN, r=22)
for q in ((520, 448, 876, 690), (916, 448, 1270, 690), (116, 714, 476, 970), (930, 714, 1290, 970)): im = card(im, R(*q), CRM, OCH)
out_(im, 'qal-rasuli-lesson2')
im = clean(b0, [(105, 432), (1285, 432), (1315, 992), (85, 992)], tex=LINEN * .8)
for q in T3: im = card(im, R(*q), CRM, GRN, r=22)
for q in ((170, 520, 500, 740), (540, 520, 870, 740), (910, 520, 1240, 740)): im = card(im, R(*q), CRM, OCH)
out_(im, 'qal-rasuli-lesson1')
for n in ('adab-iqtida-lesson1', 'adab-iqtida-lesson2'): out_(flip(arr(n)), n)
