"""صورة نشاط «أدب واقتداء» ٢: نشاطه «بطاقات صح/خطأ»، وصورته كانت سلالًا وبطاقات أشياء لا صلة لها به.
الخلفيّة المولَّدة المعتمدة (لوحتان خضراء وحمراء وبطاقات عبارات) + علامتا الصحّ والخطأ؛ والعبارة نصّ فوق البطاقة في build.py."""
from PIL import Image, ImageDraw
im=Image.open('assets/lesson-v2/act/base/right-wrong.webp').convert('RGB'); k=4
m=Image.new('L',(im.width*k,im.height*k),0); d=ImageDraw.Draw(m); q=275/100*k; r=11*q/2
def line(x,y,P):
    P=[(x*k+(a-50)*q,y*k+(b-50)*q) for a,b in P]; d.line(P,fill=255,width=int(2*r),joint='curve')
    for a,b in P: d.ellipse((a-r,b-r,a+r,b+r),fill=255)
line(985,266,[(22,53),(42,73),(78,30)]); line(444,266,[(27,27),(73,73)]); line(444,266,[(73,27),(27,73)])
im.paste((255,253,248),mask=m.resize(im.size,Image.LANCZOS))
im.resize((1200,900),Image.LANCZOS).save('assets/lesson-v2/act/amn-adab-lesson2.webp','WEBP',quality=88,method=6)
