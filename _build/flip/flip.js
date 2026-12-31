// تقليب الصفحة كالورق (الوضع الافتراضي) أو بالسحب العادي. ومع الورق: الصفحة اليمنى واليسرى وجه واحد مفتوح، فالانتقال بينهما سحب، والورقة تُقلب بعد اليسرى فقط (طلب د. إسلام، 26 ديسمبر)، وصوت التقليب. الاختيار من الضبط، ويُحفظ على الجهاز
(()=>{
const me=document.documentElement.lang,X={ar:{h:'طَرِيقَةُ تَقْلِيبِ الصَّفْحَة',a:'مِثْلُ وَرَقِ الْمُصْحَف',b:'سَحْبٌ عَادِيّ',s:'صَوْتُ تَقْلِيبِ الصَّفْحَة'},en:{h:'How pages turn',a:'Like a paper page',b:'Simple slide',s:'Page-turning sound'},ur:{h:'صفحہ پلٹنے کا انداز',a:'کاغذ کے ورق کی طرح',b:'عام سرکنا',s:'صفحہ پلٹنے کی آواز'}}[me];
const B=document.body,calm=matchMedia('(prefers-reduced-motion:reduce)').matches,get=()=>({m:calm?0:1,s:0,...LS.g('turn',{})}),set=(k,v)=>{LS.s('turn',{...LS.g('turn',{}),[k]:v});B.classList.toggle('pturn',!!get().m)};
B.classList.toggle('pturn',!!get().m);
// ---- الصوت: تسجيلات حقيقية قصيرة، ولا تعمل إلا إذا قلّب القارئ بيده
let fx=null,bufs=null,raw=null,last=0,nth=0;
const load=()=>raw=raw||Promise.all([1,2,3].map(i=>fetch('tools/page-'+i+'.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}))).catch(()=>raw=null);
const mic=()=>B.classList.contains('smc');// التسميع يسمع الميكروفون: لا صوت تقليب معه
const wake=()=>{if(!get().s||mic())return;try{fx=fx||new(window.AudioContext||window.webkitAudioContext)();if(fx.state!=='running')fx.resume().catch(()=>{});
 bufs=bufs||load().then(a=>a?Promise.all(a.map(b=>new Promise((o,n)=>fx.decodeAudioData(b.slice(0),o,n)))):null).catch(()=>null).then(b=>{if(!b)bufs=null;return b})}catch(e){}};
const play=force=>{if(!get().s||mic()||!force&&Date.now()-last>2500)return;wake();if(!bufs)return;const t=Date.now();bufs.then(b=>{if(!b||Date.now()-t>1200)return;const n=fx.createBufferSource(),v=fx.createGain();n.buffer=b[nth++%b.length];v.gain.value=.55;n.connect(v).connect(fx.destination);n.start();window.khFlip=(window.khFlip||0)+1})};
for(const t of['pointerdown','pointerup','touchend','keydown','wheel'])addEventListener(t,()=>{last=Date.now();wake()},{capture:true,passive:true});
if(get().s)setTimeout(load,2500);
{let i0=null;book.addEventListener('scroll',e=>{if(e.target!==book)return;const i=Math.round(Math.abs(book.scrollLeft)/(book.clientWidth||1));if(i0!==null&&Math.abs(i-i0)===1&&!paper())play();i0=i},{passive:true})}
// ---- الورقة: خط الطي هو منتصف المسافة بين ركن الصفحة ومكانه الجديد
const paper=()=>get().m&&!wide&&!B.classList.contains('zm')&&!document.hidden;
const mul=(a,b)=>[a[0]*b[0]+a[2]*b[1],a[1]*b[0]+a[3]*b[1],a[0]*b[2]+a[2]*b[3],a[1]*b[2]+a[3]*b[3],a[0]*b[4]+a[2]*b[5]+a[4],a[1]*b[4]+a[3]*b[5]+a[5]];
const inv=m=>[m[3],-m[1],-m[2],m[0],m[2]*m[5]-m[3]*m[4],m[1]*m[4]-m[0]*m[5]];// محدد المصفوفة = 1
const css=m=>'matrix('+m.map(v=>v.toFixed(5)).join(',')+')',el=(c,p)=>{const d=document.createElement('div');d.className=c;p&&p.append(d);return d};
let F=null;
const base=p=>two?Math.floor((p-1)/2)*2+1:p;
// مكان الصفحة داخل المصحف وهي معروضة
const rect=p=>{const s=book.children[p-1],g=s&&s.querySelector('.page');if(!g)return null;const a=s.getBoundingClientRect(),b=g.getBoundingClientRect();return{x:b.left-a.left+(two&&p%2?book.clientWidth/2:0),y:b.top-a.top,w:b.width,h:b.height}};
const face=(p,r,par,c)=>{const d=el('pt-pb '+(p%2?'r':'l')+(c?' '+c:''),par),q=rect(p)||r;d.style.cssText=`left:${q.x}px;top:${q.y}px;width:${q.w}px;height:${q.h}px`;const gs=p&&book.children[p-1],g=gs&&gs.querySelector('.page');if(g)d.append(g.cloneNode(true));else{d.classList.add('pt-pbl');if(p)d.dataset.w=p}d.R=q;return d};
// من اليمنى إلى يسراها أو العكس: الصفحتان متجاورتان وتتحركان معًا
const same=d=>!two&&(cur%2?d>0&&cur<NP:d<0);
function slide(d){const n=cur+d;render(cur);render(n);const R=rect(cur);if(!R)return null;const k=book.getBoundingClientRect(),W=k.width,o=el('');o.id='ptn';o.className='pt-sl';o.style.cssText=`left:${k.left}px;top:${k.top}px;width:${W}px;height:${k.height}px`;
 const bg=getComputedStyle(book).backgroundColor;if(bg!=='rgba(0, 0, 0, 0)')o.style.background=bg;else o.style.background=getComputedStyle(B).backgroundColor;
 const w=el('pt-pi pt-tr',o);w.style.cssText=`width:${W}px;height:${k.height}px`;face(cur,R,w);const h=el('pt-pi',w);h.style.cssText=`left:${-d*W}px;width:${W}px;height:${k.height}px`;face(n,R,h);return{sl:1,d,n,o,R,W,w,x:0,t:0,low:true}}
const move=(f,x)=>{f.x=x;f.t=Math.abs(x)/f.W;f.w.style.transform=`translateX(${x.toFixed(2)}px)`};
function open(d){ // d=1 للأمام، -1 للخلف
 if(same(d))return slide(d);
 const b=base(cur),n=b+d*(two?2:1);if(n<1||n>NP)return null;
 for(const p of two?[b,b+1,n,n+1]:[b,n])if(p<=NP)render(p);
 const fr=two?(d>0?b+1:b):(d>0?b:n),R=rect(fr)||rect(cur);if(!R)return null;
 const o=el('');o.id='ptn';const k=book.getBoundingClientRect();o.style.cssText=`left:${k.left}px;top:${k.top}px;width:${k.width}px;height:${k.height}px`;
 const bg=getComputedStyle(book).backgroundColor;o.style.background=bg==='rgba(0, 0, 0, 0)'?getComputedStyle(B).backgroundColor:bg;
 const g=two&&d<0?1:-1,s=g<0?R.x+R.w:R.x,K=Math.ceil(Math.hypot(R.w,R.h)*1.6);
 if(two)face(d>0?b:b+1,R,o);
 face(two?(d>0?n+1:n):(d>0?n:b),R,o);
 const u=el('pt-pb pt-pk',o);u.style.cssText=`left:${R.x}px;top:${R.y}px;width:${R.w}px;height:${R.h}px`;const s1=el('pt-ps pt-s1',u);s1.innerHTML='<i></i>';
 const sw=Math.min(90,R.w*.16);s1.style.cssText=`width:${sw}px;height:${2*K}px`;
 const w=el('pt-pw',o);w.style.cssText=`width:${K}px;height:${2*K}px`;
 const fi=el('pt-pi',w);face(fr,R,fi);const bi=el('pt-pi',w),mr={x:2*s-R.x-R.w,y:R.y,w:R.w,h:R.h};
 const bk=two?face(d>0?n:n+1,mr,bi,'pt-bk1'):face(0,mr,bi,'pt-bk1');
 const bq=el('pt-pb pt-pk',bi);bq.style.cssText=bk.style.cssText;const s2=el('pt-ps pt-s2',bq);s2.innerHTML='<i></i>';s2.style.cssText=`width:${R.w*.5}px;height:${2*K}px`;
 return{d,n,o,R,g,s,K,w,fi,bi,s1,s2,sw,q:bk.R,rev:!two&&d<0,low:true}}
function draw(f,P){const{R,g,s,K}=f,cy=f.low?R.y+R.h:R.y,oy=f.low?R.y:R.y+R.h,C=[s+g*R.w,cy];let[x,y]=P;
 for(const[ox,py,m]of[[s,oy,Math.hypot(R.w,R.h)],[s,cy,R.w]]){const a=x-ox,b=y-py,l=Math.hypot(a,b);if(l>m){x=ox+a*m/l;y=py+b*m/l}}
 if(Math.abs(x-C[0])<1)x=C[0]-g;f.P=[x,y];
 const vx=x-C[0],vy=y-C[1],l=Math.hypot(vx,vy),a=vx/l,b=vy/l,mx=(x+C[0])/2,my=(y+C[1])/2,k=mx*a+my*b;
 const M=[a,b,-b,a,mx+K*b,my-K*a],I=inv(M),T=mul([1-2*a*a,-2*a*b,-2*a*b,1-2*b*b,2*k*a,2*k*b],[-1,0,0,1,2*s,0]);
 f.w.style.transform=css(M);f.fi.style.transform=css(I);f.bi.style.transform=css(mul(I,T));
 f.s1.style.transform=css(mul([1,0,0,1,-R.x,-R.y],mul(M,[1,0,0,1,-f.sw,0])));
 f.s2.style.transform=css(mul([1,0,0,1,-f.q.x,-f.q.y],mul(inv(T),M)));
 const t=l/(2*R.w);f.s1.style.opacity=Math.min(1,t*6)*Math.min(1,(1.02-t)*4);f.t=t}
const show=f=>{F=f;book.after(f.o);if(f.sl)return move(f,0);const c=[f.s+f.g*f.R.w,f.R.y+f.R.h];draw(f,f.rev?[2*f.s-c[0],c[1]]:c)};
const kill=()=>{if(!F)return;cancelAnimationFrame(F.raf);F.o.remove();F=null};
// صفحة كانت لا تزال تُحمَّل: توضع في مكانها حين تصل
const fill=f=>f.o.querySelectorAll('[data-w]').forEach(d=>{const p=+d.dataset.w,s=book.children[p-1],g=s&&s.querySelector('.page');if(!g)return;const q=rect(p);delete d.dataset.w;d.classList.remove('pt-pbl');d.append(g.cloneNode(true));d.style.left=q.x+'px';d.style.top=q.y+'px';d.style.width=q.w+'px';d.style.height=q.h+'px'});
function runS(ok){const f=F,a=f.x,z=ok?f.d*f.W:0,ms=Math.max(160,(f.drag?340:420)*Math.pow(Math.abs(z-a)/f.W,.5));let t0=0,w=0;
 const step=t=>{if(F!==f)return;if(!f.drag&&w++<2){f.raf=requestAnimationFrame(step);return}t0=t0||t;const u=Math.min(1,(t-t0)/ms),q=1-Math.pow(1-u,3);move(f,a+(z-a)*q);fill(f);if(u<1)f.raf=requestAnimationFrame(step);else kill()};f.raf=requestAnimationFrame(step)}
function run(ok){if(F.sl)return runS(ok);const f=F,{R,g,s}=f,cy=f.low?R.y+R.h:R.y,A=f.P,over=ok!==f.rev,E=[over?s-g*R.w:s+g*R.w,cy],far=Math.abs(E[0]-A[0])/(2*R.w),ms=Math.max(240,(two?820:640)*Math.pow(far,.7)),up=(f.low?-1:1)*R.h*.13*far;let t0=0,w=0;
 const step=t=>{if(F!==f)return;if(!f.drag&&w++<2){f.raf=requestAnimationFrame(step);return}t0=t0||t;const u=Math.min(1,(t-t0)/ms),e=f.drag?1-Math.pow(1-u,2.4):u<.5?2.6*u*u*(1-u*.462):1-Math.pow(1-u,2.6)*1.0,q=f.drag?e:(1-Math.cos(Math.PI*Math.pow(u,.92)))/2;
  draw(f,[A[0]+(E[0]-A[0])*q,A[1]+(E[1]-A[1])*q+up*Math.sin(Math.PI*q)]);fill(f);if(u<1)f.raf=requestAnimationFrame(step);else kill()};
 f.raf=requestAnimationFrame(step)}
const _go=go;go=function(p,sm){p=Math.max(1,Math.min(NP,p));const d=base(p)-base(cur),n=two?2:1;
 if(sm&&get().m&&!wide){if(F)kill();if(paper()&&Math.abs(d)===n){const f=open(Math.sign(d));if(f){show(f);_go.call(this,p,false);run(true);if(!f.sl)play();return}}return _go.call(this,p,false)}
 kill();return _go.apply(this,arguments)};
const _lay=layout;layout=function(){kill();return _lay.apply(this,arguments)};
// ---- السحب بالإصبع أو القلم أو الماوس: الورقة تتبع اليد
let D0=null,mute=0;
book.addEventListener('pointerdown',e=>{D0=null;if(!e.isPrimary||e.button||!paper()||drawing()||!$('mn').hidden)return;D0={id:e.pointerId,x:e.clientX,y:e.clientY}});
const drop=()=>{if(D0&&D0.on&&F&&F.drag)kill();D0=null};
addEventListener('pointerdown',e=>{if(!e.isPrimary)drop()},true);
book.addEventListener('pointermove',e=>{const c=D0;if(!c||c.id!==e.pointerId)return;if(e.pointerType==='mouse'&&!(e.buttons&1)){drop();return}
 const dx=e.clientX-c.x,dy=e.clientY-c.y;
 if(!c.on){if(long||!paper()){D0=null;return}if(Math.hypot(dx,dy)<11)return;if(Math.abs(dx)<1.1*Math.abs(dy)){D0=null;return}
  kill();const f=open(dx>0?1:-1);if(!f){D0=null;mute=Date.now();return}const k=book.getBoundingClientRect();f.low=c.y-k.top>f.R.y+f.R.h*.35;f.drag=1;show(f);c.on=1;c.v=[[e.timeStamp,e.clientX]];try{book.setPointerCapture(e.pointerId)}catch(x){}
  const a=c.x-k.left,W=2*f.R.w,to=dx>0?k.width-a:a;c.f=Math.max(1,Math.min(2.2,W/Math.max(60,to)))}
 const f=F;if(!f||!f.drag){D0=null;return}c.v.push([e.timeStamp,e.clientX]);if(c.v.length>6)c.v.shift();
 if(f.sl){move(f,Math.max(-f.W,Math.min(f.W,dx*f.d>0?dx:0)));fill(f);return}
 const cy=f.low?f.R.y+f.R.h:f.R.y,m=dx*f.d>0?dx*c.f:0,x0=f.rev?f.s-f.g*f.R.w:f.s+f.g*f.R.w;draw(f,[x0+m,cy+dy*.6+(f.low?-1:1)*Math.min(30,Math.abs(m)*.08)]);fill(f)});
const up=e=>{const c=D0;if(!c||c.id!==e.pointerId)return;D0=null;if(!c.on||!F||!F.drag)return;mute=Date.now();const f=F,a=c.v[0],b=c.v[c.v.length-1],v=e.timeStamp-b[0]>90?0:(b[1]-a[1])/Math.max(1,b[0]-a[0])*f.d,t=f.rev?1-f.t:f.t,ok=e.type==='pointerup'&&(v>.25||t>.24&&v>-.2);
 if(ok){_go(two?f.n:f.n,false);paint();if(!f.sl)play()}run(ok)};
for(const t of['pointerup','pointercancel'])addEventListener(t,up,true);
book.addEventListener('click',e=>{if(Date.now()-mute<350){mute=0;e.stopImmediatePropagation();e.preventDefault()}},true);
// لوحة اللمس في الكمبيوتر: سحبة بإصبعين يمينًا أو شمالًا = صفحة واحدة
{let sum=0,t0=0,lock=false;book.addEventListener('wheel',e=>{if(e.ctrlKey||!paper()||Math.abs(e.deltaX)<=Math.abs(e.deltaY))return;const t=Date.now();if(t-t0>160){sum=0;lock=false}t0=t;if(lock)return;sum+=e.deltaX;if(Math.abs(sum)>45){lock=true;$(sum<0?'nx':'pv').click()}},{passive:true})}
// ---- الضبط
window.khTurn={get,set,ui:sw=>`<h3>${X.h}</h3><div class="sg"><button data-pt="1" aria-pressed="${!!get().m}">${X.a}</button><button data-pt="0" aria-pressed="${!get().m}">${X.b}</button></div>${sw('s-fs',X.s,get().s)}`,
 wire:()=>{$('sh').querySelectorAll('[data-pt]').forEach(b=>b.onclick=()=>{set('m',+b.dataset.pt);$('sh').querySelectorAll('[data-pt]').forEach(x=>x.setAttribute('aria-pressed',x===b))});$('s-fs').onchange=e=>{e.target.blur();set('s',e.target.checked?1:0);if(e.target.checked){wake();play(true)}}}};
})();
