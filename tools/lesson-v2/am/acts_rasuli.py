# -*- coding: utf-8 -*-
"""صور أنشطة «قال رسولي» في «أنا مخلوق» مطابقةً لنصّ كلّ نشاط. python -X utf8 tools/lesson-v2/am/acts_rasuli.py
أدوات التركيب والمفرش من acts_ohb.py. الكلمات تُكتب فوق الصورة في unit.py."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from acts_ohb import *
sv = lambda im, n: Image.fromarray(im).save(f'{A}am-rasuli-lesson{n}.webp', quality=88, method=6)
HP = cut(L_ + 'sawt-amwaj.jpg', (170, 250, 720, 680), size=(1400, 1050)); C3 = ((196, 214, 190), (240, 214, 150), (232, 184, 160))
# ١: البطاقة الكبيرة وعليها بطاقات علوم الحديث، وبطاقات الراوي
im = LIN.copy(); im = sheet(im, 820, 330, 930, 560, CRM, e=26, edge=GRN)
for y, c in zip((160, 330, 500), C3): im = sheet(im, 1135, y, 230, 112, c, e=18, k=.22, d=(4, 6), f=6)
for y in (245, 415): im = sheet(im, 820, y, 820, 4, (206, 190, 158), e=2, k=0)
im = obj(im, HP, 185, 420, 300, -8, k=.35)
for i, x in enumerate((1215, 955, 695, 435)): im = sheet(im, x, 820, 236, 250, WHT, (2, -2, 2, -2)[i], e=20, edge=(184, 134, 60))
sv(im, 1)
# ٢: علبة الألوان
q, qm = cut(W_ + 'qalam.jpg'); h_ = cv2.cvtColor(q, cv2.COLOR_RGB2HSV); qm = qm * cv2.GaussianBlur(np.float32(cv2.morphologyEx(np.uint8((h_[..., 1] > 62) | (h_[..., 2] < 105)), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))), (0, 0), .8)
a = np.degrees(np.arctan2(q.shape[0] * .9, q.shape[1] * .95)); M = cv2.getRotationMatrix2D((q.shape[1] / 2, q.shape[0] / 2), -a, 1); M[:, 2] += (200, 100); sz = (q.shape[1] + 400, q.shape[0] + 200)
q, qm = cv2.warpAffine(q, M, sz, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(np.float32(qm), M, sz); ys, xs = np.where(qm > .5); q, qm = q[ys.min() - 2:ys.max() + 3, xs.min():xs.max()], qm[ys.min() - 2:ys.max() + 3, xs.min():xs.max()]
n = q.shape[1]; a_, b_ = int(n * .135), int(n * .86); H_ = 98; ws = (190, 560)   # لون خشبيّ بلا ممحاة
J = lambda z: np.concatenate([cv2.resize(z[:, :a_], (ws[0], H_), interpolation=cv2.INTER_CUBIC), cv2.resize(z[:, a_:b_], (ws[1], H_), interpolation=cv2.INTER_CUBIC)], 1)
PN, PM = J(q), np.clip(J(qm), 0, 1); hv = cv2.cvtColor(PN, cv2.COLOR_RGB2HSV).astype(np.float32); bd = np.zeros(PN.shape[:2], np.float32); bd[:, ws[0] - 26:] = 1; bd *= (hv[..., 1] > 150) & (hv[..., 0] > 15); bd = cv2.GaussianBlur(bd, (0, 0), .8)[..., None]
td = np.float32(hv[..., 2] < 105) * (np.arange(PN.shape[1]) < 110); td = cv2.GaussianBlur(td, (0, 0), 1.5)[..., None]
im = LIN.copy(); im = sheet(im, 450, 621, 850, 760, (214, 178, 128), e=30, k=.38, d=(14, 16), f=14); im = sheet(im, 450, 621, 806, 716, (186, 148, 102), e=20, k=0)
g = np.zeros((1050, 1400), np.float32); cv2.rectangle(g, (47, 263), (853, 979), 1, -1); s_ = np.ones_like(g); cv2.rectangle(s_, (60, 284), (866, 990), 0, -1); im = np.clip(im * (1 - .3 * (cv2.GaussianBlur(s_, (0, 0), 12) * g)[..., None]), 0, 255).astype(np.uint8)
for y, hu, sa, v in zip((343, 482, 621, 760, 899), (22, 52, 8, 100, 165), (.62, .32, .5, .34, .34), (1.02, .88, 1.02, .95, 1.0)):
    c = hv.copy(); c[..., 0] = hu; c[..., 1] *= sa; c[..., 2] = np.clip(c[..., 2] * v, 0, 255); col = cv2.cvtColor(np.uint8(c), cv2.COLOR_HSV2RGB); p = col * bd + PN * (1 - bd); tip = np.median(col[40:60, 400:500].reshape(-1, 3), 0) * .78; p = p * (1 - td) + tip * td; im = warp(im, p, PM, quad(450, y, p.shape[1], H_), k=.34, d=(5, 10), f=7)
im = sheet(im, 1140, 290, 440, 440, CRM, 0, e=26, edge=GRN); im = obj(im, HP, 1140, 770, 360, 5, k=.35); sv(im, 2)
# ٣: صور الحاجات وأدعيتها
im = LIN.copy(); im = sheet(im, 890, 225, 820, 310, CRM, e=26, edge=GRN); im = obj(im, HP, 280, 330, 320, -6, k=.35)
for i, (f, b_) in enumerate((('fatoor.jpg', (0, .02, 1, .98)), ('nuqud.jpg', (.08, 0, .95, 1)), ('libas.jpg', (.02, .05, .98, .98)), ('kitab.jpg', (0, 0, 1, 1)))):
    x, r = 1216 - i * 344, (2, -2, 2, -2)[i]; t = np.radians(r); im = sheet(im, x, 730, 310, 500, (*C3, (190, 208, 220))[i], r, e=16); im = pic(im, W_ + f, b_, x + 85 * np.sin(t), 730 - 85 * np.cos(t), 270, 290, r, b=11, e=10, k=.18, d=(3, 5), f=6)
sv(im, 3)
