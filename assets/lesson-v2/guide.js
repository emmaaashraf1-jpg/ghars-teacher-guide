/* التحويل كلّه نقلُ عُقد لا إعادة كتابة: نصّ الدرس يبقى كما هو، ومن غير جافاسكربت يظهر كاملًا مفتوحًا */
(function(){
function make(p){
 var done=false,NS='http://www.w3.org/2000/svg',RM=matchMedia('(prefers-reduced-motion: reduce)').matches,chain=[],all=[],groups=[];
 var $=function(s,r){return (r||p).querySelector(s)},$$=function(s,r){return [].slice.call((r||p).querySelectorAll(s))};
 function el(t,c){var e=document.createElement(t);if(c)e.className=c;return e}
 var uid=0;
 function title(s){return s.replace(/\s+/g,' ').replace(/[:\s]+$/,'').trim()}
 /* عنصر قابل للفتح: العنوان زرّ، والباقي يُطوى — إلّا الآية فلا تُطوى أبدًا */
 function ax(box,t,nodes,group){
  box.classList.add('ax');var id='ax'+(++uid),h=el('div','ax-h'),b=el('button','ax-btn');b.type='button';h.setAttribute('role','heading');h.setAttribute('aria-level','3');
  var lab=el('span');while(t.firstChild)lab.appendChild(t.firstChild);
  var w=document.createTreeWalker(lab,4),n,last;while(n=w.nextNode())if(n.data.trim())last=n;
  var m=last&&last.data.match(/:\s*$/);if(m){var c=el('span','colon');c.textContent=last.data.slice(m.index);last.data=last.data.slice(0,m.index);last.after(c)}
  b.append(lab,el('i'));h.appendChild(b);t.replaceWith(h);
  var folds=[],cur=null;
  nodes.forEach(function(x){
   if(x.nodeType===1&&x.matches('.ayah')){x.classList.add('big');cur=null;return}
   if(!cur){if(x.nodeType===3&&!x.data.trim())return;cur=el('div','ax-b');var inn=el('div','ax-in');cur.appendChild(inn);x.before(cur);folds.push(cur)}
   cur.firstChild.appendChild(x)});
  folds.forEach(function(f,i){f.id=id+'-'+i});b.setAttribute('aria-controls',folds.map(function(f){return f.id}).join(' '));
  var it={box:box,b:b,folds:folds,name:title(lab.textContent.replace(/:\s*$/,'')),group:group};group.push(it);all.push(it);
  b.addEventListener('click',function(){toggle(it,!it.open,true)});
  folds.forEach(function(f){f.addEventListener('beforematch',function(){toggle(it,true)})});
  set(it,false);return it}
 function set(it,o){it.open=o;it.box.classList.toggle('open',o);it.b.setAttribute('aria-expanded',o);it.folds.forEach(function(f){if(o)f.removeAttribute('hidden');else f.setAttribute('hidden','until-found')})}
 /* فتح خطوة يغلق أختها، ويبقى العنوان المضغوط ثابتًا تحت الإصبع */
 function toggle(it,o,keep){
  var y=it.b.getBoundingClientRect().top;
  if(o&&!p.classList.contains('ax-full'))it.group.forEach(function(x){if(x!==it&&x.open)set(x,false)});
  set(it,o);if(keep)by(it.b.getBoundingClientRect().top-y);after()}
 function after(){if(window.ghBalance)ghBalance();bleed();spine();if(window.ScrollTrigger)ScrollTrigger.refresh()}
 function go(it){toggle(it,true);if(EM){it.b.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'});it.b.focus({preventScroll:true});return}var bar=$('.tabs-m',document),off=bar&&getComputedStyle(bar).display!=='none'?bar.offsetHeight+16:32;
  scrollTo({top:it.b.getBoundingClientRect().top+scrollY-off,behavior:RM?'auto':'smooth'});it.b.focus({preventScroll:true})}
 function band(cls,nodes,before){var s=el('section','band lit '+cls);before.before(s);nodes.forEach(function(n){s.appendChild(n)});return s}

 function build(){
  if(done||!p.classList.contains('on'))return;done=true;
  if(p.id==='p1')lesson();else recipe();
  finish();
 }
 function lesson(){
  /* اللحظتان الافتتاحيّتان */
  var lh=$('.lhero'),f=$('.lh.focus'),k=$('.lh.key');
  $('.phead').classList.add('band','bd-sand','lit');
  var s1=band('moment m-focus bd-deep',[f],lh),s2=band('moment m-key bd-paper',[k],lh);s1.id=lh.id;lh.remove();
  /* كانت الوسائل كتلة داكنة؛ السواد الآن للحظات الكبيرة وحدها */
  var md=$('.bd-media');if(md){md.classList.remove('bd-media');md.classList.add('bd-sand')}

  /* حول الدرس */
  var ls=$('.lside'),g=[];groups.push(g);
  if(ls){var st=$('.side-title',ls);if(st)st.classList.add('ax-h2');
   $$('.cols',ls).forEach(function(c){$$('.card',c).forEach(function(x){c.before(x)});c.remove()});
   ls.classList.add('ax-list');
   [].slice.call(ls.children).forEach(function(c){if(!c.matches('.card'))return;var t=c.querySelector(':scope>.lbl')||c.firstElementChild;if(!t)return;c.classList.remove('bal-stack','vcard');c.removeAttribute('style');
    if(has(c)){/* فيها آية: تبقى ظاهرة دائمًا، بعنوانٍ لا بزرّ */var r=rest(c,t),n=el('div','ax-in');c.classList.add('ax','open');t.classList.add('ax-fix');t.after(n);r.forEach(function(x){n.appendChild(x)});return}
    ax(c,t,[].slice.call(c.childNodes).filter(function(x){return x!==t}),g)});}

  /* خطوات اللقاء: سلسلة واحدة من الإشارة إلى الختام */
  groups.push(chain);
  $$('.opening>.flow-card').forEach(function(c){var t=c.querySelector(':scope>h3');if(!t){c.classList.add('stay');return}ax(c,t,[].slice.call(c.childNodes).filter(function(x){return x!==t}),chain)});
  $$('.flow>.step').forEach(function(c){if(c.matches('.st-key,.st-end')){c.classList.add('stay');return}
   var t=c.querySelector(':scope>b.k');if(!t)return;ax(c,t,[].slice.call(c.childNodes).filter(function(x){return x!==t}),chain)});
  chain.forEach(function(it,i){var n=chain[i+1];if(!n||!it.folds.length)return;var b=el('button','ax-next');b.type='button';
   b.innerHTML='<span></span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>';
   b.firstChild.textContent='التالي: '+n.name;b.addEventListener('click',function(){go(n)});it.folds[it.folds.length-1].firstChild.appendChild(b)});
  if(chain[0])set(chain[0],true);

  /* النشاط المصاحب */
  var ac=$('.card.actful');if(ac){var ga=[];groups.push(ga);$$('h4.ah',ac).forEach(function(h){var ns=[],x=h.nextSibling;while(x&&!(x.nodeType===1&&x.matches('h4.ah,.central'))){ns.push(x);x=x.nextSibling}
    var box=el('div');h.before(box);box.appendChild(h);ns.forEach(function(n){box.appendChild(n)});ax(box,h,ns,ga)});if(ga.length)ga[ga.length-1].box.classList.add('last')}
  var ag=$('.actgrid2');if(ag){var gb=[];groups.push(gb);ag.classList.add('ax-list');$$('.agb',ag).forEach(function(c){var t=c.querySelector('h4');ax(c,t,[].slice.call(c.childNodes).filter(function(x){return x!==t}),gb)})}

 }
 /* بقيّة التبويبات: وصفة لكلّ تبويب — ما الذي يملأ الشاشة، وما الذي يُفتح عند الطلب */
 function has(e){return e.textContent.indexOf('﴿')>-1}
 function rest(b,t){return [].slice.call(b.childNodes).filter(function(x){return x!==t})}
 function fold(sel,tsel,open){var g=[];$$(sel).forEach(function(b){var t=b.querySelector(tsel);if(!t||has(b))return;ax(b,t,rest(b,t),g)});
  if(!g.length)return g;groups.push(g);g.forEach(function(it){var n=it.box.nextElementSibling;if(!n||!n.classList.contains('ax'))it.box.classList.add('last');var k=it.b.querySelector('b');if(k)it.name=title(k.textContent)});
  if(open!==false){set(g[open||0],true);g.home=g[open||0]}return g}
 function wrap(parts){var tones=['bd-sage','bd-paper','bd-sand','bd-close'];parts.filter(function(g){return g.length}).forEach(function(g,i){band(tones[i%4],g,g[0])})}
 function recipe(){
  var pb=$('.pbody'),i=$('.pbody .info');if(i&&!i.closest('.card'))i.classList.add('lead');
  $('.phead').classList.add('band','bd-sand','lit');
  ({
   ptahdir:function(){var a=$('.kcard .ayah');if(a)a.classList.add('big');fold('.faq>.fq','.fqh');fold('.mis','.mh')},
   p2:function(){$('.tchain').classList.add('bleed','m-chain')},
   p3:function(){},pilaj:function(){},
   p4:function(){wrap([[$('.pbody>.info'),$('.pbody>.adab2')],[$('.situgrid')]]);fold('.situ','.sh')},
   p5:function(){var w=$('.wasiya');if(w)w.classList.add('bleed')},
   p6:function(){},
   p7:function(){$$('.vch').forEach(function(h){h.classList.add('v-h')});$('.insth').classList.add('v-h');wrap([[$('.pbody>.info'),$('.vweb2')]].concat($$('.pbody>.card').map(function(x){return [x]})))},
   p8:function(){var r=$$('.rb'),w=$('.rbs');wrap(r.map(function(x){return [x]}));w.classList.remove('rv0');while(w.firstChild)w.before(w.firstChild);w.remove();r.forEach(function(x){$('.rbh',x).classList.add('v-h')})},
   p9:function(){var k=[].slice.call(pb.children),cs=$$('.cn2'),at=k.indexOf(cs[0]);
    wrap([k.slice(0,at)].concat(cs.map(function(c,i){return i===cs.length-1?k.slice(k.indexOf(c)):[c]})));
    cs.forEach(function(c){$('.cnh',c).classList.add('v-h');
     [].slice.call(c.querySelectorAll('.cnrow,.cn3')).forEach(function(w){while(w.firstChild)w.before(w.firstChild);w.remove()});
     var fr=$('.cnfree>div',c);if(fr){while(fr.firstChild)fr.before(fr.firstChild);fr.remove()}
     var g=[];[].slice.call(c.children).forEach(function(b){if(!b.matches('.cnb,.cnfree,.cnact,.cnn'))return;var t=b.querySelector(':scope>small,:scope>.cnah');if(!t||has(b))return;var ib=b.querySelector(':scope>.ib');if(ib)t.prepend(ib);ax(b,t,rest(b,t),g);if(b.matches('.cnact'))g.home=g[g.length-1]});
     g.forEach(function(it){var n=it.box.nextElementSibling;if(!n||!n.classList.contains('ax'))it.box.classList.add('last')});
     if(g.length){groups.push(g);if(g.home)set(g.home,true)}})}
  }[p.id]||function(){})();
 }
 function finish(){
  /* مفتاح واحد: خطوة بخطوة، أو التبويب مفتوحًا كلّه */
  var OPEN=p.id==='p1'?'افتحي الدرس كلّه':'افتحي الكلّ';if(chain[0])chain.home=chain[0];
  var tg=el('button','ax-all');tg.type='button';tg.setAttribute('aria-pressed','false');tg.textContent=OPEN;
  tg.addEventListener('click',function(){var o=p.classList.toggle('ax-full');tg.setAttribute('aria-pressed',o);tg.textContent=o?(p.id==='p1'?'ارجعي إلى خطوة بخطوة':'اطوي الكلّ'):OPEN;
   groups.forEach(function(g,j){g.forEach(function(it,i){set(it,o||it===g.home)})});after()});
  if(all.length>2)$('.phead').appendChild(tg);
  addEventListener('beforeprint',function(){if(!p.classList.contains('on'))return;PR=1;$$('.ayah.big,.dua.kaffara,.bleed').forEach(function(a){['margin-right','margin-left','width','max-width'].forEach(function(k){a.style.removeProperty(k)})});all.forEach(function(it){it.was=it.open;set(it,true)})});
  addEventListener('afterprint',function(){if(!PR)return;PR=0;all.forEach(function(it){set(it,it.was)});after()});

  var sv=document.createElementNS(NS,'svg');sv.setAttribute('class','spine');sv.setAttribute('aria-hidden','true');$('.pbody').prepend(sv);
  bleed();spine();var rt;new ResizeObserver(function(){clearTimeout(rt);rt=setTimeout(function(){bleed();spine()},60)}).observe($('.pbody'));
  addEventListener('scroll',function(){if(!tick){tick=1;requestAnimationFrame(function(){tick=0;grow()})}},{passive:true});
 }
 var tick=0,S=null,PR=0,EM=document.documentElement.classList.contains('embed');
 /* مع تكبير الخطّ تُقاس الصفحة بمقاسها الأصليّ */
 function zf(){return p.offsetWidth?p.getBoundingClientRect().width/p.offsetWidth:1}
 function by(v){if(EM){try{parent.scrollBy({top:v,behavior:'instant'})}catch(e){}}else scrollBy({top:v,behavior:'instant'})}
 /* الآية والخاتمة تمتدّان بعرض الشاشة حتى الفهرس */
 function bleed(){if(PR)return;var z=zf();var side=document.querySelector('.side'),sr=side&&side.getBoundingClientRect(),X=document.documentElement.getBoundingClientRect(),R=(sr&&sr.width&&innerWidth>900)?sr.left-X.left-24:X.width;/* القياس من حافة الصفحة لا الشاشة، فلا تغيّره الإزاحة الأفقيّة */
  $$('.ayah.big,.dua.kaffara,.bleed').forEach(function(a){var q=a.parentNode.getBoundingClientRect(),cs=getComputedStyle(a.parentNode),pr=q.right-parseFloat(cs.paddingRight)*z-X.left,pl=q.left+parseFloat(cs.paddingLeft)*z-X.left;a.style.setProperty('margin-right',(pr-R)/z+'px','important');a.style.setProperty('margin-left',-pl/z+'px','important');a.style.setProperty('width',R/z+'px','important');a.style.setProperty('max-width','none','important')})}
 function spine(){var z=zf();function bx(e){var r=e.getBoundingClientRect();return {top:r.top/z,left:r.left/z,width:r.width/z,height:r.height/z}}
  var pb=$('.pbody'),sv=$('.spine');if(!sv||!p.classList.contains('on'))return;var R=bx(pb);if(!R.height)return;
  var col=parseFloat(getComputedStyle(p).getPropertyValue('--col')),mob=col<60,x=R.width-(mob?18:24),pts=[],knots=[];
  var qs=$('.bd-qs')||$('.pbody .band')||pb;pts.push([x,bx(qs).top-R.top]);
  $$('.qs-head,.lside>.ax-h2,.sec-head,.opening>.flow-card,.flow>.step,.v-h,.tknot,.tst,.evn,.situ .mn,.mis .mn,.fq .qm').forEach(function(e){if(!e.getClientRects().length)return;var r=bx(e),y;
   if(e.matches('.flow-card,.step')){var b=getComputedStyle(e,'::before');y=r.top-R.top+parseFloat(b.top)+parseFloat(b.height)/2;pts.push([x,y,1])}
   else if(e.matches('.evn,.mn,.qm')){pts.push([x,r.top-R.top+r.height/2,1])}
   else{var h=e.matches('.ax-h2')?e:e.querySelector('h2,h3,h4,b')||e,q=bx(h);y=q.top-R.top+Math.min(q.height/2,38);pts.push([x,y,1]);knots.push(y)}});
  var kf=$('.dua.kaffara')||$('.pbody .tfoot');pts.push([x,(kf?bx(kf).top-R.top:R.height)]);
  pts.sort(function(a,b){return a[1]-b[1]});
  var d='M'+pts[0][0]+' '+pts[0][1],sd=1,amp=mob?7:15;
  for(var i=1;i<pts.length;i++){var a=pts[i-1],z=pts[i],H=z[1]-a[1];if(H<1)continue;var n=Math.max(1,Math.round(H/420)),h=H/n;
   for(var j=0;j<n;j++){var y0=a[1]+h*j,y1=y0+h;d+=' C'+(x+sd*amp)+' '+(y0+h*.36)+' '+(x+sd*amp)+' '+(y1-h*.36)+' '+x+' '+y1;sd=-sd}}
  sv.setAttribute('viewBox','0 0 '+R.width+' '+R.height);
  sv.innerHTML='<path class="b" d="'+d+'"/><path class="l" d="'+d+'"/>'+knots.map(function(y){return '<circle cx="'+x+'" cy="'+y+'" r="'+(mob?6:8)+'" data-y="'+y+'"/>'}).join('');
  var L=sv.querySelector('.l'),T=L.getTotalLength(),tab=[],step=24;for(var s=0;s<=T;s+=step)tab.push(L.getPointAtLength(s));
  var side=1,sz=mob?18:28,nx=70;tab.forEach(function(a,i){var s=i*step;if(s<nx||s>T-60||pts.some(function(q){return q[2]&&Math.abs(q[1]-a.y)<46}))return;nx=s+(mob?150:170);
   var b=tab[i+1]||a,t=Math.atan2(b.y-a.y,b.x-a.x)*180/Math.PI+90,g=document.createElementNS(NS,'g');g.setAttribute('class','wl');g.dataset.y=a.y;g.setAttribute('transform','translate('+a.x+' '+a.y+') rotate('+(t+180+side*54)+')');
   g.innerHTML='<g><path transform="scale('+sz/24+') translate(-12 -23)" d="M12 1C19.5 6 21 14.5 12.9 22.6L12.2 9.5 11.1 22.6C3 14.5 4.5 6 12 1Z"/></g>';sv.appendChild(g);side=-side});
  L.style.strokeDasharray=T;S={L:L,T:T,tab:tab,step:step,sv:sv,pb:pb};grow()}
 function grow(){if(!S||!p.classList.contains('on'))return;var y=RM||EM?1e9:(innerHeight*.6-S.pb.getBoundingClientRect().top)/zf(),t=S.tab,lo=0,hi=t.length-1;
  while(lo<hi){var m=lo+hi>>1;if(t[m].y<y)lo=m+1;else hi=m}
  var s=y<t[0].y?0:y>=t[t.length-1].y?S.T:lo*S.step-Math.max(0,t[lo].y-y);S.L.style.strokeDashoffset=S.T-s;S.L.style.visibility=s?'':'hidden';
  S.sv.querySelectorAll('.wl,circle').forEach(function(g){g.classList.toggle('in',+g.dataset.y<=y)})}
 document.addEventListener('click',function(e){if(e.target.closest('.ltab,.tnav'))build()});addEventListener('hashchange',function(){setTimeout(build,0)});
 addEventListener('load',build);if(document.fonts)document.fonts.ready.then(function(){if(done)after()});
 return {all:all,chain:chain,go:go};
}
 window.ghV2={};document.querySelectorAll('.panel').forEach(function(x){window.ghV2[x.id]=make(x)});window.ghGuideV2=window.ghV2.p1;
})();
