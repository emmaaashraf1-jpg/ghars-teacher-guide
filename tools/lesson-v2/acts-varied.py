# -*- coding: utf-8 -*-
"""صور الأنشطة المتنوّعة في «أنا مؤمن» (بدل تكرار السلّة والقطار والملقاط): python -X utf8 tools/lesson-v2/acts-varied.py [أرقام اللقاءات]
المشاهد من assets/lesson-v2/act/base، والبطاقات تُركَّب هنا، والحروف والأرقام نصّ فوق الصورة في اللقاء نفسه."""
import sys, math
sys.path[:0] = ['tools/lesson-v2']
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from wood import linen, op, F, A
WD = 'assets/lesson-v2/words/'; Q = 3
RED, OLV = (184, 64, 31), (111, 127, 46)
save = lambda im, n: im.resize((1200, 900), Image.LANCZOS).save(f'{A}amn-{n}.webp', 'WEBP', quality=88, method=6)
def table(branch=True):
    b = op(A + 'base/letter-basket.webp').resize((1200, 900), Image.LANCZOS); m = F(b.crop((20, 600, 380, 860))).mean((0, 1))
    im = Image.fromarray((linen(1200, 900) + m).clip(0, 255).astype('uint8'))
    if branch:
        k = Image.new('L', (230, 240), 0); ImageDraw.Draw(k).rectangle((0, 0, 200, 210), fill=255); im.paste(b.crop((0, 0, 230, 240)), (0, 0), k.filter(ImageFilter.GaussianBlur(12)))
    return im
