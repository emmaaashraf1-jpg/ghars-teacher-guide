import re,json,sys,html,subprocess
# يقرأ النسخة المحفوظة في git (المنشورة)، لا المسوّدات الجارية في المجلّد
# وحدة «أنا مؤمن» صارت بالتصميم الجديد؛ نصوصها ببنيتها الأصليّة في tools/lesson-v2/src
def src(f):
    for d in ('tools/lesson-v2/src/',''):
        r=subprocess.run(['git','show','HEAD:./'+d+f],capture_output=True)
        if r.returncode==0: return r.stdout.decode('utf-8').replace('\r\n','\n')
    raise FileNotFoundError(f)
U=[('unit-family','نعمة العائلة'),('unit-layl-nahar','الليل والنهار'),('unit-makhluq','أنا مخلوق كرّمني الله'),('unit-maskan','نعمة المسكن'),('unit-mumin','أنا مؤمن')]
tx=lambda x:re.sub(r' ([.،؛:)»])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip())
out=[];files={}
for u,n in U:
    s=src(u+'.html')
    tabs=re.findall(r'<button class="daytab[^"]*" data-d="(\d+)"><span class="d-n">(.*?)</span><span class="d-t">(.*?)</span>',s)
    parts=re.split(r'<div class="daypanel[^"]*"[^>]*id="d(\d+)"',s); D=dict(zip(parts[1::2],parts[2::2])); days=[]
    for d,dn,dt in tabs:
        p=D[d]; order=re.findall(r'<button class="subtab[^"]*" data-s="([^"]+)"',p); L=[]
        for k in order:   # كلّ لقاءٍ في التبويب، ولو اجتمع فيه لقاءان؛ والمنظومة ليست لقاءً يُجهَّز
            m=re.search(r'<div class="subpanel[^"]*" data-s="%s">(.*?)(?=<div class="subpanel|$)'%k,p,re.S)
            for c,sj,h,f in re.findall(r'<div class="day-head" style="--sc:(#\w+)"><span class="subj">(.*?)</span><h2>(.*?)</h2><a class="open" href="([^"]+)"',m[1] if m else ''):
                if k=='9' and tx(sj)=='منظومة الوحدة': continue
                L.append([tx(sj),tx(h),f,c]); files[f.split('#')[0]]=1
        days.append([tx(dn),tx(dt),L])
    out.append([u,n,days]); print(u,[len(x[2]) for x in days])

def split_dots(t):
    r=[];d=0;c=''
    for ch in t:
        if ch in '(«﴿': d+=1
        if ch in ')»﴾': d-=1
        if ch=='·' and d<=0 and ':' not in c: r.append(c);c=''  # «بطاقات: أ · ب» عنصرٌ واحد
        else: c+=ch
    r.append(c); return [re.sub('^وو','و',x.strip(' .،')) for x in r if x.strip(' .،')]
# «جاهزةٌ للطباعة ↗» رابطٌ في الصفحة لا معنى له في ورقةٍ مطبوعة
def li(b): return [re.sub(r' *(?:—|-) *جاهز\S* للطباعة *↗?| *[✅❎❌]|(?<=\S) *↗','',tx(x)) for x in re.findall(r'<li[^>]*>(.*?)</li>',b,re.S)]
def prep(f):
    """أدوات اللقاء بلفظها من صفحة الدرس نفسها: قائمة التجهيز، وإلّا «الأدوات والكميات» (المراكز)، وإلّا «الأدوات» (النشاط)."""
    s=src(f); s=re.sub(r'<(style|script)\b.*?</\1>','',s,flags=re.S)
    s=re.sub(r'<span class="src"[^>]*>.*?</span>','',s,flags=re.S)
    i=s.find('<h2>قائمة تجهيز اللقاء</h2>')
    if i>0:
        j=s.find('class="sec-head',i); k=s.find('<div class="panel',i); e=min([x for x in (j,k) if x>0]+[i+12000])
        r=li(s[i:e])
        if r: return r,'قائمة'
    m=re.search(r'<h3>الأدوات والكميات</h3>\s*<ul>(.*?)</ul>',s,re.S)
    if m: return li(m[1]),'مركز'
    m=re.search(r'<h[34][^>]*>\s*الأدوات\s*</h[34]>\s*<ul[^>]*>(.*?)</ul>',s,re.S)
    if m: return li(m[1]),'مركز'
    m=re.search(r'<b>الأدوات</b>(.*?)</div>',s,re.S)
    if m: return split_dots(tx(m[1])),'نشاط'
    return [],'—'
from collections import Counter
C=Counter();N=Counter()
for u,n,days in out:
    for d in days:
        for l in d[2]:
            r,k=prep(l[2].split('#')[0]); l.append(r); C[k]+=1; N[len(r)]+=1
            if k=='—': print('بلا أدوات',l[2])
print(C,sorted(N.items()))
open('namathij-data.js','w',encoding='utf-8').write('/* مولّد من صفحات الوحدات والدروس: tools/namathij/build_tajheez.py */\nwindow.TAJHEEZ='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
