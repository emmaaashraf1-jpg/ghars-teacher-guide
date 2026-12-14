"""صور أنشطة «كتابي المنير» (كانت خمسة لقاءات تتشارك صورة نجمة وجبل وتمرة)، من صورها نفسها بلا توليد:
البطاقات تُفرَّغ من صورها العامّة ليُكتب عليها نصّ نشاط كلّ لقاء من build.py. الترتيب من اليمين."""
from wood import *
import cv2
B=A+'base/kitabi-'; rd=lambda n:F(op(f'{B}{n}.webp')); N=np.random.default_rng(3)
save=lambda a,n:Image.fromarray(F(a).clip(0,255).astype('uint8')).save(f'{A}amn-kitabi-lesson{n}.webp','WEBP',quality=88,method=6)
PAPER=(239,235,227)
def poly(P,f=5):
    q=4; m=Image.new('L',(1200*q,900*q),0); ImageDraw.Draw(m).polygon([(x*q,y*q) for x,y in P],fill=255); return F(m.resize((1200,900),Image.LANCZOS).filter(ImageFilter.GaussianBlur(f/2)))[...,None]/255
def low(a,m,r=24):
    """لون ما حول المساحة ممتدًّا داخلها بلا تفاصيل"""
    s=cv2.resize(cv2.GaussianBlur(a.astype('uint8'),(0,0),3),(300,225),interpolation=cv2.INTER_AREA); k=cv2.dilate((cv2.resize(m[...,0],(300,225))>.02).astype('uint8')*255,np.ones((5,5)))
    return cv2.GaussianBlur(cv2.resize(cv2.inpaint(s,k,5,cv2.INPAINT_TELEA),(1200,900),interpolation=cv2.INTER_CUBIC).astype(float),(0,0),r)
def paper(a,P):
    """بطاقة فارغة: بلون ورق واحد في كلّ الصور"""
    m=poly(P); c=np.array(PAPER,float); Y=np.linspace(1.006,.988,900)[:,None,None]
    return a*(1-m)+(c*Y+N.normal(0,1.1,(900,1200,1)))*m
def wipe(a,P):
    m=poly(P,16); return a*(1-m)+(low(a,m)+linen(1200,900))*m
R=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def card(a,x,y,w,h,c=PAPER,rad=10,ph=None,tilt=0):
    """بطاقة ورق بظلّها، وفيها صورة إن وُجدت"""
    im=Image.fromarray(a.clip(0,255).astype('uint8')); q=3; W,H=int(w*1.3),int(h*1.3); m=Image.new('L',(W*q,H*q),0); ox,oy=(W-w)*q/2,(H-h)*q/2; ImageDraw.Draw(m).rounded_rectangle((ox,oy,ox+w*q,oy+h*q),rad*q,fill=255)
    f=F(Image.new('RGB',(W,H),c))+N.normal(0,1.1,(H,W,1)); f=Image.fromarray(f.clip(0,255).astype('uint8'))
    if ph: f.paste(ph,((W-ph.width)//2,(H-ph.height)//2))
    m=m.rotate(tilt,Image.BICUBIC).resize((W,H),Image.LANCZOS); f=f.rotate(tilt,Image.BICUBIC)
    s=Image.new('L',im.size,0); at=(round(x-W/2),round(y-H/2)); s.paste(m.point(lambda v:v*95//255),(at[0]+3,at[1]+6)); im.paste((60,48,40),(0,0),s.filter(ImageFilter.GaussianBlur(6))); im.paste(f,at,m); return F(im)
# ١–٣) مطابقة زوجين زوجين
a=rd('match')
for y0,y1 in((150,286),(309,446),(468,607),(630,777)):
    for x0,x1 in((571,720),(751,901)): a=paper(a,R(x0,y0,x1,y1))
a=paper(a,[(1028,405),(1160,367),(1190,486),(1058,524)])
for n in(1,2,3): save(a,n)
# ٤ و٥) خمس آيات، وفي الخانة فوق كلٍّ عملها أو معناها · ٧) وفوق كلٍّ صورة المخلوق
RX=[218,413,604,794,984]; CX=[191,403,614,827,1038]
a=wipe(rd('rail'),R(130,675,1100,765))
for x in CX: a=paper(a,R(x-92,414,x+92,644))
r7=a.copy(); p=op(B+'path.webp'); g=op(B+'rail.webp')
for x in RX: a=card(a,x,278,146,116,rad=6)
save(a,4); save(a,5)
def z(im,c=.5):
    """لقطة عرضيّة من صورة البطاقة، c موضعها الرأسيّ"""
    h=round(im.width*104/134); y=round((im.height-h)*c); return im.crop((0,y,im.width,y+h)).resize((134,104),Image.LANCZOS)
sky=z(p.crop((964,234,1097,420))); nd=sky.copy(); t=Image.new('L',(134,104),0); ImageDraw.Draw(t).polygon([(0,0),(134,0),(0,104)],fill=255); nd.paste(z(p.crop((115,234,247,420)),.2),(0,0),t)
for x,f in zip(RX[::-1],(sky,nd,z(g.crop((528,429,701,631)),.75),z(g.crop((105,429,280,631)),.6),z(p.crop((284,234,416,420)),.55))): r7=card(r7,x,278,146,116,rad=6,ph=f)
save(r7,7)
# ٦ و١٠) لوحة المحطّات الستّ وفوقها بطاقاتها
a=rd('path'); X6=[180,350,519,689,860,1030]
for x in X6: a=paper(a,R(x-73,226,x+73,431))
save(a,6); save(a,10)
# ٨) سلّتان، اليمنى خضراء، وأربع بطاقات صفات
a=rd('sort'); Y,X=np.mgrid[:900,:1200]; m=np.clip((1-np.hypot((X-1030)/168,(Y-262)/170))*40,0,1)[...,None]; l=a.mean(2,keepdims=True)
a=a*(1-m)+(a*.35+l*np.array([.84,.98,.74])*.62)*m
for P in([(180,582),(350,516),(394,717),(246,763)],[(372,512),(551,490),(571,712),(403,729)],[(607,514),(815,566),(764,780),(557,714)],[(834,509),(1007,552),(952,765),(786,722)]): a=paper(a,P)
save(a,8)
# ٩) صندوق الغيب وثلاث بطاقات أسئلة
a=wipe(rd('box'),R(700,545,860,745)); a=card(a,664,690,206,262); a=card(a,912,690,206,262); save(a,9)
