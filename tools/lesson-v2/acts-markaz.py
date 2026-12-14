"""صور نشاط المركزين (لم تكن لها صور أصلًا)، مركّبة من خلفيّات وصور كلمات موجودة، بلا توليد:
اللغة ١: صينيّة الحروف الستّة وتحتها الصور المتاحة تنتظر الفرز · الرياضيات ١: بطاقات ٥–١٠ وتحت كلٍّ خرزاته · الرياضيات ٢: المجسّمات الأربعة مرسومة حسابيًّا.
الحروف والأعداد والأسماء نصّ فوق الصورة في markaz.py. اللغة ٢: قطار المواضع مرسوم في الصفحة نفسها، بلا صورة."""
from wood import *
def save(im,n): im.resize((1200,round(1200*im.height/im.width)),Image.LANCZOS).save(f'{A}amn-markaz-{n}.webp','WEBP',quality=88,method=6)
# ١) مركز اللغة: الحروف في خاناتها، والصور المتاحة تحتها
im=ground(505)
for i,n in enumerate('hisan saqr nakhla fakiha hut rayhan najm sakhra'.split()):
    x,y=1448-(190+i%4*356),640+i//4*250
    drop(im,x,y,212,212); im.paste((244,239,231),(x-106,y-106,x+106,y+106))
    if n=='najm':
        yy,xx=np.mgrid[:190,:190]; r=np.hypot(xx-95,yy-90)[...,None]; b=np.array([4,24,78.]); g=(np.exp(-(r/6.5)**2)+.5*np.exp(-r/12)).clip(0,1); ph=Image.fromarray((b+(np.array([255,252,240])-b)*g).astype('uint8'))
    else: ph=op(f'assets/lesson-v2/words/{n}.webp').resize((190,190),Image.LANCZOS)
    im.paste(ph,(x-95,y-95))
save(im,'lugha-lesson1')
# ٢) مركز الرياضيات: تحت كلّ عدد خرزاته بعدده تمامًا
im=ground(505); src=op(A+'base/count-strip.webp'); sc=src.width/490; balls=[]
for cx,cy in((74.5,197),(118.5,197),(160,197)):
    r=13*sc; c=src.crop([round(v) for v in(cx*sc-r,cy*sc-r,cx*sc+r,cy*sc+r)]).resize((72,72),Image.LANCZOS); m=Image.new('L',(288,288),0); ImageDraw.Draw(m).ellipse((8,8,280,280),fill=255); balls.append((c,m.resize((72,72),Image.LANCZOS)))
for i,n in enumerate(range(5,11)):
    X=1250-i*210.4
    for k in range(n):
        row,col=divmod(k,2); last=n%2 and k==n-1; x=round(X+(0 if last else 41-col*82)); y=592+row*94
        s=Image.new('L',im.size,0); ImageDraw.Draw(s).ellipse((x-31,y-22,x+37,y+42),fill=95); im.paste((60,48,40),(0,0),s.filter(ImageFilter.GaussianBlur(7)))
        c,m=balls[i%3]; im.paste(c,(x-36,y-36),m)
save(im,'math-lesson1')
# ٣) المجسّمات الأربعة: تتبّع شعاعيّ بسيط لأشكال صحيحة هندسيًّا بلون خشب
W,H=1448,760; col,hit,shd=solids(W,H,4)
base=linen(W*2,H*2); base=F(Image.fromarray((linen(W,H)+np.array([196,181,166])).clip(0,255).astype('uint8')).resize((W*2,H*2),Image.BICUBIC))
col=np.where(hit[...,None],col,base*shd[...,None]); im=Image.fromarray(col.clip(0,255).astype('uint8')).resize((W,H),Image.LANCZOS)
for i in range(4):
    x=round(W/2+[2.95,.98,-.98,-2.95][i]/4.15*W/2); drop(im,x,628,268,96,8,70); im.paste((246,242,235),(x-134,580,x+134,676))
save(im,'math-lesson2')
