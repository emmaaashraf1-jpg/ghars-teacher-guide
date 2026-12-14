
(function(){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
 document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
 
 var ws=document.querySelectorAll('.manifesto .w'),m=document.querySelector('.manifesto');
 var secs=[].slice.call(document.querySelectorAll('.sec')),subs=document.querySelectorAll('.sub a');
 function f(){
  if(m){var r=m.getBoundingClientRect(),vh=innerHeight;var p=Math.min(1,Math.max(0,(vh*.85-r.top)/(r.height+vh*.3)));var k=Math.round(p*ws.length);ws.forEach(function(w,i){w.classList.toggle('lit',i<k)})}
  var cur=0;secs.forEach(function(s,i){if(s.getBoundingClientRect().top<innerHeight*.4)cur=i});
  subs.forEach(function(a,i){a.classList.toggle('cur',i===cur)});
 }
 addEventListener('scroll',f,{passive:true});f();
 ['.path .st.on','.rail-in .dy.on'].forEach(function(q){var on=document.querySelector(q);if(on){var c=on.parentNode;c.scrollLeft=on.offsetLeft-c.clientWidth/2+on.offsetWidth/2}})
 var v=document.querySelector('video');if(v&&matchMedia('(prefers-reduced-motion: reduce)').matches){v.removeAttribute('autoplay');v.pause()}
})();

