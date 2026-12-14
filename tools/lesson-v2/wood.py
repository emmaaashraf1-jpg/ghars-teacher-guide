"""أدوات تركيب مشتركة: قماش الكتّان، والظلّ، والمجسّمات الأربعة الخشبيّة المرسومة حسابيًّا (مكعّب · هرم · مخروط · كرة)."""
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
A='assets/lesson-v2/act/'
op=lambda p:Image.open(p).convert('RGB')
F=lambda im:np.asarray(im,float)
def linen(w,h):
    a=F(op(A+'base/letter-basket.webp').crop((8,700,560,1080))); b=np.concatenate([a,a[:,::-1]],1); b=np.concatenate([b,b[::-1]],0)
    n=np.tile(b,(h//b.shape[0]+1,w//b.shape[1]+1,1))[:h,:w]
    low=F(Image.fromarray(n.astype('uint8')).filter(ImageFilter.GaussianBlur(60))); return n-low
def ground(top):
    """الجزء العلويّ من الصينيّة كما هو، ويمتدّ القماش تحتها مكان الظرفين"""
    im=F(op(A+'base/arkan-letters.webp')); H,W,_=im.shape; m=im[940:1070,600:830].mean((0,1)); k=linen(W,H)+m
    g=np.clip((np.arange(H)-top+26)/26,0,1)[:,None,None]; return Image.fromarray((im*(1-g)+k*g).clip(0,255).astype('uint8'))
def drop(im,x,y,w,h,blur=9,a=80):
    s=Image.new('L',im.size,0); ImageDraw.Draw(s).rectangle((x-w/2+3,y-h/2+8,x+w/2+5,y+h/2+9),fill=a); im.paste((60,48,40),(0,0),s.filter(ImageFilter.GaussianBlur(blur)))
def solids(W=1448,H=1086,q=2):
    w,h=W*q//2,H*q//2; y,x=np.mgrid[:h,:w]; u=(x-w/2)/(w/2)*4.15; v=-(y-h/2)/(w/2)*4.15
    ca,sa=np.cos(.62),np.sin(.62); D=np.array([0,-sa,-ca]); U=np.array([0,ca,-sa]); P=np.stack([u,0*u,0*u],-1)+v[...,None]*U-D*12
    cen=[2.95,.98,-.98,-2.95]
    def rot(p,a): c,s=np.cos(a),np.sin(a); return np.stack([c*p[...,0]+s*p[...,2],p[...,1],-s*p[...,0]+c*p[...,2]],-1)
    def sdf(p):
        o=[]
        a=rot(p-np.array([cen[0],.58,0]),.62); d=np.abs(a)-.55; o.append(np.linalg.norm(np.maximum(d,0),axis=-1)+np.minimum(d.max(-1),0)-.03)
        a=rot(p-np.array([cen[1],0,0]),.62); hh,b=1.35,.74; n=np.hypot(hh,b); sl=((np.maximum(np.abs(a[...,0]),np.abs(a[...,2]))-b)*hh+a[...,1]*b)/n; o.append(np.maximum(sl,-a[...,1]+.0)-.02)
        a=p-np.array([cen[2],0,0]); hh,b=1.45,.68; n=np.hypot(hh,b); o.append(np.maximum(((np.hypot(a[...,0],a[...,2])-b)*hh+a[...,1]*b)/n,-a[...,1])-.02)
        o.append(np.linalg.norm(p-np.array([cen[3],.66,0]),axis=-1)-.66); return np.stack(o,-1)
    p=P.reshape(-1,3); t=np.full(len(p),8.5); act=np.arange(len(p))
    for _ in range(110):
        d=np.minimum(sdf(p[act]+t[act,None]*D).min(-1),p[act,1]+t[act]*D[1]); t[act]+=d*.85; act=act[(d>.0015)]
        if not len(act): break
    X=p+t[:,None]*D; s=sdf(X); hit=(s.min(-1)<.012)&(X[:,1]>.004); Lg=np.array([-.55,1.5,.62]); Lg/=np.linalg.norm(Lg)
    e=.004; g=lambda q:sdf(q).min(-1); N=np.stack([g(X+e*np.eye(3)[i])-g(X-e*np.eye(3)[i]) for i in range(3)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9; N[~hit]=(0,1,0)
    sh=np.ones(len(p)); tt=np.full(len(p),.03); O=X+N*.02
    for _ in range(44):
        d=g(O+tt[:,None]*Lg); sh=np.minimum(sh,9*np.maximum(d,0)/tt); tt+=np.clip(d,.02,.3)
    ao=np.clip(1-sum((k*.11-g(X+N*k*.11))/2**k*2.2 for k in(1,2,3)),.25,1)
    nl=np.clip(N@Lg,0,1); rng=np.random.default_rng(4); gr=X[:,1]*9+X[:,0]*1.6+np.sin(X[:,0]*5+X[:,1]*3)*.35; wood=np.array([222,188,146.])*(1+.018*np.sin(gr*5)+.012*np.sin(gr*17+1))[:,None]
    lit=wood*(.42*ao+.72*nl*(.25+.75*sh))[:,None]; return lit.reshape(h,w,3),hit.reshape(h,w),(np.clip(.45+.55*sh,0,1)*(.55+.45*ao)).reshape(h,w)
