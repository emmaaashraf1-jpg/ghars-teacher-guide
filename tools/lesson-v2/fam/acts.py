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
