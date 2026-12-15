/* يحرّك الصور الحديثة: ضباب ينساب خلف العنصر · ماء يتموّج · عشب يتمايل · ضوء دافئ يخفق. العنصر: <div class="mm" data-k="maskan"><img></div>، ومعه data-card للبطاقة. */
(function(){
 if(matchMedia('(prefers-reduced-motion: reduce)').matches||!window.IntersectionObserver)return;
 var W=1672,H=941,SRC=document.currentScript.src,DIR=SRC.replace(/[^\/]*$/,''),Q=(SRC.match(/\?.*$/)||[''])[0];
 /* fog: لون الضباب وكثافته · band: أعلاه وأسفله · hor: خطّ الأفق على الماء · fl: موضع الشعلة ونصف عرضها وارتفاعها · bob: ما يطفو · fall: انسكاب (سرعة، كثافة عرضًا وطولًا، شدّة) · rip: مركز دوائر الماء وتفلطحها · fog2: لون ضباب اليمين
    full: بطاقة بالصورة كاملة يقصّها CSS · piv: محاور التمايل [س، ص، الشدّة، مدى التأثير] · dap: تنقّل ضوء الشجر على المشهد (لا يمسّ ما يحجبه الأزرق كالسماء) · dust: ذرّات تعوم في الضوء · steam: بخار يعلو [س، ص، نصف العرض، الارتفاع] · run: نبضة ضوء تمشي على الخيط من اليسار إلى اليمين (سرعتها) */
 /* <وحدة>-lake: غلاف الوحدة ولقاءاتها · الأسماء المجرّدة: بطاقات الرئيسيّة */
 var SC={'maskan-lake':{fog:[.80,.80,.75,.62],band:[.42,.53,.68,.75],hor:.770},
  'family-lake':{fog:[.97,.91,.82,.60],band:[.40,.49,.56,.66],hor:.541,piv:[[805,690,.030,185]],fall:[1.9,130,14,.45]},
  'layl-lake':{fog:[.95,.87,.84,.62],fog2:[.78,.79,.86],band:[.44,.56,.68,.76],hor:.640,piv:[[826,655,.020,185]]},
  'makhlouq-lake':{fog:[.72,.74,.71,.5],band:[.39,.47,.53,.60],hor:.504,piv:[[828,939,.014,460]]},
  makhlouq:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,piv:[[425,325,.030,330]],dap:.36},
  mumin:{fog:[.865,.895,.89,.66],band:[.42,.54,.63,.70],hor:.661,bob:[834,735],crop:[356,221,960]},
  kitab:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,piv:[[335,20,.026,420]],dap:.36},
  nabi:{full:1,fog:[.95,.86,.75,.46],band:[.285,.325,.37,.44],hor:.40,piv:[[1612,235,.024,195],[1415,235,.028,118],[1245,325,.028,105]],fall:[1.9,130,14,.50]},
  family:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:.40,piv:[[1440,480,.034,330]],dap:.34},
  maskan:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,piv:[[805,40,.034,340],[1180,55,.016,260],[40,700,.022,310]],dap:.28},
  ashab:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,piv:[[140,125,.030,300]],dap:.40},
  water:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:.42,piv:[[1450,-20,.022,330],[130,745,.022,260],[820,900,.0075,900]],fall:[1.9,130,14,.50],rip:[778,820,2.6],dap:.24},
  amal:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,dap:.36,dust:.42},
  sihha:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:.62,piv:[[620,235,.020,385],[1570,-40,.024,540]],fall:[1.9,130,14,.50],dap:.30},
  islam:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:.66,piv:[[20,70,.018,480],[385,600,.022,145],[1690,330,.018,290]],fall:[1.9,130,14,.50],dap:.30},
  warif:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:.56,piv:[[90,300,.013,600]],dap:.20},
  layl:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,piv:[[790,545,.022,250],[1632,590,.022,140],[312,592,.020,115]],fl:[[1507,638,8,44]],glow:.9,dap:.30},
  ramadan:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:.36,piv:[[1000,235,.022,290]],steam:[742,500,62,235]},
  quroon:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,piv:[[1528,375,.010,330]],run:.12,dap:.30,dust:.30},
  past:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,run:.13,dap:.30},
  azmina:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:.04,piv:[[280,266,.030,230],[298,803,.030,170],[1342,688,.018,260]],dap:.22},
  abq:{full:1,fog:[0,0,0,0],band:[.4,.5,.6,.7],hor:2,piv:[[215,105,.014,545]],dap:.30}};
 var VS='attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
 var FS=['precision highp float;varying vec2 v;uniform sampler2D I,M,L;uniform float t,hor;uniform vec4 fog,band,fl[3],crop,im,fall;uniform vec3 rip,fog2;uniform float glow,dap,dust,run;uniform vec4 piv[3],steam;uniform vec2 bob;const float AR=1672./941.;',
 'float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}',
 'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}',
 'float fb(vec2 p){return n(p)*.55+n(p*2.1+7.)*.3+n(p*4.3+19.)*.15;}',
 'void main(){vec2 u=crop.xy+v*crop.zw;',
 ' vec2 c=vec2(.5,.72);u=c+(u-c)*(1.-.016*(.5-.5*cos(t*.12)));vec2 o=u;',
 ' float flick=.80+.13*sin(t*2.1)+.18*(n(vec2(t*3.1,4.))-.5)*2.;',
 /* الطافي: يعلو ويهبط مع ما حوله حتى لا تظهر حافّة */
 ' if(bob.x>0.){vec2 d=(u-bob)*vec2(AR,1.);float k=1.-smoothstep(.16,.34,length(d*vec2(.62,1.5)));float r=k*(sin(t*.55+1.)*.010+sin(t*.31)*.005);u-=vec2(d.y*-r/AR,d.x*r);u.y+=k*(sin(t*.83)*.0034+sin(t*.47+2.)*.0018);}',
 ' vec3 m=texture2D(M,u).rgb;',
 ' for(int i=0;i<3;i++){vec4 P=piv[i];if(P.z>0.){float s=float(i)*1.9;vec2 d=(u-P.xy)*vec2(AR,1.);float r=m.r*step(length(d),P.w)*P.z*(sin(t*.9+s)+.45*sin(t*1.7+1.3+s)+.5*sin(t*.37+s));u+=vec2(d.y*r/AR,-d.x*r);m.r*=mix(1.,.5,step(length(d),P.w));}}',
 ' float g=.5+.9*n(vec2(u.x*2.6-t*.26,t*.12));',
 ' u+=m.r*g*vec2(sin(t*1.0+u.x*24.+u.y*9.)*.0021+sin(t*2.0+u.x*83.)*.0009,sin(t*1.3+u.x*41.)*.0007);',
 /* الماء: الموج يتقارب نحو الأفق */
 ' float p=max(u.y-hor,0.),w=smoothstep(0.,.05,p)*m.g+(hor<1.&&p<=0.?m.g*.5:0.),k=1./(p+.07);vec2 q=vec2((u.x-.5)*k*1.5,k*2.6);',
 ' float a=fb(q*vec2(1.,2.)+vec2(t*.13,t*.50))-.5,b=fb(q*vec2(1.6,3.)-vec2(t*.17,-t*.40)+31.)-.5;',
 ' u+=w*vec2(a*.016+b*.008,(a+b)*.011)*(.35+p*2.0)*.80;',
 /* الشعلة */
 ' for(int i=0;i<3;i++){vec4 f=fl[i];if(f.w>0.){float s=float(i)*7.3;vec2 d=u-f.xy;float up=clamp(-d.y/f.w,0.,1.5),in_=smoothstep(f.z*2.2,f.z*.6,abs(d.x))*step(d.y,0.)*smoothstep(1.5,1.,up);u.x-=in_*up*up*f.z*.55*(sin(t*3.1+s)*.5+(n(vec2(t*2.3+s,up*2.-t*2.))-.5)*1.4);u.y+=in_*up*f.w*.10*(n(vec2(t*3.7+s,9.))-.5);}}',
 /* دوائر الماء حول موضع الانسكاب */
 ' float rg=0.;if(rip.z>0.){vec2 d=(u-rip.xy)*vec2(AR,rip.z);float l=length(d);rg=sin(l*150.-t*6.5)*exp(-l*7.)*smoothstep(0.,.03,l)*m.g;u+=normalize(d+1e-5)*rg*vec2(.0022,.0010);}',
 ' vec3 col=texture2D(I,vec2((u.x-im.x)/im.z,min((u.y-im.y)/im.w,.9985))).rgb;col+=w*(a+b)*.060+rg*.055;',
 ' float keep=texture2D(M,u).b;',
 ' float s=smoothstep(band.x,band.y,o.y)*(1.-smoothstep(band.z,band.w,o.y))*(1.-keep);',
 ' float f=fb(vec2(o.x*2.5-t*.050,o.y*9.+t*.016))*.65+fb(vec2(o.x*5.+t*.034,o.y*15.)+50.)*.35;col=mix(col,mix(fog.rgb,fog2,smoothstep(.25,.75,o.x)),s*smoothstep(.36,.70,f)*fog.a);',
 ' vec3 lm=texture2D(L,o).rgb;float l=lm.r;if(fall.x>0.){float q=n(vec2(o.x*fall.y,o.y*fall.z-t*fall.x*fall.z*.35))*.6+n(vec2(o.x*fall.y*2.1+9.,o.y*fall.z*2.3-t*fall.x*fall.z*.9))*.4;col+=lm.g*(q-.46)*fall.w*(.35+col);}',
 ' if(run>0.){float e=(fract(t*run)*1.4-.2-o.x)*13.;col+=lm.b*vec3(1.,.80,.50)*(.62*exp(-e*e)+.22*exp(-max(e,0.)*.9)*step(0.,e));}else col+=lm.b*.55*pow(.5+.5*sin(t*1.6+o.x*70.+o.y*40.),2.);',
 ' col+=l*flick*(vec3(1.,.56,.22)*.42+col*vec3(.55,.30,.10))*(1.-col*.35);',
 ' for(int i=0;i<3;i++){vec4 f=fl[i];if(f.w>0.){vec2 d=(o-f.xy+vec2(0.,f.w*.5))*vec2(AR,1.);float z=.062/f.w;col+=glow*vec3(1.,.55,.22)*(.80+.13*sin(t*2.1+float(i)*2.)+.3*(n(vec2(t*3.1,4.+float(i)*5.))-.5))*(.16*exp(-dot(d,d)*260.*z*z)+.07*exp(-dot(d,d)*28.*z*z));}}',
 ' if(dap>0.){vec2 q=o*vec2(6.2,4.2)+vec2(sin(t*.42)*.55+t*.03,sin(t*.31+1.)*.40);float e=n(q)*.65+n(q*2.3+vec2(sin(t*.6)*.4,5.))*.35;float z=smoothstep(.30,.70,e)-.5;col*=1.+dap*(1.-keep)*z*vec3(1.08,1.,.86);}',
 ' if(dust>0.)for(int i=0;i<3;i++){float k=float(i),N=7.+k*4.;vec2 q=o*vec2(AR,1.)*N+vec2(t*(.10+k*.05)+sin(t*.3+k)*.3,-t*(.07-k*.10)+k*9.),c=floor(q),e=fract(q)-.5-(vec2(h(c+k),h(c+k+31.))-.5)*.7;float s=h(c+k*7.+3.);col+=dust*vec3(1.,.80,.50)*step(.45,s)*smoothstep(.030+.03*s,.0,length(e))*(.35+.65*pow(.5+.5*sin(t*(.6+s)+s*40.),2.))*(1.-.8*o.y);}',
 ' if(steam.w>0.){float up=(steam.y-o.y)/steam.w;if(up>0.&&up<1.){float c=(o.x-steam.x)/steam.z-sin(up*5.-t*.8)*.40*up;col+=vec3(1.,.93,.84)*.34*smoothstep(.40,.80,n(vec2(c*2.4+4.,up*3.-t*.45))*.6+n(vec2(c*5.5,up*6.-t*.8+9.))*.4)*exp(-c*c*2.)*smoothstep(0.,.15,up)*(1.-up);}}',
 ' gl_FragColor=vec4(col,1.);}'].join('\n');
 var MW=1672,gc=document.createElement('canvas');gc.width=MW;gc.height=MW*3/4;var g=gc.getContext('webgl',{antialias:false,alpha:false});if(!g)return;
 var pr=g.createProgram();[[g.VERTEX_SHADER,VS],[g.FRAGMENT_SHADER,FS]].forEach(function(x){var o=g.createShader(x[0]);g.shaderSource(o,x[1]);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.error(g.getShaderInfoLog(o));g.attachShader(pr,o)});
 g.bindAttribLocation(pr,0,'p');g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))return;g.useProgram(pr);
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);
 var U={};['I','M','L','t','hor','fog','band','fl','crop','im','bob','fall','rip','fog2','glow','dap','piv','dust','steam','run'].forEach(function(x){U[x]=g.getUniformLocation(pr,x)});g.uniform1i(U.I,0);g.uniform1i(U.M,1);g.uniform1i(U.L,2);
 function tex(s){var t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,s);[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T].forEach(function(x){g.texParameteri(g.TEXTURE_2D,x,g.CLAMP_TO_EDGE)});[g.TEXTURE_MIN_FILTER,g.TEXTURE_MAG_FILTER].forEach(function(x){g.texParameteri(g.TEXTURE_2D,x,g.LINEAR)});return t}
 var C={};function get(n){return C[n]||(C[n]=(function(){var i=new Image();i.fetchPriority='high';i.src=DIR+n+'.webp'+Q;return i.decode().then(function(){return tex(i)})})())}
 function load(b){return b.p||(b.p=Promise.all([b.img.decode().then(function(){return tex(b.img)}),get(b.k+'-m'),get(b.k+'-l')]).then(function(x){b.t3=x}))}
 function paint(b){var S=SC[b.k],w=b.c.width,h=b.c.height,c=b.card&&!S.full?[S.crop[0]/W,S.crop[1]/H,S.crop[2]/W,S.crop[2]*.75/H]:[0,0,1,1],f=S.fl;
  b.t3.forEach(function(t,i){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t)});
  g.uniform1f(U.t,b.T);g.uniform1f(U.hor,S.hor);g.uniform4fv(U.fog,S.fog);g.uniform4fv(U.band,S.band);g.uniform4fv(U.crop,c);g.uniform4fv(U.im,c);
  g.uniform4fv(U.fl,[0,1,2].reduce(function(a,i){var q=f&&f[i];return a.concat(q?[q[0]/W,q[1]/H,q[2]/W,q[3]/H]:[0,0,0,0])},[]));g.uniform1f(U.glow,S.glow||1);g.uniform4fv(U.fall,S.fall||[0,0,0,0]);g.uniform3fv(U.rip,S.rip?[S.rip[0]/W,S.rip[1]/H,S.rip[2]]:[0,0,0]);g.uniform3fv(U.fog2,S.fog2||S.fog.slice(0,3));g.uniform1f(U.dap,S.dap||0);g.uniform1f(U.dust,S.dust||0);g.uniform1f(U.run,S.run||0);g.uniform4fv(U.steam,S.steam?[S.steam[0]/W,S.steam[1]/H,S.steam[2]/W,S.steam[3]/H]:[0,0,0,0]);g.uniform4fv(U.piv,[0,1,2].reduce(function(a,i){var q=S.piv&&S.piv[i];return a.concat(q?[q[0]/W,q[1]/H,q[2],q[3]/H]:[0,0,0,0])},[]));g.uniform2fv(U.bob,S.bob?[S.bob[0]/W,S.bob[1]/H]:[0,0]);
  g.viewport(0,gc.height-h,w,h);g.drawArrays(g.TRIANGLE_STRIP,0,4);b.x.drawImage(gc,0,0,w,h,0,0,w,h)}
 function size(b){var d=Math.min(devicePixelRatio||1,1.6),F=b.card&&SC[b.k].full,w=Math.min(F?1200:b.card?960:MW,Math.round((F?Math.max(b.c.clientWidth,b.c.clientHeight*W/H):b.c.clientWidth)*d)),h=Math.round(w*(b.card&&!F?.75:H/W));if(w&&b.c.width!==w){b.c.width=w;b.c.height=h}}
 var live=[],raf=0,last=0;function go(){if(!raf&&live.length&&!document.hidden)raf=requestAnimationFrame(tick)}
 function tick(n){raf=0;if(!live.length||document.hidden)return;raf=requestAnimationFrame(tick);if(n-last<30)return;var dt=Math.min(n-last,100)/1000;last=n;live.forEach(function(b){b.T+=dt;paint(b)})}
 var io=new IntersectionObserver(function(es){es.forEach(function(e){var b=e.target._b;b.want=e.isIntersecting;if(b.want)load(b).then(function(){if(b.want&&live.indexOf(b)<0){size(b);paint(b);b.box.classList.add('mo-on');live.push(b);go()}}).catch(function(x){b.p=null;console.error('modern',b.k,x)});else{var i=live.indexOf(b);if(i>=0)live.splice(i,1)}})},{rootMargin:'60px'});
 window.MODERN={live:live,scan:function(){document.querySelectorAll('.mm').forEach(function(x){if(x._b)return;var c=document.createElement('canvas'),i=x.querySelector('img');i.after(c);x._b={box:x,k:x.dataset.k,card:'card' in x.dataset,img:i,c:c,x:c.getContext('2d'),T:0,at:function(t){this.T=t;paint(this);return c.toDataURL('image/jpeg',.92)}};io.observe(x)})}};
 MODERN.scan();addEventListener('resize',function(){live.forEach(function(b){size(b);paint(b)})});document.addEventListener('visibilitychange',function(){last=performance.now();go()});
})();
