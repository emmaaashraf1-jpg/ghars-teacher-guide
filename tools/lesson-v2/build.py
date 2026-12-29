"""يبني صفحات الدروس الحقيقيّة بالتصميم المعتمد.
التشغيل من جذر المشروع: python -X utf8 tools/lesson-v2/build.py
الناتج: assets/lesson-v2/* (مشترك، من _boat/guide-v2.html) + صفحة لكلّ درس في LESSONS.
محتوى كلّ درس من أصله المحفوظ tools/lesson-v2/src/<الملفّ>.html — يُعدَّل النصّ هناك لا في الناتج."""
from PIL import Image
import html, os, re, sys, subprocess, tempfile, shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import palette
# وحدة أخرى: python -X utf8 tools/lesson-v2/build.py ln  — تُبنى صفحاتها وحدها، ولا تُمسّ «أنا مؤمن» ولا الملفّات المشتركة
U=dict(p='amn',name='أنا مؤمن',page='unit-mumin.html',key='gq-makhluq-day')
if len(sys.argv)>1: import importlib; UM=importlib.import_module(sys.argv[1]+'.unit'); U=UM.U; os.environ.update(GH_DATA=sys.argv[1]+'/lessons.json',GH_DAYS=sys.argv[1]+'/days.json',GH_UNIT=U['name'])
HERE=os.path.dirname(os.path.abspath(__file__))
# أسماء البطاقات فوق صورة النشاط: (س٪، ص٪، ميل، نصّ)
def grid(rows,xs=(68.5,30.4),ys=(29.4,49.2,69.2)): return [(x,y,0,t) for y,row in zip(ys,rows) for x,t in zip(xs,row)]
P6=('الله','الملائكة','الكتب','الرسل','اليوم<br>الآخر','القدر')
# خانات لوحة الأركان المائلة في صورة «قال رسولي»، من اليمين
PIL6=[(78.6-11.45*i,32.4+2.87*i,t) for i,t in enumerate(P6)]
# «لساني عربي»: سلّة الحرف (فرديّ) وقطار المواضع (زوجيّ). الكلمات التي لا صورة لها بعد تظهر مكتوبة على بطاقتها
LET=[('النون','ن',()),('الراء','ر',()),('الفاء','ف',()),('الصاد','ص',()),('الحاء','ح',()),('الذال','ذ',())]
px=lambda x,y,t,z:(x/14.48,y/10.86,0,t,z)
NS=lambda t:f'<i class="ns">{t}</i>'   # حرف وكلمات للتعليم: خطّ نسخ بصورته المدرسيّة لا خطّ العناوين
WAG=('أوّل الكلمة','وسط الكلمة','آخر الكلمة')
# كلمات القطار وشكل الحرف كما يُكتب في كلمته: أوّلًا · وسطًا · آخرًا
POS={'ن':('نَصَحَ قَنِعَ عَجَنَ','نـ ـنـ ـن'),'ر':('رَفَعَ عَرَضَ أَمَرَ','ر ـر ـر'),'ف':('فَتَحَ قَفَزَ وَقَفَ','فـ ـفـ ـف'),'ص':('صَعِدَ حَصَدَ نَقَصَ','صـ ـصـ ـص'),'ح':('حَضَرَ بَحَثَ نَجَحَ','حـ ـحـ ـح'),'ذ':('ذَهَبَ نَذَرَ أَخَذَ','ذ ـذ ـذ')}
POS={c:(w.split(),x.split()) for c,(w,x) in POS.items()}
def mark(w,k):
    i=[m.start() for m in re.finditer('[ء-ي]',w)][k]; j=i+1
    while j<len(w) and '\u064b'<=w[j]<='\u0652': j+=1
    return w[:i]+'<b style="color:#B8401F">'+w[i:j]+'</b>'+w[j:]
def lisani():
    for i,(n,c,ws) in enumerate(LET):
        yield dict(f=f'amn-lisani-lesson{2*i+1}',s='lisani',iv='.2' if c in 'رذ' else '',alt=f'سلّة حرف {n} وفي داخلها بطاقات كلماته، وخارجها صورتان لا تبدآن به',at=[px(970,{'ن':896,'ر':876,'ف':894,'ص':886,'ح':856,'ذ':898}[c],NS(c),6)]+[px(x,y-4,NS(w),4.2) for x,y,w in zip((1098,857,1098,857),(393,393,638,638),ws) if w])
        trio,sh=POS[c]
        yield dict(f=f'amn-lisani-lesson{2*i+2}',s='lisani',iv='.3',alt='قطار المواضع: '+'، و'.join(f'{w} في عربة {p}' for w,p in zip(trio,WAG)),at=[o for k,(x,xl) in enumerate(((871,880),(543,542),(203,199))) for o in (px(x,424,NS(mark(trio[k],k)),5.6),px(x,536,WAG[k],2.5),px(xl,(617 if sh[k]=='ـح' else 636),NS(sh[k]),3.6))])
