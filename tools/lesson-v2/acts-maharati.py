"""صور أنشطة «مهاراتي» (كانت خمسة لقاءات تتشارك صورة عليها ٣ كرات)، مركّبة بلا توليد:
١–٤: شريط العدّ بعدد كرات الرقم تمامًا وتحته الأرقام من ٠ · ٥: شريطان، تسعٌ وعشر · ٦: قلعة قصاصات من المجسّمات الأربعة وحدها.
الأرقام والأسماء نصّ فوق الصورة في build.py. العدّ من اليمين."""
from wood import *
C0=A+'base/count-strip.webp'; CX=[185,288.5,392,495.5,598,701,803,904.5,1007]; CY=482
save=lambda im,n:im.save(f'{A}amn-maharati-lesson{n}.webp','WEBP',quality=88,method=6)
def strip(a,y0):
    """شريط فارغ بلا دوائر، من الشريط نفسه"""
    s=F(op(C0))[366:586,88:1112].copy(); t=s[40:58].mean(0); b=s[180:194].mean(0); rng=np.random.default_rng(1)
    k=np.linspace(0,1,122)[:,None,None]; x=slice(26,992); s[58:180,x]=(t*(1-k)+b*k+rng.normal(0,.9,(122,s.shape[1],1)))[:,x]
    f=np.ones(s.shape[:2])
    for i in range(10): f[i]*=i/10; f[-1-i]*=i/10; f[:,i]*=i/10; f[:,-1-i]*=i/10
    f=f[...,None]; a[y0:y0+220,88:1112]=s*f+a[y0:y0+220,88:1112]*(1-f)
def count(n):
    a=F(op(C0)).copy(); strip(a,592); Y,X=np.mgrid[-52:53,-52:53]; m=np.clip((52-np.hypot(X,Y))/5,0,1)[...,None]
    src=[a[CY-52:CY+53,round(c)-52:round(c)+53].copy() for c in CX[:3]]
    for i in range(3,n):
        c=round(CX[i]); z=a[CY-52:CY+53,c-52:c+53]; a[CY-52:CY+53,c-52:c+53]=src[i%3]*m+z*(1-m)
    return Image.fromarray(a.clip(0,255).astype('uint8')).transpose(Image.FLIP_LEFT_RIGHT)
save(count(5),1)   # ٦–١٠ صورها أنشطةٌ متنوّعة: acts-varied.py وصورٌ مولّدة
# ٥) تسع كرات ثمّ عشر، ومكان الرقم في أوّل كلّ شريط
a=F(op(C0)).copy(); o=op(C0); strip(a,366); strip(a,592); im=Image.fromarray(a.clip(0,255).astype('uint8')); q=4
R=Image.new('L',(1200*q,900*q),0); d=ImageDraw.Draw(R); P=[(250+k*84,y,k) for y,n in((CY,9),(CY+226,10)) for k in range(n)]
for x,y,k in P: d.ellipse([v*q for v in(x-38.5,y-38.5,x+38.5,y+38.5)],outline=200,width=6)
im.paste((120,104,90),(0,0),R.resize((1200,900),Image.LANCZOS))
Y,X=np.mgrid[:90,:90]; m=Image.fromarray((np.clip((41-np.hypot(X-45,Y-45))/7,0,1)*255).astype('uint8')).resize((76,76),Image.LANCZOS)
for x,y,k in P: c=round(CX[k%3]); im.paste(o.crop((c-45,CY-45,c+45,CY+45)).resize((76,76),Image.LANCZOS),(round(x)-38,y-38),m)
# save(im.transpose(Image.FLIP_LEFT_RIGHT),5)   استُبدلت بـ«كرتونة العشرة»
# ٦) القلعة: قصاصات بحافّة ورقيّة بيضاء، ملصقة على ورق مقوّى
col,hit,_=solids(1448,760,4); H,W=hit.shape; cut={}
for n,cx in zip(('cube','pyramid','cone','sphere'),(2.95,.98,-.98,-2.95)):
    c=round(W/2+cx/4.15*W/2); sl=slice(max(0,c-330),c+330); ys,xs=np.where(hit[:,sl]); p=26
    bx=(xs.min()-p,ys.min()-p,xs.max()+p,ys.max()+p); M=Image.fromarray((hit[:,sl]*255).astype('uint8')).crop(bx); ImageDraw.floodfill(M,(M.width//2,M.height//2),128); M=M.point(lambda v:255*(v==128)) # الجسم وحده بلا نقط شاردة
    E=M.filter(ImageFilter.MaxFilter(27)).filter(ImageFilter.GaussianBlur(4)).point(lambda v:min(255,max(0,(v-96)*4)))
    im=Image.new('RGB',M.size,(250,247,241)); im.paste(Image.fromarray(col[:,sl].clip(0,255).astype('uint8')).crop(bx),(0,0),M.filter(ImageFilter.GaussianBlur(1))); cut[n]=(im,E)
def put(im,n,x,y,w):
    """x وسط القصاصة، y قاعدتها"""
    c,e=cut[n]; s=(w,round(w*c.height/c.width)); c=c.resize(s,Image.LANCZOS); e=e.resize(s,Image.LANCZOS); at=(round(x-w/2),round(y-s[1]))
    k=Image.new('L',im.size,0); k.paste(e.point(lambda v:v*95//255),(at[0]+3,at[1]+6)); im.paste((60,48,40),(0,0),k.filter(ImageFilter.GaussianBlur(5))); im.paste(c,at,e)
im=Image.fromarray((linen(1200,900)+np.array([196,186,175])).clip(0,255).astype('uint8')); drop(im,790,450,700,800,14,80)
im.paste((240,234,223),(440,50,1140,850)); Z=790
for x,y,w,n in [(580,800,206,'cube'),(Z,800,206,'cube'),(1000,800,206,'cube'),(580,602,206,'cube'),(1000,602,206,'cube'),(Z,604,230,'pyramid'),(580,408,180,'cone'),(1000,408,180,'cone'),(Z,396,96,'sphere')]: put(im,n,x,y,w)
for (x,y),n in zip(((320,330),(120,330),(320,700),(120,700)),('cube','pyramid','cone','sphere')):
    put(im,n,x,y,{'cube':150,'pyramid':165,'cone':135,'sphere':135}[n]); drop(im,x,y+62,160,56,6,60); im.paste((246,242,235),(x-80,y+34,x+80,y+90))
save(im,6)
