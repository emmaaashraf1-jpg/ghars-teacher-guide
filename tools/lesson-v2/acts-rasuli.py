"""صورتا نشاط «قال رسولي». من الأصل tools/lesson-v2/src/act ← assets/lesson-v2/act
- اللقاء الثاني نشاطه «الرسائل»، وصورته كانت صورة المصابيح المكرّرة من الثالث: حلّت رسالتان ورقيّتان محلّ المصابيح.
- اللقاء الرابع: بطاقة اسم أسفل كلّ صدفة."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC='tools/lesson-v2/src/act/amn-rasuli-lesson%d.webp'; OUT='assets/lesson-v2/act/amn-rasuli-lesson%d.webp'
R=np.random.default_rng(3)
def card(im,x,y,w,h,t=0,rad=9,c=(233,229,222)):
    """بطاقة ورق بميلها وظلّها الناعم، والضوء من أعلى اليسار كما في الصورة"""
    k=3; W=H=int((w**2+h**2)**.5)+8
    m=Image.new('L',(W*k,H*k),0); ImageDraw.Draw(m).rounded_rectangle(((W-w)*k/2,(H-h)*k/2,(W+w)*k/2,(H+h)*k/2),rad*k,fill=255)
    m=m.rotate(t,Image.BICUBIC).resize((W,H),Image.LANCZOS); p=(int(x-W/2),int(y-H/2))
    for d,b,a in((10,14,.30),(3,3,.34)):
        s=Image.new('L',im.size,0); s.paste(m.point(lambda v:v*a),(p[0]+d//2,p[1]+d)); im.paste((62,50,38),mask=s.filter(ImageFilter.GaussianBlur(b)))
    g=np.linspace(5,-7,W)[None,:,None]+np.linspace(3,-4,H)[:,None,None]+R.normal(0,1.3,(H,W,1))
    im.paste(Image.fromarray((np.array(c)+g).clip(0,255).astype(np.uint8)),p,m)
def do(n,f):
    im=Image.open(SRC%n).convert('RGB'); f(im); im.save(OUT%n,'WEBP',quality=88,method=6)
def two(im):
    card(im,414,600,412,212,10.4); card(im,858,520,412,212,10.4)
def four(im):
    for x in(187,355,524,695,867,1025): card(im,x,650,148,84)
do(2,two); do(4,four)
