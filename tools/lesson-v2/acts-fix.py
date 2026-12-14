"""ضبط ثلاث صور أنشطة قبل كتابة الكلام فوقها. من الأصل tools/lesson-v2/src/act ← assets/lesson-v2/act
- المراجعتان: الأرقام تبدأ من اليمين كما يقرأ الطفل العربيّ.
- المراجعة الستّيّة و«لعلّه خير»: بطاقات في الخانات الفارغة ليُرى شكل النشاط وهو يُنفَّذ."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC='tools/lesson-v2/src/act/amn-allamni-%s.webp'; OUT='assets/lesson-v2/act/amn-allamni-%s.webp'
G=np.array([10,92,74],float)
def rd(n): return np.array(Image.open(SRC%n).convert('RGB'))
def wr(n,a): Image.fromarray(a).save(OUT%n,'WEBP',quality=88,method=6)
def digits(a,P,r):
    """P: (س، ص، ميل، نصف قطر القصّ) لكلّ رقم؛ تُمحى الأرقام ثمّ يُرسم كلٌّ في موضع نظيره من الطرف الآخر"""
    cut=[]; m=np.zeros(a.shape[:2],np.uint8)
    for x,y,_,e in P:
        p=a[y-r:y+r,x-r:x+r].astype(float); bg=np.median(p.reshape(-1,3),0)
        al=np.clip(((bg-p)@(bg-G))/((bg-G)@(bg-G)),0,1); al=np.where(al<.22,0,np.clip((al-.22)/.6,0,1))
        yy,xx=np.mgrid[-r:r,-r:r]; al=al*(xx**2+yy**2<(e-2)**2); cut.append(al)
        m[y-r:y+r,x-r:x+r]|=cv2.dilate((al>.02).astype(np.uint8)*255,np.ones((9,9)))
    b=cv2.inpaint(a,m,7,cv2.INPAINT_TELEA).astype(float)
    n=np.random.default_rng(1).normal(0,2.2,b.shape[:2]); n=cv2.GaussianBlur(n,(9,1),0)*2   # عروق خفيفة مكان الرقم الممحوّ
    b+=(n*(m>0))[...,None]
    for (x,y,t,_),(al,(_,_,t0,_)) in zip(P,reversed(list(zip(cut,P)))):
        M=cv2.getRotationMatrix2D((r,r),-(t-t0),1); w=cv2.warpAffine(al,M,(2*r,2*r),flags=cv2.INTER_CUBIC).clip(0,1)[...,None]
        s=b[y-r:y+r,x-r:x+r]; s[:]=s*(1-w)+G*w
    return b.clip(0,255).astype(np.uint8)
def card(im,x,y,w,h,tex,rad=9):
    """بطاقة ورق حقيقيّة الملمس مع ظلّها"""
    k=3; m=Image.new('L',(w*k,h*k),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*k-1,h*k-1),rad*k,fill=255); m=m.resize((w,h),Image.LANCZOS)
    sh=Image.new('L',im.size,0); sh.paste(m.point(lambda v:v*.42),(x-w//2+2,y-h//2+4)); im.paste((70,42,20),mask=sh.filter(ImageFilter.GaussianBlur(4)))
    im.paste(tex.resize((w,h),Image.LANCZOS),(x-w//2,y-h//2),m)
# المراجعة الستّيّة
a=digits(rd('lesson9'),[(145,332,-14,56),(352,189,-7,40),(597,266,0,56),(822,268,0,56),(1050,191,7,40),(1266,337,14,56)],56)
im=Image.fromarray(a); tex=im.crop((1150,590,1340,715)).rotate(90,expand=True)
for x in (98,236,372,507,642,777): card(im,x+220,676,100,132,tex)
wr('lesson9',np.array(im))
# مراجعة المنتصف
wr('midreview',digits(rd('midreview'),[(475,812,0,50),(683,812,0,50),(891,812,0,50),(1104,812,0,50)],50))
# لعلّه خير: عمود «ما كرهناه» كامل، وزوجان مكتملان، والباقي يبحث عنه الطفل
im=Image.fromarray(rd('lesson8')); tL,tR=im.crop((438,352,650,466)),im.crop((830,352,1040,466))
for y in (262,552,692,832): card(im,935,y,212,114,tR)
card(im,543,262,212,114,tL); wr('lesson8',np.array(im))
