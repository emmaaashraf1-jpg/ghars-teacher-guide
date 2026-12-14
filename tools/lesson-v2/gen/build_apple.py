# نسخة تجريبيّة: أعلى ٣ ملاحظات من مراجعة Apple — سلّم الخطوط · شبكة المسافات · التباين
import re
h=open('_boat/allamni-1.html',encoding='utf-8').read()
SC=[14,16,18,20,24,28,36,52]; st=dict(fs=0,sp=0)
def px(v):
    v=v.strip()
    m=re.fullmatch(r'([\d.]+)px',v)
    if m: return float(m[1])
    m=re.fullmatch(r'clamp\(([\d.]+)px,\s*([\d.]+)vw(?:\s*\+\s*[\d.]+\w+)?,\s*([\d.]+)px\)',v)
    if m: return max(float(m[1]),min(float(m[2])*12.8,float(m[3])))
    if re.fullmatch(r'max\(14px,\s*\.?\d*\.?\d*em\)',v): return 14
def fs(m):
    v=px(m[2])
    if v is None or v>60 or v<9: return m[0]
    st['fs']+=1; return f'{m[1]}var(--t{min(SC,key=lambda s:(abs(s-v),-s))})'
MAP={6:8,10:12,14:16,18:16,22:24,26:24,30:32,34:32}
def g(v):
    a=abs(v)
    if a<=2 or a%4==0: return v
    r=MAP.get(a) or max(4,4*int(a/4+.5)); return r if v>0 else -r
def sp(m):
    def q(n):
        v=float(n[1]); w=g(v); st['sp']+=w!=v; return f'{w:g}px'
    return m[1]+re.sub(r'(?<![\w.(])(-?[\d.]+)px',q,m[2])
def css(m):
    s=m[0]
    s=re.sub(r'(font-size:)([^;}!]+)',fs,s)
    s=re.sub(r'(?<![\w-])((?:padding|margin|gap|row-gap|column-gap)(?:-[a-z-]+)?:)([^;}]+)',sp,s)
    return s
h=re.sub(r'<style.*?</style>',css,h,count=1,flags=re.S)
R=':root{'+''.join(f'--t{s}:{s}px;' for s in SC)+'}@media(max-width:760px){:root{--t24:22px;--t28:24px;--t36:28px;--t52:36px}}'
R+=open(__file__.replace('build_apple.py','apple.css'),encoding='utf-8').read()
h=h.replace('</style>',R+'</style>',1)
open('_boat/apple-audit.html','w',encoding='utf-8').write(h); print(st)