# «مهاراتي»: تحت الكرات أرقامها من ٠، والعدّ من اليمين
DG='٠١٢٣٤٥٦٧٨٩'
def maharati():
    for n in(5,6,7,8): yield dict(f=f'amn-maharati-lesson{n-4}',s='maharati',alt=f'{DG[n]} كرات على شريط العدّ، وتحتها الأرقام من ٠ إلى {DG[n]} من اليمين',at=[(86-i*(72/n if n>5 else 13.6),77.6,0,NS(DG[i]),8) for i in range(n+1)])
    yield dict(f='amn-maharati-lesson5',s='maharati',alt='شريطا عدّ: على الأوّل تسع كرات أمام الرقم ٩، وعلى الثاني عشر كرات أمام الرقم ١٠',at=[(86.2,53,0,NS('٩'),6.4),(86.9,78,0,NS('١٠'),6.2)])
    yield dict(f='amn-maharati-lesson6',s='maharati',alt='قلعة من قصاصات المكعّب والهرم والمخروط والكرة على ورق مقوّى، وبجانبها الأشكال الأربعة بأسمائها',at=[(x,y,0,w,2.7) for x,y,w in((26.7,43.4,'مكعّب'),(10,43.4,'هرم'),(26.7,84.5,'مخروط'),(10,84.5,'كرة'))])
# «كتابي المنير»: الآيات تُقرأ من بطاقات الطباعة المعتمدة نفسها، فلا تُعاد كتابتها
def ayat(n,nums):
    d={k:v for v,k in re.findall(r'(﴿[^﴾]+﴾)[^(﴿]*\(([٠-٩]+)\)',re.sub(r'<[^>]+>',' ',open(f'tools/lesson-v2/src/cards/amn-kitabi-lesson{n}-match-cards.html',encoding='utf-8').read()))}
    def br(a): # سطور قصيرة تسعها البطاقة
        L=['']
        for w in a.split():
            n=lambda s:len(re.sub(r'[\u064B-\u0670\u06D6-\u06ED﴿﴾\s]','',s))
            if L[-1] and n(L[-1])+n(w)>8: L.append(w)
            else: L[-1]=(L[-1]+' '+w).strip()
        return '<br>'.join(L)
    return [NS(br(d[k])) for k in nums]
def kitabi():
    q=lambda x,y,t,z,a=0:(x/12,y/9,a,t,z); RX,CX,X6=[984,794,604,413,218],[1038,827,614,403,191],[1030,860,689,519,350,180]
    pairs=lambda P,z:[q(x,y-4,w,z) for y,row in zip((218,378,537,703),P) for x,w in zip((826,645),row)]
    L=lambda n,alt,at:dict(f=f'amn-kitabi-lesson{n}',s='kitabi',alt=alt,at=at)
    yield L(1,'بطاقات علوم السورة: السؤال وبجانبه جوابه',pairs([('اسم<br>السورة','النازعات'),('عدد<br>آياتها','٤٦'),('تنزيلها','مكّيّة'),('جزؤها','عمّ')],3))
    yield L(2,'أزواج من الألفاظ المتكرّرة في السورة، وكلّ لفظ بجانب مثله',pairs([(NS(w),)*2 for w in('يوم','طغى','المأوى','الكبرى')],3.3)+[q(1109,441,NS('أخرج'),3,-13)])
    yield L(3,'أزواج من الألفاظ المتشابهة في السورة، وكلّ كلمة بجانب شبيهتها',pairs([tuple(map(NS,w)) for w in(('الناشطات','نشطًا'),('السابحات','سبحًا'),('السابقات','سبقًا'),('الراجفة','ترجف'))],2.9))
    rail=lambda M,A,z:[q(x,276,t,2.5) for x,t in zip(RX,M)]+[q(x,526,t,z) for x,t in zip(CX,A)]
    yield L(4,'خمس بطاقات آيات من اليمين، وفوق كلّ آية عمل الملائكة الذي تذكره',rail(('تنزع أرواح<br>الكفّار','تسلّ أرواح<br>المؤمنين','تسبح','تسبق','تدبّر'),ayat(4,'١٢٣٤٥'),2.9))
    yield L(5,'خمس بطاقات آيات من اليمين، وفوق كلّ آية معناها',rail(('تهتزّ<br>الأرض','نفخة<br>ثانية','قلوب<br>خائفة','صيحة<br>واحدة','أحياء على<br>الأرض'),ayat(5,('٦','٧','٨','١٣','١٤')),2.75))
    path=lambda T:[q(x,554,NS(DG[i+1]),4) for i,x in enumerate((1082,897,705,520,326,166))]+[q(x,326,t,2.5) for x,t in zip(X6,T)]
    yield L(6,'لوحة ترتيب من ١ إلى ٦ من اليمين، وفوقها بطاقات أحداث القصّة مرتّبة',path(('نداء الله<br>لموسى','الإرسال<br>إلى فرعون','الدعوة<br>برفق','الآية<br>الكبرى','تكذيب<br>فرعون<br>وتكبّره','أخذُ<br>الله له')))
    yield L(7,'خمس بطاقات آيات من اليمين، وفوق كلّ آية صورة المخلوق الذي تذكره: السماء، والليل والنهار، والأرض، والماء والنبات، والجبال',rail((),ayat(7,('٢٧','٢٩','٣٠','٣١','٣٢')),2.75))
    yield L(8,'سلّة خضراء لأهل الجنّة وسلّة لأهل النار، وأمامهما بطاقات الصفات',[q(707,270,'أهل<br>الجنّة',3.2),q(495,270,'أهل<br>النار',3.2),q(895,640,'يُطيع<br>اللهَ',3,14),q(686,645,'يطغى<br>ويعصي',3,14),q(472,612,'يصلّي',3.2,-7),q(287,640,'يتّبع<br>هواه',3,-21)])
    yield L(9,'صندوق الغيب مكتوب عليه: اللهُ وحده يعلم، وأمامه بطاقات الأسئلة',[q(613,354,'اللهُ وحده<br>يعلم',3.7)]+[q(x,y,t,2.8) for x,y,t in((912,686,'متى<br>تقوم<br>الساعة؟'),(664,686,'متى<br>ينزل<br>المطر؟'),(330,642,'متى<br>يجيء<br>المولود؟'))])
    yield L(10,'لوحة رحلة السورة بستّ محطّات من اليمين، وفوق كلّ محطّة بطاقة موضوعها',path(('الملائكة','اليوم<br>الآخر','موسى<br>وفرعون','قدرة الله<br>في الخلق','الطامّة<br>والجزاء','السؤال عن<br>الساعة')))
