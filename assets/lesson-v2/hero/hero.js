/* يحرّك صورة الغلاف: بحيرة تتموّج وضباب ينساب، والقارب طبقة مستقلّة فوقها تهتزّ وتتغيّر حجمًا ولونًا.
   data-motion قوّة الحركة · data-scale حجم القارب · data-tone لون الخشب.
   بلا WebGL أو مع «تقليل الحركة» تبقى الصورة ثابتة كما هي. */
(function(){
 var box=document.querySelector('.hv');if(!box||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 var im=box.querySelector('img'),c=document.createElement('canvas'),g=c.getContext('webgl',{antialias:false,alpha:true,premultipliedAlpha:true});if(!g)return;
 var VS='attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
 var FS=['precision highp float;varying vec2 v;uniform sampler2D I,M;uniform float t;',
 'float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}',
 'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}',
 'float fb(vec2 p){return n(p)*.55+n(p*2.1+7.)*.3+n(p*4.3+19.)*.15;}',
 'uniform sampler2D B;uniform float am,sc;uniform vec3 tone;',
 /* من موضع الشاشة إلى موضعه في قصاصة القارب: تصغير حول خطّ الماء ثمّ ميل خفيف */
 'vec2 cut(vec2 p){vec2 A=vec2(.4990,.8060),d=(p-A)*vec2(1.7768,1.);float r=am*(sin(t*.55+1.)*.012+sin(t*.31)*.006);d=mat2(cos(r),sin(r),-sin(r),cos(r))*d;',
 ' d.y+=am*(sin(t*.83)*.0042+sin(t*.47+2.)*.0022);d.x+=am*sin(t*.29)*.004;d/=sc;vec2 o=vec2(.4990,.8180)+d/vec2(1.7768,1.);',
 ' return (o*vec2(1672.,941.)-vec2(540.,600.))/vec2(590.,330.);}',
 'float ins(vec2 p){vec2 s=step(vec2(.004),p)*step(p,vec2(.996));return s.x*s.y;}',
 /* لون القارب وانعكاسه معًا: تشبّع الخشب ثمّ صبغته */
 'vec3 paint(vec3 b){float lu=dot(b,vec3(.3,.59,.11));vec3 x=mix(vec3(lu),b,tone.x);return mix(x,lu*vec3(.34,.62,.58),tone.y*smoothstep(.0,.10,b.r-b.b))*tone.z;}',
 'void main(){',
 /* الموج يصغر ويتقارب كلّما اقترب من الأفق */
 ' float p=max(v.y-.661,0.),w=smoothstep(.0,.05,p),k=1./(p+.07);',
 ' vec2 q=vec2((v.x-.5)*k*1.5,k*2.6);',
 ' float a=fb(q*vec2(1.,2.)+vec2(t*.13,t*.50))-.5,b=fb(q*vec2(1.6,3.)-vec2(t*.17,-t*.40)+31.)-.5;',
 ' vec2 e=w*vec2(a*.016+b*.008,(a+b)*.011)*(.35+p*2.2)*am;',
 ' vec3 col=texture2D(I,vec2(v.x+e.x,min(v.y+e.y,.9995))).rgb+w*(a+b)*.060*am;',
 /* الضباب أمام التلال */
 ' float s=smoothstep(.38,.52,v.y)*(1.-smoothstep(.62,.71,v.y));',
 ' float m=fb(vec2(v.x*2.6-t*.055,v.y*9.+t*.018))*.65+fb(vec2(v.x*5.+t*.040,v.y*15.)+50.)*.35;',
 ' col=mix(col,vec3(.865,.895,.89),s*smoothstep(.34,.70,m)*min(.5+.16*am,.85));',
 /* حلقات خفيفة تخرج من القارب */
 ' vec2 rd=(v-vec2(.499,.826))*vec2(1.7768,5.2)/sc;float l=length(rd),rg=sin(l*46.-t*1.9)*smoothstep(.27,.36,l)*(1.-smoothstep(.38,.80,l));',
 ' col+=w*rg*.020*am;',
 ' vec2 f=cut(v+e*vec2(1.5,1.)*smoothstep(.79,.84,v.y));float rm=texture2D(M,f).g*ins(f);col=mix(col,paint(texture2D(B,f).rgb),rm*.94);',
 ' vec2 c=cut(v);float hm=texture2D(M,c).r*ins(c);vec3 bt=texture2D(B,c).rgb;',
 ' col=mix(col,paint(bt),hm);',
 ' gl_FragColor=vec4(col,1.);}'].join('\n');
 function sh(k,s){var o=g.createShader(k);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw new Error(g.getShaderInfoLog(o));return o}
 var P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,VS));g.attachShader(P,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(P);g.useProgram(P);
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(P,0,'p');g.linkProgram(P);g.useProgram(P);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);
 function tex(i,s,name){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,s);
  [g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T].forEach(function(x){g.texParameteri(g.TEXTURE_2D,x,g.CLAMP_TO_EDGE)});[g.TEXTURE_MIN_FILTER,g.TEXTURE_MAG_FILTER].forEach(function(x){g.texParameteri(g.TEXTURE_2D,x,g.LINEAR)});g.uniform1i(g.getUniformLocation(P,name),i)}
 var U=function(n){return g.getUniformLocation(P,n)},TN={warm:[1,0,1],calm:[.48,0,.94],teal:[.6,1,.92]};
 function set(){var d=box.dataset,n=TN[d.tone]||TN.warm;g.uniform1f(U('am'),+d.motion||1.6);g.uniform1f(U('sc'),+d.scale||1);g.uniform3f(U('tone'),n[0],n[1],n[2])}
 new MutationObserver(set).observe(box,{attributes:true,attributeFilter:['data-motion','data-scale','data-tone']});
 var T=g.getUniformLocation(P,'t'),seen=true,raf=0,last=0,time=0,ready=false;
 function size(){var d=Math.min(devicePixelRatio||1,1.5),w=Math.min(Math.round(c.clientWidth*d),1672),h=Math.round(w*941/1672);if(w&&c.width!==w){c.width=w;c.height=h;g.viewport(0,0,w,h)}}
 /* ٣٠ لقطة في الثانية تكفي حركة بهذا البطء وتوفّر البطّاريّة */
 function draw(n){raf=requestAnimationFrame(draw);if(n-last<32)return;time+=Math.min(n-last,100)/1000;last=n;g.uniform1f(T,time);g.drawArrays(g.TRIANGLE_STRIP,0,4)}
 function run(){var go=ready&&seen&&!document.hidden;if(go&&!raf){last=performance.now();raf=requestAnimationFrame(draw)}else if(!go&&raf){cancelAnimationFrame(raf);raf=0}}
 c.addEventListener('webglcontextlost',function(){box.classList.remove('on');ready=false;run()});
 function ld(n){var i=new Image();i.src=im.src.replace('boat.webp',n);return i.decode().then(function(){return i})}
 Promise.all(['lake.webp','boat-cut-mask.webp','boat-cut.webp'].map(ld)).then(function(x){tex(0,x[0],'I');tex(1,x[1],'M');tex(2,x[2],'B');set();box.appendChild(c);size();g.uniform1f(T,0);g.drawArrays(g.TRIANGLE_STRIP,0,4);ready=true;run();requestAnimationFrame(function(){box.classList.add('on')});
  addEventListener('resize',size);new IntersectionObserver(function(e){seen=e[0].isIntersecting;run()}).observe(box);document.addEventListener('visibilitychange',run)}).catch(function(e){console.warn('hero',e)});
})();