(function(){
 var tabs=[].slice.call(document.querySelectorAll('.ltab')),panels=[].slice.call(document.querySelectorAll('.panel'));
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.06});
 function prep(p){
  bands(p);
  [].slice.call(p.querySelector('.pbody').children).forEach(function(el){if(!el.classList.contains('rv0')){el.classList.add('rv0');io.observe(el)}});
  var nav=document.querySelector('.side .sub[data-for="'+p.id+'"]');
  if(nav&&!nav.dataset.ok){nav.dataset.ok=1;
   /* الكتل الافتتاحية (البوصلة · ورقة التدريس · حول الدرس) تدخل الفهرس مع العناوين بترتيب الصفحة */
   var hs=p.querySelectorAll('.sec-head h2, .pbody>.lhero, .quick-sheet .qs-head b, .lside>.side-title');
   if(hs.length<2)hs=p.querySelectorAll('.pbody .card>h3, .pbody .card>.h, .pbody .flow-card>h3, .corner>.h h4, .pbody .card>.lbl:first-child');
   [].slice.call(hs).slice(0,14).forEach(function(h,i){var t=h.classList.contains('lhero')?h:(h.closest('.sec-head,.quick-sheet,.lside,.card,.flow-card,.corner')||h);if(!t.id)t.id=p.id+'-s'+i;
    var a=document.createElement('a');a.href='#'+t.id;a.textContent=h.classList.contains('lhero')?[].map.call(h.querySelectorAll('.lh-lbl'),function(x){return x.textContent.trim()}).join(' و'):h.textContent.replace(/\s+/g,' ').trim();a.dataset.t=t.id;nav.appendChild(a)});
  }
 }
 /* «دليل الدرس كامل»: كلّ كتلة في نطاقٍ بخلفيّته، فيتغيّر المشهد عند الانتقال بين الكتل */
 function bands(p){
  if(p.dataset.bd)return;p.dataset.bd=1;
  var pb=p.querySelector('.pbody');if(!pb)return;var les=pb.querySelector('.les');
  if(p.id!=='p1'){ /* بقيّة التبويبات: كلّ قسمٍ (من عنوانه إلى العنوان التالي) نطاقٌ بأرضيّة متناوبة */
   var gs=[],c=null,tn=['bd-sage','bd-paper','bd-sand','bd-close'];
   [].slice.call(pb.children).forEach(function(x){if(x.classList.contains('sec-head')||!c){c=[];gs.push(c)}c.push(x)});
   if(gs.length<2)return;
   var bio2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('lit');bio2.unobserve(e.target)}})},{threshold:.04});
   gs.forEach(function(g,i){var b=document.createElement('section');b.className='band '+tn[i%tn.length];g[0].parentNode.insertBefore(b,g[0]);g.forEach(function(n){b.appendChild(n)});bio2.observe(b)});
   return}
  function wrap(nodes,cls){if(!nodes.length)return;var b=document.createElement('section');b.className='band '+cls;nodes[0].parentNode.insertBefore(b,nodes[0]);nodes.forEach(function(n){b.appendChild(n)});bio.observe(b)}
  var bio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('lit');bio.unobserve(e.target)}})},{threshold:.04});
  wrap([pb.querySelector('.quick-sheet')].filter(Boolean),'bd-qs');
  if(les){var k=[].slice.call(les.children);
   wrap(k.filter(function(x){return x.classList.contains('lside')}),'bd-about');
   var i=k.findIndex(function(x){return x.classList.contains('sec-head')});
   if(i>-1)wrap(k.slice(i,k.findIndex(function(x){return x.classList.contains('mainflow')})),'bd-open');
   wrap(k.filter(function(x){return x.classList.contains('mainflow')}),'bd-flow');}
  var tones=['bd-media','bd-close','bd-act'],t=0,cur=null,groups=[];
  [].slice.call(pb.children).forEach(function(x){
   if(x.classList.contains('sec-head')){cur=[x];groups.push({n:cur,c:tones[t++]||'bd-act'})}
   else if(x.classList.contains('dua'))cur=null;
   else if(cur&&!x.classList.contains('band'))cur.push(x)});
  groups.forEach(function(g){wrap(g.n,g.c)});
 }
 var KEY='gq-fam-tab-'+document.title,EM=document.documentElement.classList.contains('embed');
 function show(id,scroll){
  var p=document.getElementById(id);if(!p)return;
  panels.forEach(function(x){var on=x===p;x.hidden=!on;x.classList.toggle('on',on);x.classList.remove('enter')});
  void p.offsetWidth;p.classList.add('enter');
  tabs.forEach(function(t){var on=t.dataset.p===id;t.classList.toggle('on',on);t.setAttribute('aria-selected',on);if(on&&t.parentNode.classList.contains('in')){var n=t.parentNode,q=t.getBoundingClientRect(),w=n.getBoundingClientRect();n.scrollLeft+=q.left+q.width/2-w.left-w.width/2}});
  document.querySelectorAll('.side .sub').forEach(function(n){n.classList.toggle('open',n.dataset.for===id)});
  prep(p);
  if(scroll||location.hash)history.replaceState(null,'','#'+id);
  if(scroll){try{localStorage.setItem(KEY,id)}catch(e){}if(EM){document.querySelector('.tabs-m').scrollIntoView({behavior:'smooth'});return}var top=document.getElementById('panels').getBoundingClientRect().top+scrollY-10;if(Math.abs(scrollY-top)>40)scrollTo({top:top,behavior:'smooth'})}
 }
 tabs.forEach(function(t){t.addEventListener('click',function(){show(t.dataset.p,true)})});
 document.querySelectorAll('.tnav').forEach(function(b){b.addEventListener('click',function(){show(b.dataset.go,true)})});
 function cur(){var p=document.querySelector('.panel.on');if(!p)return;var nav=document.querySelector('.side .sub.open');if(!nav)return;
  var as=[].slice.call(nav.querySelectorAll('a')),c=0;as.forEach(function(a,i){var t=document.getElementById(a.dataset.t);if(t&&t.getBoundingClientRect().top<innerHeight*.35)c=i});
  as.forEach(function(a,i){a.classList.toggle('cur',i===c)})}
 addEventListener('scroll',cur,{passive:true});addEventListener('hashchange',function(){var h=location.hash.slice(1),e=document.getElementById(h);if(e&&e.classList.contains('panel'))show(h,true)});
 document.querySelectorAll('.copy-btn').forEach(function(b){b.addEventListener('click',function(){var s=document.querySelector(b.dataset.copy);if(!s)return;
  /* كما في الدليل: الغامق *هكذا* والمائل _هكذا_ ليظهر التنسيق في واتساب */
  var c=s.cloneNode(true);c.querySelectorAll('.l,.copy-btn,.gi,svg').forEach(function(n){n.remove()});
  c.querySelectorAll('strong').forEach(function(n){n.textContent='*'+n.textContent+'*'});c.querySelectorAll('em').forEach(function(n){n.textContent='_'+n.textContent+'_'});
  var t=c.textContent.replace(/[ \t\u00a0]+\n/g,'\n').replace(/\n[ \t\u00a0]+/g,'\n').replace(/\n{3,}/g,'\n\n').trim();
  function ok(){if(b.dataset.busy)return;b.dataset.busy=1;var o=b.innerHTML;b.textContent='نُسخت الرسالة ✓';setTimeout(function(){b.innerHTML=o;delete b.dataset.busy},1800)}
  function old(){var x=document.createElement('textarea');x.value=t;x.style.cssText='position:fixed;opacity:0';document.body.appendChild(x);x.select();var r=false;try{r=document.execCommand('copy')}catch(e){}x.remove();if(r)ok()}
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,old);else old();})});
 var h=location.hash.slice(1),el=h&&document.getElementById(h);
 var sv;try{sv=localStorage.getItem(KEY)}catch(e){}if(!sv||!document.getElementById(sv))sv='p1';
 window.ghShow=show;show(el&&el.classList.contains('panel')?h:sv,false);
 if(window.ghIconSVG||window.GH_ICONS){} 
})();
document.addEventListener('click',function(e){var li=e.target.closest('.pl li');if(li)li.classList.toggle('done')});
/* موازنة الأعمدة: عرض كلّ عمود بقدر محتواه حتى تنتهي الأعمدة على خطّ واحد بلا فراغ */
(function(){
  var SEL='.qs-phases,.objgrid,.vcard,.mgrid,.optg,.remgrid,.cnrow,.sbgrid2';
  function contentH(k){var r=k.getBoundingClientRect(),b=r.top;[].forEach.call(k.children,function(x){var q=x.getBoundingClientRect();if(q.height>0&&q.bottom>b)b=q.bottom});return b-r.top}
  function bal(g){
    if(!g.offsetParent)return;
    var kids=[].filter.call(g.children,function(k){var c=getComputedStyle(k);return k.getBoundingClientRect().height>0&&c.gridColumnEnd!=='-1'&&c.gridColumnStart!=='1 / -1'&&!/^(lbl|sec-head)/.test(k.className)});
    g.style.removeProperty('grid-template-columns');g.style.removeProperty('align-items');g.classList.remove('bal-stack');[].forEach.call(g.children,function(k){k.style.removeProperty('grid-row');k.style.removeProperty('grid-column')});
    var cs=getComputedStyle(g);if(cs.display!=='grid')return;
    var n=cs.gridTemplateColumns.split(' ').length;if(n<2||n!==kids.length||innerWidth<900)return;
    g.style.setProperty('align-items','start','important');
    kids.forEach(function(k){k.style.removeProperty('grid-row');k.style.removeProperty('grid-column')});
    /* ثلاثة عناصر وأحدها بقدر الآخرَين معًا: عمودٌ له، والآخران فوق بعضهما بجانبه */
    if(kids.length===3&&!g.matches('.qs-phases')){
      var h0=kids.map(contentH),mi=h0.indexOf(Math.max.apply(null,h0)),rest=h0.reduce(function(a,b){return a+b},0)-h0[mi];
      if(h0[mi]/rest>.72){
        g.style.setProperty('grid-template-columns','1.2fr 1fr','important');
        var r0=1,pre=g.firstElementChild;while(pre&&kids.indexOf(pre)<0){if(pre.getBoundingClientRect().height>0)r0++;pre=pre.nextElementSibling}
        kids[mi].style.setProperty('grid-row',r0+' / span 2');kids[mi].style.setProperty('grid-column','1');
        var o=kids.filter(function(_,i){return i!==mi});
        o[0].style.setProperty('grid-column','2');o[0].style.setProperty('grid-row',String(r0));
        o[1].style.setProperty('grid-column','2');o[1].style.setProperty('grid-row',String(r0+1));
        var gap=parseFloat(getComputedStyle(g).rowGap)||0,f=1.2;
        for(var j=0;j<7;j++){
          g.style.setProperty('grid-template-columns',f.toFixed(3)+'fr 1fr','important');
          var ht=contentH(kids[mi]),hs=contentH(o[0])+contentH(o[1])+gap;
          f=Math.min(1.8,Math.max(.55,f*Math.pow(ht/hs,.9)));
        }
        g.style.setProperty('grid-template-columns',f.toFixed(3)+'fr 1fr','important');
        g.style.removeProperty('align-items');g.classList.add('bal-stack');return;
      }
    }
    g.classList.remove('bal-stack');
    var fr=kids.map(function(){return 1});
    for(var it=0;it<5;it++){
      g.style.setProperty('grid-template-columns',fr.map(function(f){return f.toFixed(3)+'fr'}).join(' '),'important');
      var h=kids.map(contentH),avg=h.reduce(function(a,b){return a+b},0)/h.length;
      fr=fr.map(function(f,i){return Math.min(1.9,Math.max(.82,f*Math.pow(h[i]/avg,.85)))});
    }
    g.style.setProperty('grid-template-columns',fr.map(function(f){return f.toFixed(3)+'fr'}).join(' '),'important');
    g.style.removeProperty('align-items');
  }
  function run(){document.querySelectorAll(SEL).forEach(bal)}
  window.ghBalance=run;
  var t;addEventListener('resize',function(){clearTimeout(t);t=setTimeout(run,150)});
  addEventListener('load',run);addEventListener('hashchange',function(){setTimeout(run,60)});
  document.addEventListener('click',function(e){if(e.target.closest('[role=tab],.rail a,a[href^="#p"]'))setTimeout(run,80)});
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(run);
})();
