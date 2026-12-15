from PIL import Image,ImageOps,ImageFilter,ImageDraw
import numpy as np, subprocess,io
p='assets/lesson-v2/act/ln-allamni-lesson4.webp'
im=ImageOps.exif_transpose(Image.open('assets/cards/ln-allamni-lesson4-actful.jpg')).convert('RGB')
import sys; sys.path.insert(0,'tools/lesson-v2'); import photos
o,_=photos.grade(np.asarray(im,float)/255); im=Image.fromarray((o*255+.5).astype('uint8'))
# مواضع البطاقات والأسهم (من قصّ 180,330 بمقياس 1.5)
X=[(212,432),(483,703),(752,972),(1022,1242)]; Y=(380,612)
tiles=[im.crop((a,Y[0],b,Y[1])) for a,b in X]; out=im.copy()
m=Image.new('L',tiles[0].size,0); ImageDraw.Draw(m).rectangle((5,5,m.width-6,m.height-6),fill=255); m=m.filter(ImageFilter.GaussianBlur(2.5))
for (a,b),t in zip(X,tiles[::-1]): out.paste(t,(a,Y[0]),m)
import cv2
A=np.asarray(out).copy()
for a,b in((434,481),(705,750),(974,1020)):      # تُمحى الأسهم القديمة وتُرسم بالاتّجاه الصحيح
    hole=np.zeros((64,b-a+12),'uint8'); hole[8:56,6:-6]=255
    A[466:530,a-6:b+6]=cv2.inpaint(A[466:530,a-6:b+6],hole,5,cv2.INPAINT_TELEA)
out=Image.fromarray(A); Z=4
L=Image.new('RGBA',(out.width*Z,out.height*Z)); W_=ImageDraw.Draw(L)
def arrow(x0,x1,y,c):
    W_.polygon([(x*Z,v*Z) for x,v in((x0,y),(x0+17,y-13),(x0+15,y-4),(x1,y-4),(x1,y+4),(x0+15,y+4),(x0+17,y+13))],fill=c)
for a,b in((437,478),(707,748),(976,1017)): arrow(a+1,b+1,500,(70,60,40,90))
L=L.filter(ImageFilter.GaussianBlur(6)); W_=ImageDraw.Draw(L)
for a,b in((437,478),(707,748),(976,1017)): arrow(a,b,498,(112,124,66,255))
L=L.resize(out.size,Image.LANCZOS); out.paste(L,(0,0),L)
print(im.size); out.save(p,quality=85,method=4); out.crop((150,330,1300,680)).save(sys.argv[1])