LESSONS=[
 dict(f='amn-allamni-lesson1',s='allamni',
  alt='بطاقات أركان الإيمان الستّة مرتّبة بأرقامها حول كرة خضراء',
  at=[(x,y,r,'الإيمانُ<br>'+t) for x,y,r,t in [(49.9,20.9,0,'بالله'),(68.7,34.6,-27,'بالملائكة'),(68.7,59.2,27,'بالكتب'),(49.9,74.6,0,'بالرسل'),(31.5,59.2,-27,'باليوم الآخر'),(32,34.6,27,'بالقدر')]]),
 dict(f='amn-allamni-lesson2',s='allamni',
  alt='لوحة مطابقة نصفَي البطاقات: اسم الملَك وعمله',
  at=grid([('جبريل','الوحي'),('ميكائيل','المطر<br>والنبات'),('إسرافيل','النفخ<br>في الصور')])),
 dict(f='amn-allamni-lesson3',s='allamni',alt='لوحة مطابقة كلّ كتاب بالنبيّ الذي أُنزل عليه',
  at=grid([('القرآن','محمد ﷺ'),('التوراة','موسى<br>عليه السلام'),('الإنجيل','عيسى<br>عليه السلام')])),
 dict(f='amn-allamni-lesson4',s='allamni',alt='لوحة ترتيب أولي العزم الخمسة من الرسل، من اليمين إلى اليسار',
  at=[(x,66.5,0,t,2.9) for x,t in zip((85.5,67.4,49.6,31.8,14.1),('نوح','إبراهيم','موسى','عيسى','محمد<br>ﷺ'))]),
 dict(f='amn-allamni-lesson5',s='allamni',alt='سلّة «يُحبّها الله» وسلّة «نتركها» وأمامهما بطاقات أعمال صالحة',
  at=[(63.2,37,0,'<b>يُحبّها الله</b>',2.5),(30.6,37,0,'<b>نتركها</b>',2.6),(67.2,66,8,'إماطة<br>الأذى'),(46.8,62,2,'صدقة',2.7),(26.7,63.6,-8,'مساعدة',2.6),(57.8,82,7,'كلمة<br>طيّبة'),(36.2,78.4,0,'ذِكر الله')]),
 dict(f='amn-allamni-lesson6',s='allamni',alt='صندوق «كنز الحسنات» وحوله بطاقات الأعمال الصالحة',
  at=[(50,8.4,0,'<em>كنزُ الحسنات</em>',2.4),(71.1,83.4,-1,'صلاة',2.8),(50.2,83.4,0,'صدقة',2.8),(29.8,83.4,0,'برّ<br>الوالدين'),(81.4,31.6,-10,'صدق',2.7),(82.5,47.7,6,'رحمة',2.7),(81.5,64.8,10,'كنزي<br>يوم القيامة',2.3)]),
 dict(f='amn-allamni-lesson7',s='allamni',alt='سلّة «أرضى بقدر الله» وحولها بطاقات المواقف',
  at=[(50.6,62.6,0,'<em>أرضى بقدر الله</em>',2.6),(37.6,20.8,-21,'قدّرها<br>الله',2.5),(65.6,21.2,24,'أرضى<br>وأصبر',2.5),(83.8,32,-9,'نزل المطر',2.4),(83.2,54.8,15,'مرضتُ<br>قليلًا',2.5),(76.8,77.6,-11,'تأجّلت<br>الرحلة',2.5),(50.7,82,8,'غاب<br>صديقي',2.6),(24.2,79.6,-8,'انكسرت<br>لُعبتي',2.6)]),
 dict(f='amn-allamni-lesson8',s='allamni',alt='لوحة مطابقة ما كرهناه بالخير الذي فيه، وبطاقات تنتظر مكانها',
  at=[(66.8,y,0,t,2.4) for y,t in zip((25,39,52.6,65.9,79.3),('نزل المطر','دواءٌ مرّ','تأجّلت الرحلة','نومٌ مبكّر','صبرٌ على ضيق'))]+[(38.8,25,0,'سُقي الزرع',2.4),(38.8,39,0,'شفاء',2.6),(88.5,30.4,13,'قوّة',2.6),(88.8,52,9,'أجر',2.6),(88.8,74.8,10,'سلامة',2.6)]),
 dict(f='amn-allamni-lesson9',s='allamni',alt='صناديق مرقّمة من ١ إلى ٦، وتحتها بطاقات أركان الإيمان مرتّبة من اليمين',
  at=[(x/14,64.4,0,'الإيمانُ<br>'+t,1.75) for x,t in zip((997,862,727,592,456,318),('بالله','بالملائكة','بالكتب','بالرسل','باليوم<br>الآخر','بالقدر'))]),
 dict(f='amn-allamni-midreview',s='allamni',k='allamni-4.5',alt='العجلة الدوّارة وبطاقات الأركان الأربعة الأولى مرتّبة من اليمين',
  at=[(x,36.4,0,'الإيمانُ<br>'+t,2.2) for x,t in zip((89.9,78.2,66.5,54.8),('بالله','بالملائكة','بالكتب','بالرسل'))]),
 dict(f='amn-rasuli-lesson1',s='rasuli',alt='بطاقات علوم الحديث الثلاث الملوّنة، وتحتها بطاقات معلومات الراوي',
  at=[(64.5,39.8,0,'<em>المتن</em>',3.4),(43.7,39.8,0,'المصنّف',3.4),(23.2,39.8,0,'<em>الراوي</em>',3.4)]+[(x,67.8,0,t,1.9) for x,t in zip((79.8,68,56.4,44.6,32.6,19.8),('عمرُ بن<br>الخطّاب<br>رضي الله عنه','الفاروق','صاحبُ<br>النبيّ ﷺ','ثاني<br>الخلفاء<br>الراشدين','من العشرة<br>المبشّرين<br>بالجنّة','كان النبيُّ ﷺ<br>يحبُّه'))]),
 dict(f='amn-rasuli-lesson2',s='rasuli',alt='لوحة أركان الإيمان الستّة مرتّبة من اليمين، وتحتها رسالتان: اعتقادنا في الله واعتقادنا في الملائكة',
  at=[(x,y,-10.5,t,2.2) for x,y,t in PIL6]+[(71.5,57.8,-10.4,'هو الربُّ الخالقُ<br>المعبودُ وحده',3),(34.5,66.7,-10.4,'خلقٌ من نورٍ يعبدون الله<br>ولا يَعصونه',2.7)]),
 dict(f='amn-rasuli-lesson3',s='rasuli',alt='لوحة أركان الإيمان الستّة مرتّبة من اليمين، وتحتها مصابيح الاعتقاد',
  at=[(x,y,-10.5,t,2.2) for x,y,t in PIL6]),
 dict(f='amn-rasuli-lesson4',s='rasuli',alt='ستّ صدفات فيها لآلئ، وتحت كلّ صدفة اسم ركنها، مرتّبة من اليمين',
  at=[(x/12,71.8,0,t,2) for x,t in zip((1025,867,695,524,355,187),P6)]),
 dict(f='amn-ohb-lesson1',s='ohb',alt='ستّ بطاقات مصوّرة من آثار رحمة الله: مطر، وشروق، وطعام، وطائر يطعم صغاره، وقطّة مع صغارها، وشجرة',at=[]),
 dict(f='amn-ohb-lesson2',s='ohb',alt='شاشة عليها طائر عند عشّه، وسمّاعة، وبطاقة اسم الله الرحمن على حاملها',at=[(84.05,45.3,1,'الله<br>الرحمن',4.5)]),
 dict(f='amn-ohb-lesson3',s='ohb',alt='سفينة ورقيّة وأوراق ملوّنة ومقصّ، وحولها صور البحر والمطر',at=[]),
 dict(f='amn-ohb-lesson4',s='ohb',alt='ستّ بطاقات مصوّرة من أعمال الرحمة: إطعام، وسقيا طائر، وسقيا زرع، وغطاء دافئ، وحَبّ للطير، وحساء ساخن',at=[]),
 dict(f='amn-adab-lesson1',s='adab',alt='صينيّة ضيافة بسيطة: دلّة وفنجانان وتمر ومنديل',at=[]),
 dict(f='amn-adab-lesson2',s='adab',alt='بطاقة «صح» خضراء وبطاقة «خطأ» حمراء، وأمامهما عبارة من آداب الزيارة',at=[(49.86,79.2,0,'أبدأ زيارتي<br>بتحية الإسلام',3.7)]),
 *lisani(), *maharati(), *kitabi(),
]
# أنشطة «أنا مؤمن» المتنوّعة (صورها من acts-varied.py): وصف الصورة وحروفها من ملفّها
import json
for l in LESSONS:
    if (x:=json.load(open(HERE+'/amn/acts-varied.json',encoding='utf-8')).get(l['f'])): l.update(alt=x['alt'],at=[],over=x['over'],ver=x['v'])
