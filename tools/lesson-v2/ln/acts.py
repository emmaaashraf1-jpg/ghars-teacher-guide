# -*- coding: utf-8 -*-
"""صور أنشطة «الليل والنهار»: تهدئة الإضاءة ثمّ التصحيح. من جذر المشروع: python -X utf8 tools/lesson-v2/ln/acts.py [أسماء…]
المصحف يُرفع من بين أدوات اللعب · الأعداد والقطار من اليمين · جيبان لا ثلاثة · مصابيح آداب المساء الستّة."""
import sys,os
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFilter
sys.path.insert(0,'tools/lesson-v2'); import photos
def src(n):
    o,_=photos.grade(np.asarray(Image.open(f'assets/cards/ln-{n}-actful.jpg').convert('RGB'),float)/255); return (o*255+.5).astype('uint8')
def rect(b,r=0):
    m=np.zeros((1050,1400),'uint8'); cv2.rectangle(m,b[:2],b[2:],255,-1); return m
def poly(*p): m=np.zeros((1050,1400),'uint8'); cv2.fillPoly(m,[np.array(p,'int32')],255); return m
def sat(A,m,t=26,g=9):   # الرسم الملوّن وظلّه داخل كرت أبيض
    v=A.astype(int); k=((v.max(2)-v.min(2)>t)|(v.min(2)<170)).astype('uint8')*255
    return cv2.dilate(k&m,np.ones((g,g),'uint8'))&m
