/* سجلّ الملاحظة: ورقة واحدة لكلّ لقاء، تُملأ على الشاشة وتُحفظ على الجهاز، أو تُطبع */
(function(){
 var D=document,X=JSON.parse(D.getElementById('data').textContent),Q=X.sheets,KEY=X.key||'ghars-sijil-mumin:v1',ROWS=X.rows||15;
 var SAVED='يُحفظ ما تكتبينه تلقائيًّا على هذا الجهاز وحده.',S={n:[],r:{}};
 function load(v){try{var o=JSON.parse(v);if(o&&o.r&&o.n)S=o}catch(e){}}try{load(localStorage.getItem(KEY))}catch(e){}
 function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){SAVED='تعذّر الحفظ على هذا الجهاز؛ اطبعي الورقة قبل إغلاق الصفحة.';var s=D.getElementById('sv');if(s)s.textContent=SAVED}}
 function rec(f,make){return S.r[f]||(make?S.r[f]={d:'',m:{},t:{}}:{d:'',m:{},t:{}})}
 function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
 var has=function(f){var r=S.r[f];return !!r&&(r.d||Object.keys(r.m).length||Object.keys(r.t).length)},css=function(q){return'--c:'+q.c[0]+';--l:'+q.c[1]+';--o:'+q.c[2]};
 var box=D.getElementById('sh'),ls=D.getElementById('ls'),cur;
 function list(){ls.innerHTML='<p>'+'اليوم '+X.ord[cur.d-1]+'</p>'+Q.filter(function(q){return q.d===cur.d}).map(function(q){return'<button type="button" style="'+css(q)+'" data-f="'+q.f+'" class="'+(q===cur?'on ':'')+(has(q.f)?'has':'')+'"'+(q===cur?' aria-current="true"':'')+'><small>'+q.s+'</small><b>'+q.t+'</b></button>'}).join('');
  [].forEach.call(D.querySelectorAll('.dy'),function(b){b.classList.toggle('on',+b.dataset.d===cur.d)})}
 function lv(q){return q.lev||X.lev}
 function head(p,q){return'<thead><tr><th class="n" rowspan="2">الطفل</th>'+lv(q).map(function(l,i){return'<th scope="colgroup" colspan="3" class="g'+(i%2?0:1)+'">'+(p?l[0]:l[0].replace('المؤشّر ',''))+'</th>'}).join('')+'<th class="n" rowspan="2">ملاحظة</th></tr><tr>'+lv(q).map(function(l,i){return l[1].map(function(v){return'<th class="g'+(i%2?0:1)+'">'+v[0]+'</th>'}).join('')}).join('')+'</tr></thead>'}
 var cols=function(a,b){return'<colgroup><col style="width:'+a+'">'+Array(13).join('<col>')+'<col style="width:'+b+'"></colgroup>'};
 function empties(){var f=0;[].forEach.call(box.querySelectorAll('tbody tr'),function(tr,i){var r=rec(cur.f),e=!S.n[i]&&!r.m[i]&&!r.t[i];tr.className=e?'e'+(f++?'':' f'):''})}
 function show(q){cur=q;if(q.lev)D.querySelector('.lv>div').innerHTML=q.lev.map(function(l){return'<div><h3>'+l[0]+'</h3><ol>'+l[1].map(function(v,i){return'<li><i class="o o'+(i+1)+'"></i><p><b>'+v[0]+'</b>'+v[1]+'</p></li>'}).join('')+'</ol></div>'}).join('');var r=rec(q.f),h='';box.style.cssText=css(q);
  for(var i=0;i<ROWS;i++){var m=r.m[i]||[],who=S.n[i]||'الطفل '+(i+1);h+='<tr><td><input type="text" data-n="'+i+'" value="'+esc(S.n[i])+'" aria-label="اسم الطفل '+(i+1)+'" placeholder="'+(S.n[i]?'':'اسم الطفل')+'" maxlength="60"></td>'+lv(q).map(function(l,a){return l[1].map(function(v,b){return'<td class="k g'+(a%2?0:1)+'"'+(b?'':' data-h="'+l[0]+'"')+'><label class="op"><input type="radio" name="r'+i+'_'+a+'" data-i="'+i+'" data-a="'+a+'" value="'+(b+1)+'"'+(m[a]===b+1?' checked':'')+' aria-label="'+esc(who)+'، '+l[0]+': '+v[0]+'"><i class="o o'+(b+1)+'"></i><span>'+v[0]+'</span></label></td>'}).join('')}).join('')+'<td><input type="text" data-t="'+i+'" value="'+esc(r.t[i])+'" aria-label="ملاحظة عن '+esc(who)+'" placeholder="ملاحظة" maxlength="200"></td></tr>'}
  box.innerHTML='<div class="sh-h"><div><small>'+q.s+'</small><h2>'+q.t+'</h2></div><label class="dt">التاريخ<input type="text" data-date value="'+esc(r.d)+'" maxlength="30"> هـ</label></div><table class="ob">'+cols('19%','17%')+head(0,q)+'<tbody>'+h+'</tbody></table><p class="sv"><span id="sv">'+SAVED+'</span><button type="button" data-clear>ابدئي هذه الورقة من جديد</button></p><p class="ft">'+X.foot[1]+'</p>';
  empties();list()}
 function go(q,keep){show(q);if(!keep){history.replaceState(null,'','#'+q.f);var m=D.getElementById('main').getBoundingClientRect().top+scrollY-(innerWidth>1000?100:60);scrollTo({top:m,behavior:scrollY>m?'instant':'smooth'})}}
 box.addEventListener('input',function(e){var t=e.target,r=rec(cur.f,1),v=t.value;if(t.dataset.n)S.n[+t.dataset.n]=v;else if(t.dataset.t){if(v)r.t[t.dataset.t]=v;else delete r.t[t.dataset.t]}else if('date' in t.dataset)r.d=v;else return;save();if(!t.matches('[data-date]'))empties();list()});
 /* ضغطة ثانية على المستوى نفسه تلغيه */
 var was=null;function mark(t,v){var r=rec(cur.f,1),i=t.dataset.i,m=r.m[i]||[0,0,0,0];m[+t.dataset.a]=v;if(m.some(Boolean))r.m[i]=m;else delete r.m[i];save();empties();list()}
 box.addEventListener('pointerdown',function(e){var l=e.target.closest('.op');was=l&&l.firstChild.checked?l.firstChild:null});
 box.addEventListener('click',function(e){var t=e.target;if(t.type==='radio'&&t===was){t.checked=false;was=null;mark(t,0)}else if(t.matches('[data-clear]')&&confirm('مسح مستويات هذه الورقة وملاحظاتها؟ تبقى أسماء الأطفال كما هي.')){delete S.r[cur.f];save();show(cur)}});
 box.addEventListener('change',function(e){var t=e.target;if(t.type==='radio'&&t.checked)mark(t,+t.value)});
 box.addEventListener('keydown',function(e){var t=e.target;if(t.type==='radio'&&t.checked&&(e.key==='Delete'||e.key==='Backspace')){t.checked=false;mark(t,0)}else if(e.key==='Enter'&&t.dataset.n){var n=box.querySelector('[data-n="'+(+t.dataset.n+1)+'"]');if(n)n.focus()}});
 D.addEventListener('click',function(e){var b=e.target.closest('.dy');if(b)return go(Q.filter(function(q){return q.d===+b.dataset.d})[0]);if(b=e.target.closest('#ls button'))return go(Q.filter(function(q){return q.f===b.dataset.f})[0]);
  if(b=e.target.closest('[data-p]')){paper(b.dataset.p);var im=D.querySelectorAll('#paper img');Promise.all([].map.call(im,function(i){return i.decode().catch(function(){})})).then(function(){print()})}});
 var pp=D.getElementById('paper');
 function paper(w){pp.innerHTML=Q.filter(function(q){return w==='all'||(w==='day'?q.d===cur.d:q===cur)}).map(function(q){var r=rec(q.f),h='';for(var i=0;i<ROWS;i++){var m=r.m[i]||[];h+='<tr><td class="n">'+esc(S.n[i])+'</td>'+lv(q).map(function(l,a){return[1,2,3].map(function(b){return'<td class="g'+(a%2?0:1)+'"><i class="o'+(m[a]===b?' x':'')+'"></i></td>'}).join('')}).join('')+'<td class="n">'+esc(r.t[i])+'</td></tr>'}
  return'<section class="ps" style="'+css(q)+'"><header><img src="brand/logo-ghars.webp" alt=""><div><b>'+X.club+'</b><small>'+X.eye+'</small></div><span>التاريخ: <u>'+esc(r.d)+'</u> هـ</span></header><h2>'+q.t+'</h2><p class="m">المادّة: '+q.s+' · اليوم: '+X.ord[q.d-1]+'</p><table>'+cols('50mm','52mm')+head(1,q)+'<tbody>'+h+'</tbody></table><footer><span>'+X.foot[0]+'</span><span>'+X.foot[1]+'</span></footer></section>'}).join('')}
 addEventListener('beforeprint',function(){if(!pp.firstChild)paper('one')});addEventListener('afterprint',function(){pp.textContent=''});
 addEventListener('storage',function(e){if(e.key===KEY&&e.newValue){load(e.newValue);if(!box.contains(D.activeElement))show(cur)}});
 addEventListener('scroll',function(){D.documentElement.classList.toggle('stuck',scrollY>D.querySelector('.hero').offsetHeight-60)},{passive:true});
 /* من فتحت السجلّ من درس تجد ورقة درسها أمامها، ومن الوحدة ورقة آخر يوم فتحته */
 function pick(){var h=location.hash.slice(1),f=(/([^\/]+)\.html/.exec(D.referrer)||[])[1],by=function(k){return Q.filter(function(q){return q.f===k})[0]},dy=0;try{dy=+localStorage.getItem(X.day||'gq-makhluq-day')}catch(e){}return by(h)||by(f)||Q.filter(function(q){return q.d===dy})[0]||Q[0]}
 show(pick());addEventListener('hashchange',function(){go(pick(),1)});
})();
