"""تهدئة إضاءة صور الأنشطة. python -X utf8 tools/lesson-v2/photos.py <مجلّد الخرج> [أسماء…]  — لا يمسّ الأصول.
كلّ صورة تُقاس صفرة أبيضها هي، فتُصحَّح بقدرها: الهادئة لا تكاد تتغيّر، والأزرق والأخضر يبقيان على حالهما."""
import sys,glob,os
from PIL import Image
import numpy as np
WARM=np.array([1,.972,.93])                      # أبيض الموقع الدافئ، لا أبيض بارد
def grade(v):
    l=v@[.3,.59,.11]; sat=v.max(2)-v.min(2)
    lo,hi=np.percentile(l,[72,97]); m=(l>=lo)&(l<=hi)&(v[...,0]>=v[...,2]-.02)
    m&=sat<=np.percentile(sat[m],55); w=np.median(v[m],0)   # لون المفرش والكروت الفاتحة
    g=WARM*w[0]/w; g=np.clip(g,.8,1.5)**(.85*min(1,.13/max(w[0]-w[2],.01))); g/=g@[.3,.59,.11]
    c=w[0]-w[2]; k=np.clip((c-.05)/.07,0,1)                 # الهادئة أصلًا تُترك
    mx=v.max(2)+1e-6; S=sat/mx
    d=np.where(sat<1e-6,1,sat); H=np.where(mx-1e-6<=v[...,0],60*(v[...,1]-v[...,2])/d,180)   # زاوية اللون للأحمر–الأصفر
    tr=lambda x,a,b,e:np.clip((x-a)/e,0,1)*np.clip((b-x)/e,0,1)
    wood=tr(H,14,42,7)*np.clip((.74-S)/.16,0,1)              # خشب وسلال: برتقاليّ متوسّط التشبّع
    pure=np.clip((S-.58)/.2,0,1)*(1-wood)                    # ليمونة، شمس، أحمر: لون مقصود لا يُمسّ
    o=v*(1+(g-1)*((1-pure)*np.where(H>100,.45,1))[...,None]*k)
    L=(o@[.3,.59,.11])[...,None]; o=L+(o-L)*(1-wood*.42*k)[...,None]
    return np.clip(o,0,1)**(1-.03*k), c
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); n=sys.argv[2:]
    for f in sorted(glob.glob('assets/cards/*-actful.jpg')):
        k=os.path.basename(f)[:-11]
        if n and k not in n: continue
        o,c=grade(np.asarray(Image.open(f).convert('RGB'),float)/255)
        Image.fromarray((o*255+.5).astype('uint8')).save(f'{out}/{k}.webp',quality=85,method=4); print(k,round(c,3))