def shape(im, draw, col, shadow=70, tex=2.2, dy=7, bl=8):   # يرسم شكلًا بظلّه وملمس الورق؛ draw(d, q) يرسمه بمقياس q
    W, H = im.size; k = Image.new('L', (W*Q, H*Q), 0); draw(ImageDraw.Draw(k), Q); k = k.resize((W, H), Image.LANCZOS)
    s = Image.new('L', (W, H), 0); s.paste(k, (3, dy)); im.paste((58, 46, 38), (0, 0), s.filter(ImageFilter.GaussianBlur(bl)).point(lambda v: v*shadow//255))
    rng = np.random.default_rng(7); n = F(Image.fromarray((rng.random((H, W))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)))-127
    y = np.linspace(3, -5, H)[:, None]; a = (np.array(col, float)[None, None] + (n*tex/14 + y)[..., None]).clip(0, 255).astype('uint8'); im.paste(Image.fromarray(a), (0, 0), k)
def card(im, x, y, w, h, col=(248, 244, 236), r=7, **k): shape(im, lambda d, q: d.rounded_rectangle([(x-w/2)*q, (y-h/2)*q, (x+w/2)*q, (y+h/2)*q], r*q, fill=255), col, **k)
def photo(im, w, x, y, s, frame=12, **k):   # بطاقة صورة
    card(im, x, y, s+2*frame, s+2*frame, r=4, **k); im.paste(op(WD + w + '.webp').resize((s, s), Image.LANCZOS), (round(x-s/2), round(y-s/2)))
def line(im, f):   # رسمٌ رفيع على الورق
    k = Image.new('RGBA', (im.width*Q, im.height*Q), (0, 0, 0, 0)); f(ImageDraw.Draw(k), Q); k = k.resize(im.size, Image.LANCZOS); im.paste(k, (0, 0), k)
def ring(im, x, y, r, col=OLV, w=3): line(im, lambda d, q: d.ellipse([(x-r)*q, (y-r)*q, (x+r)*q, (y+r)*q], outline=(*col, 235), width=w*q))
def dash(im, x, y, w, h, col=RED):
    def f(d, q):
        P = [(x-w/2, y-h/2), (x+w/2, y-h/2), (x+w/2, y+h/2), (x-w/2, y+h/2)]
        for i in range(4):
            a, b = P[i], P[(i+1) % 4]; L = math.dist(a, b); n = int(L//16)
            for j in range(n): u, v = (j+.18)/n, (j+.78)/n; d.line([((a[0]+(b[0]-a[0])*t)*q, (a[1]+(b[1]-a[1])*t)*q) for t in (u, v)], fill=(*col, 220), width=3*q)
    line(im, f)
def peg(im, x, y, h=170):   # مشبك من صورة «مشابك العدد» نفسها
    p = op(A + 'base/peg.webp'); w = round(p.width*h/p.height); p = p.resize((w, h), Image.LANCZOS)
    s = Image.new('L', im.size, 0); ImageDraw.Draw(s).rounded_rectangle([x-w/2+5, y+6, x+w/2+7, y+h+5], 4, fill=95); im.paste((58, 46, 38), (0, 0), s.filter(ImageFilter.GaussianBlur(7)))
    k = Image.new('L', (w*Q, h*Q), 0); ImageDraw.Draw(k).rounded_rectangle([0, 0, w*Q-1, h*Q-1], 4*Q, fill=255); im.paste(p, (round(x-w/2), y), k.resize((w, h), Image.LANCZOS))
def felt(size, col, seed=3, t=9):
    rng = np.random.default_rng(seed); o = np.zeros((size[1], size[0]))
    for s, a in ((.8, .55), (2.2, .8), (7, 1.1)): n = F(Image.fromarray((rng.random((size[1], size[0]))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(s))); n -= n.mean(); o += n/n.std()*a
    return Image.fromarray((np.array(col, float) + (o*t/2)[..., None]).clip(0, 255).astype('uint8'))
def fshape(im, draw, col, seed=3, sh=95):   # قطعة جوخ
    k = Image.new('L', (im.width*Q, im.height*Q), 0); draw(ImageDraw.Draw(k), Q); k = k.resize(im.size, Image.LANCZOS)
    s = Image.new('L', im.size, 0); s.paste(k, (3, 6)); im.paste((50, 42, 34), (0, 0), s.filter(ImageFilter.GaussianBlur(6)).point(lambda v: v*sh//255)); im.paste(felt(im.size, col, seed), (0, 0), k)

def l3():   # أقف إذا سمعت: أربعة كراسٍ متباعدة، وفوقها بطاقة الحرف وبطاقة صورة
    c = op(A + 'base/command-chairs.webp').resize((1200, 900), Image.LANCZOS); a = F(c); cut = 600; up = 900-cut; col = a[4:40].mean(0)
    col = np.stack([np.convolve(np.pad(col[:, i], 60, 'edge'), np.ones(121)/121, 'valid') for i in range(3)], -1)
    rng = np.random.default_rng(1); wall = col[None] + rng.normal(0, .8, (up+60, 1200, 1)); out = np.zeros((900, 1200, 3)); out[up:] = a[:cut]; out[:up] = wall[:up]
    g = np.linspace(0, 1, 60)[:, None, None]; out[up:up+60] = out[up:up+60]*g + wall[up:]*(1-g); im = Image.fromarray(out.clip(0, 255).astype('uint8'))
    line(im, lambda d, q: d.line([(240*q, 62*q), (960*q, 62*q)], fill=(150, 120, 92, 255), width=5*q))
    card(im, 760, 200, 236, 250, shadow=60); photo(im, 'rumman', 440, 200, 212, shadow=60)
    for x in (760, 440): peg(im, x, 44, 62)
    save(im, 'lisani-lesson3')
def words3(im, y=0): card(im, 600, 735, 400, 170)
def l4():
    im = table()
    for x in (945, 600, 255): card(im, x, 370, 300, 400)
    words3(im); save(im, 'lisani-lesson4')
def l6():
    im = table()
    wood = op(A + 'base/letter-train.webp').crop((1240, 545, 1370, 650)).resize((250, 250), Image.BICUBIC)
    for i, x in enumerate((858, 600, 342)):
        s = Image.new('L', im.size, 0); ImageDraw.Draw(s).rounded_rectangle([x-122, 285, x+142, 556], 16, fill=125); im.paste((58, 46, 38), (0, 0), s.filter(ImageFilter.GaussianBlur(14)))
        k = Image.new('L', (250*Q, 250*Q), 0); ImageDraw.Draw(k).rounded_rectangle([0, 0, 250*Q-1, 250*Q-1], 16*Q, fill=255); k = k.resize((250, 250), Image.LANCZOS)
        fr = Image.fromarray((F(wood.crop((0, 0, 250, 80)))*np.linspace(.80, .62, 80)[:, None, None]).clip(0, 255).astype('uint8')); kf = Image.new('L', (250*Q, 80*Q), 0); ImageDraw.Draw(kf).rounded_rectangle([0, -40*Q, 250*Q-1, 80*Q-1], 14*Q, fill=255); im.paste(fr, (x-125, 455), kf.resize((250, 80), Image.LANCZOS))   # وجه المكعّب الأماميّ
        w = F(wood.rotate(180*(i % 2))); yy, xx = np.mgrid[:250, :250]; e = np.minimum.reduce([yy, xx, 249-yy, 249-xx]); w = w*(1+.10*np.exp(-np.minimum(yy, xx)/5.)-.20*np.exp(-np.minimum(249-yy, 249-xx)/6.))[..., None]
        im.paste(Image.fromarray(w.clip(0, 255).astype('uint8')), (x-125, 235), k); card(im, x, 360, 184, 184, shadow=30, dy=2, bl=3)
    words3(im); save(im, 'lisani-lesson6')
def l8():
    im = table(False); cx = (985, 600, 215)
    for i, x in enumerate(cx):
        card(im, x, 300, 340, 380)
        for j in (1, 0, -1): ring(im, x+j*105, 455, 25)
        peg(im, x+(1, 0, -1)[i]*105, 470, 150); card(im, x, 760, 190, 150)
    save(im, 'lisani-lesson8')
def l10():
    im = table(False); cx = (985, 600, 215); dx = (62, 0, -62)
    for i, x in enumerate(cx):
        card(im, x, 320, 344, 300); dash(im, x+dx[i], 320, 116, 160)
    card(im, cx[0]+dx[0], 320, 116, 160, col=(236, 226, 205), shadow=60, dy=4, bl=5)
    for x in cx[1:]: card(im, x, 680, 116, 160, col=(236, 226, 205))
    save(im, 'lisani-lesson10')
def piece(im, x, y, w, h, L, R):   # قطعة تركيب: L بروزٌ في اليسار، R تجويفٌ في اليمين
    def f(d, q):
        r = lambda a, b, c, e, v: d.rounded_rectangle([a*q, b*q, c*q, e*q], 8*q, fill=v)
        r(x-w/2, y-h/2, x+w/2, y+h/2, 255)
        if L: d.rectangle([(x-w/2-16)*q, (y-13)*q, (x-w/2+2)*q, (y+13)*q], fill=255); d.ellipse([(x-w/2-46)*q, (y-23)*q, (x-w/2-2)*q, (y+23)*q], fill=255)
        if R: d.rectangle([(x+w/2-17)*q, (y-15)*q, (x+w/2+2)*q, (y+15)*q], fill=0); d.ellipse([(x+w/2-48)*q, (y-25)*q, (x+w/2-2)*q, (y+25)*q], fill=0)
    shape(im, f, (240, 232, 214), dy=5, bl=6)
def l12():
    im = table()
    for y, g in ((205, 3), (450, 3), (705, 78)):
        for i in (1, 0, -1): piece(im, 620+i*(225+g), y, 225, 200, i > -1, i < 1)
    save(im, 'lisani-lesson12')
def l9():
    im = felt((1200, 900), (240, 230, 208), 5, 7); X = (1035, 745, 455, 165)
    for x in X:
        fshape(im, lambda d, q: d.rounded_rectangle([(x-9)*q, 330*q, (x+9)*q, 860*q], 6*q, fill=255), (122, 140, 62), 8)
        for s, y in ((1, 640), (-1, 700)): fshape(im, lambda d, q: d.polygon([((x+s*(6+110*t))*q, (y-46*t+v*30*math.sin(math.pi*t))*q) for v in (1, -1) for t in (np.linspace(0, 1, 40) if v > 0 else np.linspace(1, 0, 40))], fill=255), (143, 160, 78), 9)
    fshape(im, lambda d, q: d.polygon([(0, 900*q)] + [(i*q, (815+14*math.sin(i/95)+8*math.sin(i/37))*q) for i in range(0, 1201, 6)] + [(1200*q, 900*q)], fill=255), (104, 124, 48), 4)
    for x, w, col in zip(X, ('hadiqa', 'hamama', 'hisan', 'hut'), ((214, 128, 104), (224, 178, 92), (199, 142, 150), (214, 128, 104))):
        fshape(im, lambda d, q: [d.ellipse([(x+88*math.cos(i*math.pi/4)-44)*q, (255+88*math.sin(i*math.pi/4)-44)*q, (x+88*math.cos(i*math.pi/4)+44)*q, (255+88*math.sin(i*math.pi/4)+44)*q], fill=255) for i in range(8)] + [d.ellipse([(x-90)*q, 165*q, (x+90)*q, 345*q], fill=255)], col, 6)
        k = Image.new('L', (600, 600), 0); ImageDraw.Draw(k).ellipse([0, 0, 599, 599], fill=255); fshape(im, lambda d, q: d.ellipse([(x-88)*q, 167*q, (x+88)*q, 343*q], fill=255), (250, 247, 240), 2, 40)
        im.paste(op(WD + w + '.webp').resize((160, 160), Image.LANCZOS), (x-80, 175), k.resize((160, 160), Image.LANCZOS))
    save(im, 'lisani-lesson9')
def shade(im, box, k, f):   # يلوّن داخل القناع بدالّة f(yy, xx) على الصندوق
    x0, y0, x1, y1 = box; yy, xx = np.mgrid[y0:y1, x0:x1].astype(float); a = f(yy, xx); im.paste(Image.fromarray(a.clip(0, 255).astype('uint8')), (x0, y0), k.crop(box))
def mask(im, draw): k = Image.new('L', (im.width*Q, im.height*Q), 0); draw(ImageDraw.Draw(k), Q); return k.resize(im.size, Image.LANCZOS)
def cast(im, k, dx=5, dy=10, bl=10, a=100): s = Image.new('L', im.size, 0); s.paste(k, (dx, dy)); im.paste((54, 44, 36), (0, 0), s.filter(ImageFilter.GaussianBlur(bl)).point(lambda v: v*a//255))
def grain(shape_, seed=2, s=1.0, t=1.0): n = F(Image.fromarray((np.random.default_rng(seed).random(shape_)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(s))); n -= n.mean(); return n/n.std()*t
def ball(im, x, y, r, seed=1):   # كرة جوخ
    k = mask(im, lambda d, q: d.ellipse([(x-r)*q, (y-r)*q, (x+r)*q, (y+r)*q], fill=255)); cast(im, k, 4, 9, 8, 110); b = (int(x-r-2), int(y-r-2), int(x+r+3), int(y+r+3))
    def f(yy, xx):
        u, v = (xx-x)/r, (yy-y)/r; z = np.sqrt(np.clip(1-u*u-v*v, 0, 1)); l = .50+.62*np.clip(-.42*u-.55*v+.72*z, 0, 1); return np.array([193, 96, 66.])*(l + grain(u.shape, seed, 1.2, .035))[..., None]
    shade(im, b, k, f)
def l5m():   # كرتونة العشرة: تسع كراتٍ وخانةٌ فارغة، والكرة العاشرة بجانبها
    im = table(); X0, Y0, st = 600, 560, 172
    k = mask(im, lambda d, q: d.rounded_rectangle([(X0-2.5*st-22)*q, (Y0-st-22)*q, (X0+2.5*st+22)*q, (Y0+st+22)*q], 40*q, fill=255)); cast(im, k, 6, 14, 14, 120)
    G = np.array([176, 170, 160.]); shade(im, (0, 0, 1200, 900), k, lambda yy, xx: G*(1.02-.0001*(yy-400)+grain(yy.shape, 5, 1.6, .02)+grain(yy.shape, 6, 6, .012))[..., None])
    e = mask(im, lambda d, q: d.rounded_rectangle([(X0-2.5*st-14)*q, (Y0-st-14)*q, (X0+2.5*st+14)*q, (Y0+st+14)*q], 34*q, outline=255, width=4*q)); im.paste((205, 200, 190), (0, 0), e.filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: v*160//255))
    for j in (0, 1):
        for i in range(5):
            x, y, r = X0+(i-2)*st, Y0+(j-.5)*st, 74; c = mask(im, lambda d, q: d.ellipse([(x-r)*q, (y-r)*q, (x+r)*q, (y+r)*q], fill=255))
            def f(yy, xx): u, v = (xx-x)/r, (yy-y)/r; d2 = np.sqrt(u*u+v*v); return G*(.50+.34*np.clip(d2, 0, 1)**2.2+.22*np.clip(.5*u+.7*v, -.6, 1)+grain(u.shape, 7, 1.5, .02))[..., None]
            shade(im, (int(x-r-2), int(y-r-2), int(x+r+3), int(y+r+3)), c, f)
            ring_ = mask(im, lambda d, q: d.ellipse([(x-r-2)*q, (y-r-2)*q, (x+r+2)*q, (y+r+2)*q], outline=255, width=4*q)); im.paste((214, 209, 200), (0, 0), ring_.filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: v*170//255))
            if not (i == 0 and j == 1): ball(im, x, y-3, 57, i+5*j)
    ball(im, 72, 800, 57, 11)
    for x in (735, 465): card(im, x, 215, 210, 220)
    save(im, 'maharati-lesson5')
def clip(im, x, y, h=66):   # مشبك ورقٍ معدنيّ
    p = lambda a: [(x+u*h/66, y+v*h/66) for u, v in a]
    def arc(cx, cy, r, a, b): return [(cx+r*math.cos(math.radians(t)), cy+r*math.sin(math.radians(t))) for t in np.linspace(a, b, 14)]
    P = p([(-7, 16)] + [(-7, -18)] + arc(0, -20, 7, 180, 360) + arc(-2, 24, 9, 0, 180) + arc(-1, -24, 11, 180, 360) + [(10, 18)])
    for c, dx, w in (((60, 50, 44, 120), 2, 6), ((128, 128, 130, 255), 0, 5), ((222, 222, 224, 255), -1, 2)): line(im, lambda d, q: d.line([((a+dx)*q, (b+dx)*q) for a, b in P], fill=c, width=w*q, joint='curve'))
def l7():   # صيد الصاد: بطاقاتٌ عليها مشابك معدنيّة على قماشٍ أزرق، وصنّارةٌ في خيطها مغناطيس
    im = table(False); pond = lambda d, q: d.polygon([((560+505*math.cos(t)*(1+.03*math.sin(3*t)))*q, (505+345*math.sin(t)*(1+.05*math.cos(2*t)))*q) for t in np.linspace(0, 2*math.pi, 200)], fill=255)
    fshape(im, pond, (126, 160, 178), 4, 80)
    for w, x, y, a in (('sakhra', 330, 390, -5), ('sarukh', 610, 330, 4), ('saqr', 360, 660, 5), ('sahn', 660, 640, -4)):
        t = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); c = Image.new('RGB', (300, 300), (248, 244, 236)); ph = op(WD+w+'.webp').resize((168, 168), Image.LANCZOS); c.paste(ph, (66, 76)); clip(c, 150, 64, 50)
        k = Image.new('L', (900, 900), 0); ImageDraw.Draw(k).rounded_rectangle([54*3, 32*3, 246*3, 256*3], 15, fill=255); c.putalpha(k.resize((300, 300), Image.LANCZOS)); c = c.resize((900, 900), Image.LANCZOS).rotate(a, Image.BICUBIC).resize((300, 300), Image.LANCZOS)
        s = Image.new('L', im.size, 0); s.paste(c.getchannel('A'), (x-147, y-143)); im.paste((40, 50, 58), (0, 0), s.filter(ImageFilter.GaussianBlur(7)).point(lambda v: v*90//255)); im.paste(c, (x-150, y-150), c)
    A0, B0 = (1130, 850), (900, 130); L = math.dist(A0, B0); n = ((B0[1]-A0[1])/L, -(B0[0]-A0[0])/L)
    k = mask(im, lambda d, q: d.line([(A0[0]*q, A0[1]*q), (B0[0]*q, B0[1]*q)], fill=255, width=20*q)); cast(im, k, 9, 14, 8, 105)
    shade(im, (860, 100, 1200, 880), k, lambda yy, xx: np.array([206, 164, 116.])*(1.05-.42*(((xx-A0[0])*n[0]+(yy-A0[1])*n[1])/11)**2*.6+grain(yy.shape, 3, 2.5, .03))[..., None])
    St = [(903, 138), (880, 170), (850, 230), (832, 300), (826, 370), (812, 440)]; T = np.linspace(0, 1, 60); St = [(np.interp(t*5, range(6), [p[0] for p in St]), np.interp(t*5, range(6), [p[1] for p in St])) for t in T]
    for c, dx, w in (((50, 42, 36, 90), 4, 5), ((238, 230, 214, 255), 0, 5)): line(im, lambda d, q: d.line([((a+dx)*q, (b+dx)*q) for a, b in St], fill=c, width=w*q, joint='curve'))
    for r, col, dy in ((36, (120, 46, 36), 5), (36, (190, 66, 50), 0)):
        k = mask(im, lambda d, q: d.ellipse([(812-r)*q, (470-r+dy)*q, (812+r)*q, (470+r+dy)*q], fill=255)); (dy and cast(im, k, 4, 9, 7, 110)); shade(im, (770, 425, 855, 520), k, lambda yy, xx: np.array(col, float)*(1.05-.004*((xx-812)+(yy-470)))[..., None])
    line(im, lambda d, q: d.ellipse([795*q, 453*q, 829*q, 487*q], outline=(226, 150, 134, 200), width=2*q))
    card(im, 140, 160, 200, 210)
    save(im, 'lisani-lesson7')
def l5():   # كيس الصور: كيس قماشٍ تطلّ منه بطاقة، وتحت بطاقة الحرف ما يبدأ به، وصورةٌ جانبًا
    im = table(False); cx = 905
    photo(im, 'faras', cx-55, 235, 180); photo(im, 'nakhla', cx+58, 270, 160)
    bag = lambda d, q: d.polygon([(a*q, b*q) for a, b in [(cx-165+330*t, 330+10*math.sin(t*22)) for t in np.linspace(0, 1, 60)]] + [(a*q, b*q) for a, b in [(cx+165-36*math.sin(math.pi/2*t), 330+95*t) for t in np.linspace(0, 1, 20)]] + [((cx+math.copysign(abs(math.cos(t))**.7, math.cos(t))*215)*q, (600+math.sin(t)*(250 if math.sin(t) > 0 else 180))*q) for t in np.linspace(-1.1, math.pi+1.1, 90)] + [(a*q, b*q) for a, b in [(cx-165+36*math.sin(math.pi/2*(1-t)), 425-95*t) for t in np.linspace(0, 1, 20)]], fill=255)
    k = mask(im, bag); cast(im, k, 8, 16, 14, 125); b = linen(1200, 900)
    def f(yy, xx):
        u = (xx-cx)/215; v = (yy-430)/420; o = np.array([188, 104, 78.])[None, None]*(1.06-.30*u*u-.16*np.clip(v, 0, 1)**2)[..., None]
        w = np.exp(-np.clip(np.abs(yy-425)-8, 0, None)/75.); o = o*(1+.13*w*np.sin(u*17+.8*np.sin(yy/60))+.05*np.sin(u*6+yy/110)*np.clip(v, 0, 1))[..., None]; return o + b[..., :]*1.25
    shade(im, (0, 0, 1200, 900), k, f)
    for c, dy, w in (((70, 40, 30, 130), 4, 11), ((236, 224, 200, 255), 0, 10)): line(im, lambda d, q: d.line([((cx-130+260*t)*q, (425+dy+9*math.sin(math.pi*t))*q) for t in np.linspace(0, 1, 40)], fill=c, width=w*q, joint='curve'))
    for s in (1, -1): line(im, lambda d, q: d.line([((cx+s*(10+60*t))*q, (436+90*t-40*t*t)*q) for t in np.linspace(0, 1, 30)], fill=(236, 224, 200, 255), width=9*q, joint='curve'))
    card(im, 350, 190, 230, 240); photo(im, 'fakiha', 235, 480, 176); photo(im, 'farasha', 465, 480, 176); photo(im, 'hut', 350, 765, 150)
    save(im, 'lisani-lesson5')
def l11():   # كشّاف الذال: صورٌ معلّقة، والضوء على ما يبدأ بالذال
    W0 = F(op(A+'base/command-chairs.webp').resize((1200, 900)).crop((500, 5, 700, 60))).mean((0, 1)); yy, xx = np.mgrid[:900, :1200].astype(float)
    im = Image.fromarray((W0[None, None]*np.array([1, .985, .955]) + grain((900, 1200), 3, 1, .9)[..., None]).clip(0, 255).astype('uint8'))
    card(im, 600, 170, 210, 220, shadow=60)
    for w, x in (('dhahab', 955), ('nakhla', 600), ('dhanab', 245)): photo(im, w, x, 480, 216, shadow=60)
    a = F(im); d = np.sqrt((xx-955)**2+(yy-480)**2); lit = 1/(1+np.exp((d-205)/7)); t = np.clip((830-yy)/150, 0, 1); beam = np.exp(-(((xx-(955+(yy-480)*.12))/(55+150*t))**2)*2.2)*np.clip((yy-560)/120, 0, 1)*np.clip((815-yy)/40, 0, 1)
    m = .82+.24*lit*(1-.12*d/205*lit)+.10*beam*(1-lit); im = Image.fromarray((a*m[..., None]*(1+np.array([.03, .0, -.07])*(lit+.6*beam*(1-lit))[..., None])).clip(0, 255).astype('uint8'))
    c0 = 1000
    for y0, y1, r, col in ((838, 905, 34, (74, 86, 70)), (792, 842, 50, (92, 106, 84)), (786, 798, 54, (190, 186, 176))):
        k = mask(im, lambda d_, q: d_.rounded_rectangle([(c0-r)*q, y0*q, (c0+r)*q, (y1+(20 if y1 > 900 else 0))*q], 6*q, fill=255)); cast(im, k, 6, 6, 9, 90)
        shade(im, (c0-r-3, y0-3, c0+r+4, min(900, y1+3)), k, lambda y_, x_: np.array(col, float)*(1.18-.75*((x_-c0+.3*r)/r)**2*.6)[..., None])
    line(im, lambda d_, q: d_.ellipse([(c0-48)*q, 778*q, (c0+48)*q, 798*q], fill=(255, 246, 214, 255)))
    save(im, 'lisani-lesson11')
for f in sys.argv[1:] or ('l3', 'l4', 'l5', 'l6', 'l7', 'l8', 'l9', 'l10', 'l11', 'l12', 'l5m'): globals()[f](); print(f)