# كلمات قشرة الصفحة القديمة وحدها (عناوين أعمدة ووحدات)، لا محتوى
SKIP=set('مادة المدة ورقة للطباعة المعنى ① ② ③ د الكبيرة المؤشر بيان المصطلح وبطاقةُ وبطاقة قولها'.split())
if U['p']!='amn': LESSONS=UM.LESSONS
# صور رُفعت فيها النصوص الشرعيّة على حامل (acts_raise.py): لاحقة تُجدّد الصورة في المتصفّح
RAISED={'kitabi-lesson3','qal-rasuli-lesson2','am-ohb-lesson4','am-ohb-lesson6','am-ohb-lesson8','amn-allamni-lesson5','amn-rasuli-lesson2','amn-rasuli-lesson4','ln-ohb-lesson1','ln-ohb-lesson2','ln-rasuli-lesson1','ln-adab-lesson1','mk-kitabi-lesson3','mk-kitabi-lesson4','mk-ohb-lesson1','mk-ohb-lesson2',*(f'am-rasuli-lesson{i}' for i in(1,2,3)),*(f'amn-kitabi-lesson{i}' for i in(4,5,6,7,8,10))}
for l in LESSONS:
    if l['f'] in RAISED: l['iv']='d'
OUT='assets/lesson-v2/' if U['p']=='amn' else tempfile.mkdtemp()+'/'; V='45' if U['p']=='amn' else U.get('v','46b')
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8',newline='\n').write(s)
def sub1(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
def proto(L):
    """الدرس بقالب «القارب» من أصله، بلا لمس _boat المعتمد"""
    d=tempfile.mkdtemp(); os.mkdir(d+'/_boat'); shutil.copy(f'{HERE}/src/{L["f"]}.html',d)
    k=L.get('k') or re.sub(r'^'+U['p']+'-|lesson','',L['f']); subprocess.run([sys.executable,'-X','utf8',HERE+'/gen/gen_lesson.py',d,L['f']+'.html',k],check=True,stdout=subprocess.DEVNULL)
    h=rd(f'{d}/_boat/{k}.html'); shutil.rmtree(d)
    h=sub1(h,'</head>','<link rel="stylesheet" href="v2/guide.css?v=12"><link rel="stylesheet" href="v2/tabs.css?v=12"></head>')
    h,c=re.subn(r'<script src="motion\.js\?v=\d+" defer></script>','<script src="v2/guide.js?v=12"></script><script src="v2/motion.js?v=12" defer></script>',h); assert c==1
    h,c=re.subn(r'(<section[^>]*class=")panel\b',r'\1panel v2',h); assert c==(11 if U['p']!='fam' else len(re.findall(r'class="panel[^"]*" id="p',rd(f'{HERE}/src/{L["f"]}.html')))),c
    return h
h=rd('_boat/guide-v2.html')

# ١) التنسيق والسلوك المشتركان إلى ملفّات واحدة لكلّ الدروس
m=re.search(r'(?s)<style>(.*?)</style>',h); css=m[1]; assert h.count('<style>')==1
wr(OUT+'base.css',palette.conv(css.replace('../assets/fonts/','../fonts/')))
scripts=re.findall(r'(?s)<script>(.*?)</script>',h); assert len(scripts)==2
js='\n'.join(scripts)
js=sub1(js,"show(el&&el.classList.contains('panel')?h:panels[0].id,false);",
 "var sv;try{sv=localStorage.getItem(KEY)}catch(e){}if(!sv||!document.getElementById(sv))sv='p1';\n window.ghShow=show;show(el&&el.classList.contains('panel')?h:sv,false);")
js=sub1(js,"function show(id,scroll){","var KEY='gq-fam-tab-'+document.title,EM=document.documentElement.classList.contains('embed');\n function show(id,scroll){")
# توسيط التبويب في شريطه أفقيًّا وحده، وإلّا نزلت الصفحة كلّها على الموبايل
js=sub1(js,"t.scrollIntoView({block:'nearest',inline:'center'})","{var n=t.parentNode,q=t.getBoundingClientRect(),w=n.getBoundingClientRect();n.scrollLeft+=q.left+q.width/2-w.left-w.width/2}")
# كتابة العنوان أثناء الفتح تجعل المتصفّح يقفز إلى التبويب ويتخطّى الغلاف
js=sub1(js,"history.replaceState(null,'','#'+id);","if(scroll||location.hash)history.replaceState(null,'','#'+id);")
js=sub1(js,"if(scroll){var top=","if(scroll){try{localStorage.setItem(KEY,id)}catch(e){}if(EM){document.querySelector('.tabs-m').scrollIntoView({behavior:'smooth'});return}var top=")
a=js.index("  var t=s.innerText;(navigator.clipboard"); z=js.index("})});\n",a)
js=js[:a]+"""  /* كما في الدليل: الغامق *هكذا* والمائل _هكذا_ ليظهر التنسيق في واتساب */
  var c=s.cloneNode(true);c.querySelectorAll('.l,.copy-btn,.gi,svg').forEach(function(n){n.remove()});
  c.querySelectorAll('strong').forEach(function(n){n.textContent='*'+n.textContent+'*'});c.querySelectorAll('em').forEach(function(n){n.textContent='_'+n.textContent+'_'});
  var t=c.textContent.replace(/[ \\t\\u00a0]+\\n/g,'\\n').replace(/\\n[ \\t\\u00a0]+/g,'\\n').replace(/\\n{3,}/g,'\\n\\n').trim();
  function ok(){if(b.dataset.busy)return;b.dataset.busy=1;var o=b.innerHTML;b.textContent='نُسخت الرسالة ✓';setTimeout(function(){b.innerHTML=o;delete b.dataset.busy},1800)}
  function old(){var x=document.createElement('textarea');x.value=t;x.style.cssText='position:fixed;opacity:0';document.body.appendChild(x);x.select();var r=false;try{r=document.execCommand('copy')}catch(e){}x.remove();if(r)ok()}
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,old);else old();"""+js[z:]
# مراحل اللقاء مرقّمة ١←٢←٣ فلا تُكدَّس أبدًا، ولو طال نصّ إحداها
js=sub1(js,"if(kids.length===3){","if(kids.length===3&&!g.matches('.qs-phases')){")
wr(OUT+'base.js',js)

g=rd('_boat/v2/guide.js')
g=sub1(g,"$('.wasiya').classList.add('bleed')","var w=$('.wasiya');if(w)w.classList.add('bleed')") # مراجعة المنتصف بلا وصيّة
g=sub1(g," var tick=0,S=null,PR=0;"," var tick=0,S=null,PR=0,EM=document.documentElement.classList.contains('embed');\n /* مع تكبير الخطّ تُقاس الصفحة بمقاسها الأصليّ */\n function zf(){return p.offsetWidth?p.getBoundingClientRect().width/p.offsetWidth:1}\n function by(v){if(EM){try{parent.scrollBy({top:v,behavior:'instant'})}catch(e){}}else scrollBy({top:v,behavior:'instant'})}")
g=sub1(g,"scrollBy({top:it.b.getBoundingClientRect().top-y,behavior:'instant'})","by(it.b.getBoundingClientRect().top-y)")
g=sub1(g,"function go(it){toggle(it,true);","function go(it){toggle(it,true);if(EM){it.b.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'});it.b.focus({preventScroll:true});return}")
g=sub1(g,"var t=c.querySelector(':scope>h3');ax(","var t=c.querySelector(':scope>h3');if(!t){c.classList.add('stay');return}ax(") # «كتابي المنير»: تهيئة اليوم بلا عنوان داخليّ، فتبقى مفتوحة
i=g.index(' function bleed()'); j=g.index(' function spine()'); k=g.index(' function grow()')
B,SP,R=g[i:j],g[j:k],g[k:]
B=sub1(B,'if(PR)return;','if(PR)return;var z=zf();')
B=B.replace('parseFloat(cs.paddingRight)','parseFloat(cs.paddingRight)*z').replace('parseFloat(cs.paddingLeft)','parseFloat(cs.paddingLeft)*z')
B=sub1(B,"(pr-R)+'px'","(pr-R)/z+'px'");B=sub1(B,"-pl+'px'","-pl/z+'px'");B=re.sub(r"(?<![-/\w])R\+'px'","R/z+'px'",B)
SP=re.sub(r'([A-Za-z]+)\.getBoundingClientRect\(\)',r'bx(\1)',SP)
SP=sub1(SP,'function spine(){','function spine(){var z=zf();function bx(e){var r=e.getBoundingClientRect();return {top:r.top/z,left:r.left/z,width:r.width/z,height:r.height/z}}')
R=sub1(R,"y=RM?1e9:innerHeight*.6-S.pb.getBoundingClientRect().top","y=RM||EM?1e9:(innerHeight*.6-S.pb.getBoundingClientRect().top)/zf()")
wr(OUT+'guide.js',g[:i]+B+SP+R)
for f in('guide.css','tabs.css','motion.js'): wr(OUT+f,palette.conv(rd('_boat/v2/'+f)))
wr(OUT+'motion.js',sub1(rd(OUT+'motion.js'),'<span>أقسام التبويب</span>',"<span>'+(document.documentElement.classList.contains('mkz')?'أقسام المركز':'أقسام التبويب')+'</span>"))
wr(OUT+'real.css',palette.conv(rd('tools/lesson-v2/real.css'))); wr(OUT+'real.js',rd('tools/lesson-v2/real.js'))
# لوحة المواد تُولَّد بعد مرور كلّ الملفّات، كي لا تنقصها درجة
wr(OUT+'subjects.css',palette.subjects()); wr(OUT+'theme.css',rd('tools/lesson-v2/theme.css')); wr(OUT+'markaz.css',rd('tools/lesson-v2/markaz.css'))

# ٢) صفحات الدروس
SCR=scripts; LOST={}
for L in LESSONS:
    h=proto(L)
    m=re.search(r'(?s)<style>(.*?)</style>',h); scripts=re.findall(r'(?s)<script>(.*?)</script>',h); assert len(scripts)==2
    assert scripts==SCR,'قشرة مختلفة'
    h=h.replace(m[0],f'<link rel="stylesheet" href="assets/lesson-v2/base.css?v={V}">')
    for s in scripts: h=h.replace('<script>'+s+'</script>','',1)
    h=re.sub(r'<script src="https://cdnjs[^>]*></script>','',h)
    h=re.sub(r'<link rel="stylesheet" href="v2/[^>]*>','',h); h=re.sub(r'<script src="v2/[^>]*></script>','',h)
    K=lambda f:f'<link rel="stylesheet" href="assets/lesson-v2/{f}?v={V}">'
    h=sub1(h,'</head>',"<script>if(self!==top)document.documentElement.classList.add('embed')</script>"+K('guide.css')+K('tabs.css')+K('real.css')+K('subjects.css')+K('theme.css')+'</head>')
    h=sub1(h,'<html lang="ar" dir="rtl">',f'<html data-s="{L['s']}" lang="ar" dir="rtl">')
    J=lambda f:f'<script src="assets/lesson-v2/{f}?v={V}"></script>'
    GS=''.join(f'<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/{x}.min.js" defer></script>' for x in('gsap','ScrollTrigger'))
    # الحركة المرتبطة بالتمرير لا معنى لها داخل إطارٍ لا يُمرَّر
    GS="<script>if(!document.documentElement.classList.contains('embed'))document.write('"+GS.replace('</script>','<\\/script>')+"')</script>"
    h=sub1(h,'</body>',J('base.js')+J('guide.js')+J('real.js')+GS+f'<script src="assets/lesson-v2/motion.js?v={V}" defer></script></body>')
    h=h.replace('"../','"')
    h=h.replace('<video controls preload="none"','<video controls preload="metadata"') # أوّل لقطة بدل مربّع أسود
    # الغلاف: صورة غرس المولَّدة بدل الفيديو الخارجيّ، باختيارات المستخدمة (2026-12-14): حركة «أوضح» · حجم «وسط» · «خشب دافي»
    # وحدة لها صورة (hero في unit.py): غلافها صورة بطاقتها في الرئيسيّة بحركتها نفسها؛ والقارب لـ«أنا مؤمن»
    if U.get('hero'):
        h,c=re.subn(r'<video autoplay.*?</video>',f'<div class="hv mm" data-k="{U["hero"]}-lake" aria-hidden="true"><img src="assets/unit-photo/{U["hero"]}-lake.webp" alt="" fetchpriority="high"></div>',h); assert c==1
        h=sub1(h,'</head>',K('hero/lake.css')+K('hero/photo.css')+'</head>'); h=sub1(h,'</body>','<script src="assets/unit-photo/unit-photo.js?v='+U.get('mo','2')+'" defer></script></body>')
    else:
        h,c=re.subn(r'<video autoplay.*?</video>','<div class="hv" data-motion="2.4" data-scale=".84" data-tone="warm" aria-hidden="true"><img src="assets/lesson-v2/hero/boat.webp" alt="" fetchpriority="high"></div>',h); assert c==1
        h=sub1(h,'</head>',K('hero/hero.css')+'</head>'); h=sub1(h,'</body>',f'<script src="assets/lesson-v2/hero/hero.js?v={V}" defer></script></body>')
    FN=getattr(UM,'FILES',{}) if U['p']!='amn' else {}   # وحدة لا تبدأ أسماء صفحاتها ببادئة
    h=re.sub(r'href="((kitabi|lisani|ohb|adab|rasuli|maharati|allamni|markaz-lugha|markaz-math)-(\d+(?:\.5)?))\.html',lambda m:m[0] if m[3]=='4.5' else 'href="'+(FN[m[1]] if FN else f'{U["p"]}-{m[2]}-lesson{m[3]}.html'),h)
    h=h.replace('href="allamni-4.5.html','href="amn-allamni-midreview.html')
    h=h.replace('href="unit.html','href="'+U['page'])
    h=sub1(h,'onclick="event.preventDefault();var h=this.href;',"onclick=\"event.preventDefault();var h=this.href;try{localStorage.setItem('%s','%s')}catch(e){}"%(U['key'],re.search(re.escape(U['page'])+r'#d(\d+)',h)[1]))
    # صورة النشاط المعتمدة: إضاءة أهدأ، وأسماء الأركان نصّ فوق البطاقات لا جزء من الصورة
    if L.get('alt'):  # لقاء بلا صورة نشاط يبقى كما هو في أصله
        h=re.sub(r'(<div class="imgwrap")(>[^<]{1,12}</div><div class="cap">مواضع الحرف<)',r'\1 style="font:400 40px/1.6 Amiri,serif;word-spacing:.1em"\2',h)   # أشكال الحرف بخطّ النسخ
        iw,ih=Image.open(f'assets/lesson-v2/act/{L.get("pic",L["f"])}.webp').size
        h=sub1(h,re.search(r'<img src="assets/cards/'+L.get('src',L['f'])+r'-actful\.jpg"[^>]*>',h)[0],f'<div class="actim"><img src="assets/lesson-v2/act/{L.get("pic",L["f"])}.webp?v={L.get("ver") or V+L.get("iv","")}" width="{iw}" height="{ih}" alt="آلية تنفيذ النشاط المصاحب: {L["alt"]}" loading="lazy"/>'+''.join(f'<span aria-hidden="true" style="left:{x}%;top:{y}%;rotate:{r}deg{f";font-size:{z[0]}cqw" if z else ""}">{t}</span>' for x,y,r,t,*z in L['at'])+L.get('over','')+'</div>')
    # كلّ مادّة في مسار اليوم وفي السابق/التالي بلون ورقتها
    def leaf(m):
        k=palette.norm(m[4].split('·')[-1]); assert k in palette.LEAF,k
        return m[1]+m[2]+palette.LEAF[k]+m[3]+m[4]
    h,c=re.subn(r'(style="(?:--c|--pc):)()#[0-9A-Fa-f]{6}(">(?:(?!</small>).)*?<small>)([^<]+)',leaf,h); print('ألوان المسار',c)
    # بيانات الغلاف القديم كاملةً، من الأصل نفسه
    o=rd(f'{HERE}/src/{L["f"]}.html'); o=getattr(UM,'norm',lambda x:x)(o) if U['p']!='amn' else o; g=lambda p:re.search(p,o)[1].strip()
    bd=g(r'class="c-badge">([^<]+)').replace('مادة: ','').split(' · ')
    # بندٌ بلا عنوان: يسقط إن كان مذكورًا في الشارة، وإلّا أُعطي عنوانه
    mt=dict(x.split(':',1) if ':' in x else ('التوقيت' if x.startswith('الفصل') else 'المجلس' if x.startswith('مجلس') else 'ترتيبه',x) for x in g(r'class="c-meta">([^<]+)').split(' · ') if x not in bd)
    hl=re.search(r'<h1>(?:وحدة )?'+U['name']+r'(?: — ([^<]+?):?)?<br/>((?:[^<(]|\([٠-٩]+\)|\([^)]*\)(?=:| ·| و| —))+?)\s*(?:\(((?![٠-٩]+\))[^)]+)\))?</h1>',o)
    for k in list(mt):
        if k.split()[0]=='اليوم' or (k+mt[k]).startswith(('المدة','ترتيبهالمدة')): mt.pop(k) # «موضعه» يذكر اليوم من جدول الوحدة، والقديم كان يخالفه
    h,c=re.subn(r'(<span class="tg"><i></i>)[^<]*( · )اللقاء [^<]+</span>',lambda m:m[1]+bd[0]+m[2]+' · '.join(x for x in hl.groups()[::2] if x and bd[0] not in x)+'</span>',h,count=1); assert c==1
    h=sub1(h,'<dt>المرحلة</dt><dd>تمهيدي</dd>',f'<dt>المرحلة</dt><dd>{mt.pop("المرحلة").strip()}</dd>')
    h,c=re.subn(r'(<dt>موضعه</dt><dd>[^<]+</dd></div>)',lambda m:m[1]+''.join(f'<div><dt>{k}</dt><dd>{v.strip()}</dd></div>' for k,v in mt.items()),h); assert c==1
    h=sub1(h,'<b>دليل المعلمة</b>وحدة '+U['name'],'<b>دليل المعلمة</b>وحدة '+U['name']+' · '+bd[1])
    h,c=re.subn(r'(<h1[^>]*>)[^<]+(</h1>)',lambda m:m[1]+(re.sub(r'[٠-٩]+–[٠-٩]+:?',r'<span style="white-space:nowrap">\g<0></span>',hl[2]) if U.get('knot') else hl[2]).replace(') · ',')<br>')+m[2],h,count=1); assert c==1
    # رأس خيط التكامل: مادّة اللقاء وعنوانه هو
    if U.get('knot'): h=re.sub(r'(<div class="tknot"><b>)[^<]*(</b><small>)[^<]*',lambda m:m[1]+bd[0]+m[2]+hl[2],h)
    n=re.search(r'(?s)<footer class="foot">.*?</footer>',h)
    h=h.replace(n[0],'''</main></div>
<footer><div class="foot">وحدة '''+U['name']+' · '+f'{bd[0]} · {' — '.join(x for x in hl.groups()[:2] if x)}'+''' · نادي غرس القيم لضيافة الأطفال</div>
<div class="gq-dev-credit"><span>إعداد وتطوير وإخراج دليل المعلمة</span><a href="https://www.hadarah-consulting.com/" target="_blank" rel="noopener"><img src="brand/hadarah-logo.png" alt="شركة حضارة للاستشارات التربوية والتعليمية"></a><a href="https://www.hadarah-consulting.com/" target="_blank" rel="noopener">شركة حضارة للاستشارات التربوية والتعليمية</a><a class="w" href="https://www.hadarah-consulting.com/" target="_blank" rel="noopener">www.hadarah-consulting.com</a></div></footer>''')
    h,c=re.subn(r'</footer>\s*</main>\s*</div>','</footer>',h); assert c==1,c
    assert '_boat' not in h and 'نموذج تجريب' not in h and '"v2/' not in h
    for e,d in(('✅','M5 12.5l4.5 4.5L19 7.5'),('❎','M7 7l10 10M17 7L7 17')): h=h.replace(e,f'<svg class="mk" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>')
    h=h.replace('<small>الأرجوزة الميئية','<small style="display:block;margin:10px 0 18px;font-weight:400;font-size:.78em">الأرجوزة الميئية')  # سطرُ الناظم تحت الأبيات
    # حارس: لا تسقط كلمة من الأصل بصمت (القالب يتجاهل ما لا يعرف عنوانه)
    W=lambda t:set(re.sub(r'[^\w\u064B-\u0652\u0670\s]',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(style|script|svg)\b.*?</\1>|<!--.*?-->',' ',t[t.index('<body'):])))).split())
    lost=W(o)-W(h)-SKIP; LOST.update({L['f']:lost} if lost else {})
    wr(L['f']+'.html',h); print(L['f'],len(h))
assert not LOST,LOST
# ٣) لقاءات المركزين: صفحة واحدة لكلّ لقاء، بلا تبويبات
if U['p']=='amn': import markaz; markaz.build(V,wr)
elif hasattr(UM,'MARKAZ_PIC') or hasattr(UM,'MARKAZ'): import markaz; markaz.build(V,wr,UM)