def erase(A,m,tex=None,bad=None,s=12,f=2.5,ts=0):
    """يمحو ما تحت القناع: الإضاءة تُستكمل من حوله، والملمس من رقعة سليمة مجاورة"""
    V=((m==0)&((bad==0) if bad is not None else True)).astype('float32'); F=A.astype('float32')
    w=cv2.GaussianBlur(V,(0,0),s)+1e-5; low=cv2.GaussianBlur(F*V[...,None],(0,0),s)/w[...,None]
    q=8; sm=cv2.resize(low,(175,132),interpolation=cv2.INTER_AREA); hm=(cv2.resize(w,(175,132))<.3).astype('uint8')*255
    sm=cv2.inpaint(sm.clip(0,255).astype('uint8'),hm,6,cv2.INPAINT_TELEA).astype('float32'); sm=cv2.GaussianBlur(sm,(0,0),1.5)
    L=cv2.resize(sm,(1400,1050),interpolation=cv2.INTER_CUBIC)
    if tex:
        x0,y0,x1,y1=tex; t=F[y0:y1,x0:x1]; t=t-cv2.GaussianBlur(t,(0,0),ts or s); h,w_=t.shape[:2]
        t=np.vstack([np.hstack([t,t[:,::-1]]),np.hstack([t[::-1],t[::-1,::-1]])]); L=L+np.tile(t,(1050//(2*h)+1,1400//(2*w_)+1,1))[:1050,:1400]
    a=cv2.GaussianBlur(m.astype('float32')/255,(0,0),f)[...,None]; a=np.maximum(a,(m[...,None]/255.)*(a>.5))
    return (F*(1-a)+L*a).clip(0,255).astype('uint8')
def paste(A,t,x,y,f=6):
    h,w=t.shape[:2]; m=np.zeros((h,w),'float32'); m[f:-f,f:-f]=1; m=cv2.GaussianBlur(m,(0,0),f/2.2)[...,None]
    A[y:y+h,x:x+w]=(A[y:y+h,x:x+w]*(1-m)+t*m).astype('uint8')
def kitabi1():
    A=src('kitabi-lesson1'); mat=poly((140,540),(150,522),(330,518),(352,500),(362,440),(375,415),(700,405),(700,800),(90,800))
    rehal=poly((360,150),(700,150),(700,420),(440,400),(395,390),(380,330))
    book=poly((70,262),(90,248),(325,246),(340,300),(366,445),(352,490),(325,512),(140,520),(120,545),(88,545))
    A=erase(A,book&~mat&~rehal,(5,560,100,700),cv2.dilate(mat|rehal,np.ones((9,9),'uint8')),s=14)
    for b in((440,408,650,480),(742,412,945,490)): A=erase(A,rect(b),s=5)
    return A
def kitabi4():
    A=src('kitabi-lesson4'); return erase(A,poly((1030,340),(1355,330),(1399,480),(1399,715),(1105,715),(1068,640)),(1180,700,1395,1040),poly((900,440),(1022,450),(1062,520),(1130,900),(1100,1049),(900,1049)),s=22,ts=5)
def kitabi5():
    A=src('kitabi-lesson5')[:,::-1].copy(); X=lambda a,b:(1400-b,1400-a)
    cut=lambda a,b,y0,y1:A[y0:y1,slice(*X(a,b))].copy()
    loco=cut(30,307,596,818); cars=[cut(a,a+250,668,813) for a in(324,586,848,1110)]
    A=erase(A,poly((34,655),(1055,655),(1055,590),(1352,590),(1372,700),(1380,826),(26,826)),(60,835,330,975),255-poly((52,560),(1352,560),(1380,960),(16,960)),s=16)
    Z=lambda t,w,h:cv2.resize(t,(w,h),interpolation=cv2.INTER_AREA)
    cv2.rectangle(A,(60,722),(1160,735),tuple(int(c) for c in loco[-60,60]),-1)
    paste(A,Z(loco,236,208),1130,610,4)
    for i in range(6): paste(A,Z(cars[i%3 if i<3 else (i+1)%3],172,145),950-i*181,672,4)
    return A
def maharati():
    A=src('maharati-lesson1'); a,c=A[398:992,146:520].copy(),A[398:992,936:1310].copy(); paste(A,c,146,398,12); paste(A,a,936,398,12); return A
def ohb1():
    A=src('ohb-lesson1')
    for b in((238,655,489,914),(590,650,805,914),(922,650,1163,914)): A=erase(A,sat(A,rect(b)),s=5,f=1.2)
    return A
def ohb2():
    A=src('ohb-lesson2'); L,R=A[466:768,172:428].copy(),A[466:768,676:938].copy()
    A=erase(A,rect((172,466,938,768)),(200,420,900,460),s=14)
    paste(A,L,252,466,5); paste(A,R,598,466,5)
    for x,y in((1071,422),(1240,472),(1068,599),(1238,651),(1068,786),(1235,817)):
        m=np.zeros((1050,1400),'uint8'); cv2.circle(m,(x,y),80,255,-1); A=erase(A,sat(A,m,20,11),s=5,f=1.2)
    return A
def adab1():
    A=src('lisani-lesson2'); A=erase(A,rect((508,382,882,900)),(150,590,505,960),rect((0,0,1399,372)),s=34,f=14,ts=12); im=Image.fromarray(A).convert('RGBA'); Z=4
    for j in range(2):
        for i in range(3):
            x,y,w,h=LAMP[j*3+i]; T=Image.new('RGBA',((w+60)*Z,(h+60)*Z)); d=ImageDraw.Draw(T); p=lambda *q:[(30+a*w)*Z if k%2==0 else (30+a*h)*Z for k,a in enumerate(q)]
            green,gold=((47,93,76,255),(201,154,74,255))
            def shape(c):
                d.ellipse(p(.42,0,.58,.13),outline=c,width=5*Z); d.pieslice(p(.2,.10,.8,.50),180,360,fill=c)
                d.rounded_rectangle(p(.12,.25,.88,.33),5*Z,fill=c); d.rounded_rectangle(p(.05,.31,.95,.90),16*Z,fill=c); d.rounded_rectangle(p(.12,.88,.88,1),6*Z,fill=c)
            shape((60,45,30,120)); sh=T.filter(ImageFilter.GaussianBlur(7*Z)); T=Image.new('RGBA',T.size); d=ImageDraw.Draw(T); shape(green if (i+j)%2==0 else gold)
            d.rounded_rectangle(p(.11,.355,.89,.855),10*Z,fill=(253,250,243,255))
            for t,o in((sh,(5,9)),(T,(0,0))): t=t.resize((w+60,h+60),Image.LANCZOS); im.alpha_composite(t,(x-30+o[0],y-30+o[1]))
    return np.asarray(im.convert('RGB'))
LAMP=[(945-i*320,392+j*272,236,258) for j in range(2) for i in range(3)]
D={'kitabi-lesson1':kitabi1,'kitabi-lesson4':kitabi4,'kitabi-lesson5':kitabi5,'maharati-lesson1':maharati,'ohb-lesson1':ohb1,'ohb-lesson2':ohb2,'adab-lesson1':adab1}
if __name__=='__main__':
    for n in sys.argv[1:] or D: Image.fromarray(D[n]()).save(f'assets/lesson-v2/act/ln-{n}.webp',quality=85,method=4); print(n)
