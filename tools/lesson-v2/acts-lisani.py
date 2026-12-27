"""صور أنشطة «لساني عربي» (١٢ لقاءً كانت تتشارك صورتين لا صلة لهما بالحرف):
- الفرديّة «التعرّف على الحرف»: سلّة الحرف، وفي داخلها صور كلماته الأربع، وخارجها صورتان لا تبدآن به.
- الزوجيّة «مواضع الحرف»: قطار المواضع بثلاث عربات، في كلّ عربة بطاقة كلمة ولوحة شكل الحرف (صورة واحدة للستّة).
الحرف والكلمات نصّ فوق الصورة في build.py. «-» = لا صورة للكلمة بعد، وتظهر مكتوبة."""
import numpy as np
from PIL import Image
A='assets/lesson-v2/act/'; W='assets/lesson-v2/words/'
B=[('najm nakhla nahla namla','sahn farasha'),('rayhan rumman reesha raml','najm hut'),('fakiha farasha faras far','nakhla hut'),
   ('sakhra sarukh saqr sahn','namla hadiqa'),('hadiqa hamama hisan hut','najm sakhra'),('dhahab dhiraa dhanab dhubaba','nakhla saqr')]
def word(n,w):
    if n=='najm':   # وهج دائريّ بلا أشعّة متقاطعة
        y,x=np.mgrid[:440,:440]; r=np.hypot(x-220,y-207)[...,None]; b=np.array([2,24,78])+np.linspace(0,14,440)[:,None,None]
        g=np.exp(-(r/15)**2)+.5*np.exp(-r/28)+.12*np.exp(-r/60); im=Image.fromarray((b+(np.array([255,252,240])-b)*g.clip(0,1)).astype(np.uint8))
    else: im=Image.open(W+n+'.webp').convert('RGB')
    return im.resize((w,w),Image.LANCZOS)
def save(im,n): im.resize((1200,900),Image.LANCZOS).save(f'{A}amn-lisani-lesson{n}.webp','WEBP',quality=88,method=6)
for i,(ins,out) in enumerate(B):
    im=Image.open(A+'base/letter-basket.webp').convert('RGB')
    for x,y,n,w in [*zip((1098,857,1098,857),(393,393,638,638),ins.split(),(196,)*4),*zip((436,194),(553,553),out.split(),(188,188))]:
        if n!='-': im.paste(word(n,w),(x-w//2,y-w//2))
    save(im,2*i+1); save(Image.open(A+'base/letter-train.webp').convert('RGB'),2*i+2)
    break   # حرف النون وحده؛ أنشطة بقيّة الحروف صورها من acts-varied.py
