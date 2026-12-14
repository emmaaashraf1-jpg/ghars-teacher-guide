/* يحرّك صورة بطاقة الوحدة من الصورة نفسها وخريطتين صغيرتين: <k>-m (تمايل · ماء · نجوم) و<k>-d (قُرب · اتّجاه الجريان).
   العنصر: أيّ حاوية فيها <img> ومعها data-scene="layl". بلا WebGL أو مع «تقليل الحركة» تبقى الصورة ثابتة كما هي. */
(function(){
 var W=1774,H=1407,E=520,still=matchMedia('(prefers-reduced-motion: reduce)').matches;
 /* glow: موضع ضوء صغير يخفق · sun: مصدر ضوء الشمس وقوّته · drops: مخرج الرذاذ · cloud: ظلّ سحاب يمرّ · dust: ذرّات في الضوء */
 var P=function(x,y,r,k){return [x/W,(y+E)/H,r,k]},S=function(x,y,k){return [x/W,(y+E)/H,k]},R=function(x,y,a,b){return [x/W,(y+E)/H,a/W,b/H]};
 var SC={layl:{glow:[.906,.672,.085,.55],sun:[-.16,.12,.30],dust:.9,tint:[1,.84,.52]},
  sihha:{drops:[.133,.305],sun:[.02,-.12,.22],dust:.25,tint:[1,.95,.78]},
  nabi:{cloud:.17},
makhlouq:{dap:.17,rip:R(890,443,88,52),dust:.2},
  mumin:{dap:.14,rip:R(1375,630,255,120)},
  kitab:{dap:.20,rip:R(1407,352,108,58),dust:.25},
  family:{dap:.17,rip:R(186,470,108,26)},
  maskan:{glow:P(1250,160,.10,.34),glow2:P(266,350,.07,.34),sun:S(560,-1150,.34),dust:.6,tint:[1,.93,.76]},
  ashab:{dap:.16,pulse:3,dust:.2},
  water:{rip:R(514,443,118,34),drops:[807/1774,(815+E-.37*H)/H],dap:.08},
  amal:{dap:.20,sun:S(-500,-1050,.36),dust:.6,tint:[1,.86,.62]},
  islam:{cloud:.10,rip:R(305,656,86,13)},
  warif:{glow:P(1235,490,.20,.26),dust:.35,sun:S(1235,490,0),tint:[1,.92,.62],cloud:.10},
  ramadan:{steam:P(802,500,.085,.34),glow2:P(690,80,.10,.20),rip:R(802,514,150,38),dap:.05},
  quroon:{dap:.16,pulse:1,sun:S(1250,-1200,.26),dust:.5,tint:[1,.94,.84]},
  past:{dap:.15,pulse:1},
  azmina:{dap:.18,pulse:2},
  abq:{dap:.18,dust:.2,sun:S(100,-1150,.20),tint:[1,.94,.78]}};
 var VS='attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
 var FS=['precision highp float;varying vec2 v;uniform sampler2D I,M,D;uniform float t,am,cloud,dust;uniform vec2 cam,crop,im;uniform vec4 glow,glow2,rip,steam;uniform float dap,pulse;uniform vec3 sun,tint;uniform vec2 drops;',
 'const float AR=1774./1407.;',
 'float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}',
 'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}',
 'float fb(vec2 p){return n(p)*.6+n(p*2.1+7.)*.28+n(p*4.3+19.)*.12;}',
 'vec3 pic(vec2 p){return texture2D(I,vec2(p.x,p.y*im.x+im.y)).rgb;}',
 'void main(){vec2 u=vec2(v.x,crop.x+v.y*crop.y);',
 /* الكاميرا: القريب يتحرّك أكثر من البعيد */
 ' float z=texture2D(D,u).r;z=mix(z,texture2D(D,u+cam*.5*z).r,.5);vec2 c=vec2(.5,.72);u=c+(u-c)*(.982-(.012+.022*z)*(.5-.5*cos(t*.16)));u+=cam*(z-.35);',
 ' vec3 m=texture2D(M,u).rgb;',
 /* التمايل: نسمة واسعة تمرّ على الصورة، وفوقها ارتعاش صغير للورق */
 ' float gust=.55+.9*n(vec2(u.x*2.2-t*.22,t*.11));',
 ' vec2 w=vec2(sin(t*.9+u.x*9.+u.y*5.)+.5*sin(t*1.7+u.x*31.-u.y*17.),.45*sin(t*1.1+u.x*13.)+.3*sin(t*2.1+u.y*37.+u.x*23.));',
 ' u+=w*m.r*gust*am*vec2(.0027,.0021);',
 /* دوائر ماء داخل إناء */
 ' if(rip.z>0.){vec2 o=(u-rip.xy)/rip.zw;float l=length(o),wv=sin(l*15.-t*2.0)*smoothstep(1.,.72,l)*smoothstep(.0,.25,l);u+=o/(l+.01)*rip.zw*wv*.022*am;}',
 ' vec3 d=texture2D(D,u).rgb;m=texture2D(M,u).rgb;vec2 f=(d.gb-.5)*2.;f*=smoothstep(.03,.12,length(f));',
 ' float wet=step(.02,m.g),r=mix(.055,.62,wet),L=mix(.030,.021,wet);',
 ' float a=fract(t*r),b=fract(t*r+.5);vec2 q=f*vec2(1.,AR)*L*min(am,1.4);',
 ' vec3 col=mix(pic(u-q*(a-.5)),pic(u-q*(b-.5)),abs(a*2.-1.));',
 /* لمعة الماء تمشي مع اتّجاهه */
 ' vec2 e=normalize(f+1e-4),s=u*vec2(1.,1./AR);float ac=dot(s,vec2(-e.y,e.x)),al=dot(s,e);',
 ' float k=fb(vec2(ac*330.,al*46.-t*3.1))-.5,k2=fb(vec2(ac*120.,al*90.-t*2.1)+9.)-.5;float fl=m.g*smoothstep(.05,.3,length(f));',
 ' col+=fl*(max(k,0.)*.62+k2*.16)*vec3(.93,.98,1.)*am*.8;',
 /* النجوم: كلّ نجمة بإيقاعها */
 ' vec2 cell=floor(u*vec2(46.,36.));float tw=sin(t*(.9+h(cell)*1.5)+h(cell+3.)*6.28);if(pulse<.5)col+=m.b*max(tw*.55+.15,-.1)*vec3(.85,.93,1.)*am*.75;',
 /* نبضة ضوء: ١ تمشي على الخيط · ٢ تدور على الأطباق · ٣ تلتقي في وسط الجسر */
 ' else{float q=pulse<1.5?u.x*1.5:pulse<2.5?atan((u.y-.69)*1.5,(u.x-.479)*2.)/6.2832:(.5-abs(u.x-.5))*1.9,z=fract(q-t*.11);float pw=smoothstep(.45,.75,z)*smoothstep(1.,.78,z);col+=m.b*pw*(pulse<1.5?vec3(1.,.80,.62)*.75:vec3(1.,.95,.82)*(pulse<2.5?.16:.26))*am;}',
 /* فانوس */
 ' for(int i=0;i<2;i++){vec4 gw=i==0?glow:glow2;if(gw.w>0.){vec2 g=(u-gw.xy)*vec2(AR,1.);float fk=.72+.18*sin(t*(i==0&&gw.z<.09?2.3:.7))+.16*(n(vec2(t*(gw.z<.09?2.9:.5),4.))-.5)*2.,ld=length(g);col+=gw.w*fk*am*vec3(1.,.58,.22)*(.30*exp(-ld*ld/(gw.z*gw.z*.22))+.34*exp(-ld*ld/(gw.z*gw.z*3.2)));}}',
 /* ضوء الشمس: حزم ناعمة من مصدرها */
 ' vec2 sd=(u-sun.xy)*vec2(AR,1.);float an=atan(sd.y,sd.x),ds=length(sd),ray=fb(vec2(an*5.+t*.05,t*.07))*.65+fb(vec2(an*13.-t*.035,3.))*.35;',
 ' float fall=exp(-ds*ds*1.5);col+=sun.z*tint*fall*smoothstep(.34,.72,ray)*(.62+.38*sin(t*.31))*(1.-col*.72)*min(am,1.5);',
 /* ظلّ أوراق يتحرّك على المشهد */
 ' if(dap>0.){vec2 a1=s*vec2(5.2,7.6)+vec2(sin(t*.23)*.32+t*.02,cos(t*.19)*.22),b1=s*vec2(9.,12.)+vec2(sin(t*.41+1.)*.20,cos(t*.37)*.16)+5.;float lf=smoothstep(.36,.62,n(a1)*.62+n(b1)*.38);col*=1.+dap*am*(lf-.55)*smoothstep(.30,.50,u.y);}',
 /* بخار */
 ' if(steam.w>0.){vec2 o=(u-steam.xy)*vec2(AR,1.);float up=-o.y;if(up>-.01&&up<.30){float wd=.35+up*2.4;float sx=o.x+(n(vec2(up*7.-t*.35,t*.12))-.5)*.10*up*6.;float st=fb(vec2(sx*17.,up*9.-t*.42)+3.);float ed=exp(-sx*sx/(steam.z*steam.z*wd*.55));col+=steam.w*am*vec3(.93,.92,.88)*smoothstep(.40,.78,st)*ed*smoothstep(-.01,.05,up)*smoothstep(.30,.10,up);}}',
 /* ظلّ سحاب يمرّ على الأرض */
 ' if(cloud>0.){float gnd=smoothstep(.57,.66,u.y);col*=1.+gnd*cloud*am*(fb(vec2(u.x*2.1-t*.045,u.y*4.2-t*.012))-.46)*2.;}',
 /* ذرّات دقيقة في الضوء */
 ' if(dust>0.){for(int i=0;i<2;i++){float fi=float(i);vec2 p=s*(17.+fi*9.)+vec2(t*(.10+fi*.05),-t*(.07+fi*.03))+fi*11.;vec2 ci=floor(p),cf=fract(p)-.5;vec2 o=vec2(h(ci),h(ci+7.))-.5;float dd=length(cf-o*.7);',
 '  col+=dust*smoothstep(.055,.0,dd)*step(.62,h(ci+2.))*(.5+.5*sin(t*.8+h(ci)*6.28))*fall*tint*.55*min(am,1.3);}}',
 /* رذاذ */
 ' if(drops.x>0.){vec2 o=(u-drops)*vec2(AR,1.);o.y-=.37;for(int i=0;i<18;i++){float fi=float(i),pt=t*(1.15+.5*h(vec2(fi,1.)))+h(vec2(fi,2.)),ph=fract(pt),id=floor(pt);vec2 vl=vec2(h(vec2(fi,id))-.5,-.10-.16*h(vec2(fi+5.,id)))*vec2(.30,.62);',
 '  vec2 pp=vl*ph+vec2(0.,.15*ph*ph);float sz=.0011+.0017*h(vec2(fi+9.,id));col=mix(col,vec3(.97,.99,1.),smoothstep(sz,sz*.35,length(o-pp))*(1.-ph*ph)*.85*step(.01,ph)*min(am,1.));}}',
 ' gl_FragColor=vec4(col,1.);}'].join('\n');
 if(still||!window.IntersectionObserver||!window.ResizeObserver)return;
 var DIR=document.currentScript.src.replace(/[^\/]*$/,''),CW=1280,CH=640,AM=1;
 /* سياق WebGL واحد لكلّ البطاقات (المتصفّح يحدّ عددها): نرسم فيه ثمّ ننسخ إلى لوحة كلّ بطاقة */
 var gc,g,U={},live=[],raf=0,last=0;
 function boot(){
  if(g!==undefined)return g;
  gc=document.createElement('canvas');gc.width=CW;gc.height=CH;g=gc.getContext('webgl',{antialias:false,alpha:false})||null;if(!g)return g;
  function sh(y,s){var o=g.createShader(y);g.shaderSource(o,s);g.compileShader(o);g.attachShader(pr,o)}
  var pr=g.createProgram();sh(g.VERTEX_SHADER,VS);sh(g.FRAGMENT_SHADER,FS);g.bindAttribLocation(pr,0,'p');g.linkProgram(pr);
  if(!g.getProgramParameter(pr,g.LINK_STATUS))return g=null;
  g.useProgram(pr);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);
  ['I','M','D','t','am','cam','crop','im','glow','glow2','rip','steam','dap','pulse','sun','tint','cloud','dust','drops'].forEach(function(n){U[n]=g.getUniformLocation(pr,n)});
  g.uniform1i(U.I,0);g.uniform1i(U.M,1);g.uniform1i(U.D,2);g.uniform1f(U.am,AM);g.uniform2f(U.crop,E/H,(H-E)/H);g.uniform2f(U.im,H/(H-E),-E/(H-E));
  gc.addEventListener('webglcontextlost',function(){g=null;live.slice().forEach(hide)});
  return g;
 }
 function tex(s){var t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,s);
  g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);return t}
 function get(n){var i=new Image();i.fetchPriority='high';i.src=DIR+n+'.webp';return i.decode().then(function(){return i})}
 function load(b){return b.tx||(b.tx=Promise.all([b.img.decode().then(function(){return b.img}),get(b.k+'-m'),get(b.k+'-d')]).then(function(x){if(!g)throw 0;g.activeTexture(g.TEXTURE0);b.t3=x.map(tex)}))}
 var Z=[0,0,1,0];
 function paint(b){
  var S=SC[b.k],T=b.T,w=b.c.width,h=b.c.height;
  b.t3.forEach(function(t,i){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t)});
  g.uniform4fv(U.glow,S.glow||Z);g.uniform4fv(U.glow2,S.glow2||Z);g.uniform4fv(U.steam,S.steam||Z);g.uniform4fv(U.rip,S.rip||[0,0,0,0]);
  g.uniform1f(U.dap,S.dap||0);g.uniform1f(U.pulse,S.pulse||0);g.uniform1f(U.cloud,S.cloud||0);g.uniform1f(U.dust,S.dust||0);
  g.uniform3fv(U.sun,S.sun||[0,0,0]);g.uniform3fv(U.tint,S.tint||[1,1,1]);g.uniform2fv(U.drops,S.drops||[0,0]);
  g.uniform1f(U.t,T);g.uniform2f(U.cam,Math.sin(T*.13)*.0045,Math.sin(T*.17+1.)*.002);
  g.viewport(0,CH-h,w,h);g.drawArrays(g.TRIANGLE_STRIP,0,4);b.x.drawImage(gc,0,0,w,h,0,0,w,h);
 }
 function size(b){var d=Math.min(devicePixelRatio||1,1.6),r=b.box,w=Math.min(CW,Math.round(Math.max(r.clientWidth,r.clientHeight*2)*d/2)*2);if(w&&b.c.width!==w){b.c.width=w;b.c.height=w/2}}
 function tick(n){raf=0;if(!live.length||document.hidden)return;raf=requestAnimationFrame(tick);if(n-last<30)return;var dt=Math.min(n-last,100)/1000;last=n;live.forEach(function(b){b.T+=dt;paint(b)})}
 function go(){if(!raf&&live.length&&!document.hidden)raf=requestAnimationFrame(tick)}
 function show(b){b.want=true;if(!boot())return;load(b).then(function(){if(!b.want||!g||live.indexOf(b)>=0)return;size(b);paint(b);b.box.classList.add('mo-on');live.push(b);go()}).catch(function(){b.tx=null})}
 function hide(b){b.want=false;var i=live.indexOf(b);if(i>=0)live.splice(i,1);if(!g)b.box.classList.remove('mo-on')}
 var all=new Map(),ro=new ResizeObserver(function(es){es.forEach(function(e){var b=all.get(e.target);if(live.indexOf(b)>=0){size(b);paint(b)}})});
 var io=new IntersectionObserver(function(es){es.forEach(function(e){(e.isIntersecting?show:hide)(all.get(e.target))})},{rootMargin:'80px'});
 document.querySelectorAll('[data-scene]').forEach(function(box){
  var k=box.dataset.scene,img=box.querySelector('img');if(!SC[k]||!img)return;
  var c=document.createElement('canvas');c.setAttribute('aria-hidden','true');img.after(c);
  all.set(box,{box:box,k:k,img:img,c:c,x:c.getContext('2d'),T:0});io.observe(box);ro.observe(box);
 });
 document.addEventListener('visibilitychange',function(){last=performance.now();go()});
})();
