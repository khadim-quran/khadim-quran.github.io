// أي زر أو شريط يظهر فوق الصفحة: يُسحب إلى أي مكان، ومعه (إن طُلب) دائرة ✕ أسفل الشاشة لإخفائه. اللمسة العادية تبقى ضغطة
(()=>{if(window.khDrag)return;const st=document.createElement('style');st.textContent='.kdz{position:fixed;left:50%;bottom:calc(26px + env(safe-area-inset-bottom));width:66px;height:66px;margin-left:-33px;border-radius:50%;background:#3b1a22e6;color:#fdf1d3;display:grid;place-items:center;font:700 30px/1 system-ui;z-index:2147483000;box-shadow:0 0 0 3px #fdf1d3aa,0 8px 24px #0007;transition:transform .15s}.kdz.on{transform:scale(1.3);background:#b3261e}.kdg_{transition:none!important;cursor:grabbing!important}';document.head.append(st);
window.khDrag=(el,o={})=>{const K=o.key&&'khadim-pos-'+o.key;let g=null,z=null,mv=false;if(!o.only)el.style.touchAction='none';
const put=(x,y)=>{o.cls&&el.classList.add(o.cls);const w=el.offsetWidth,h=el.offsetHeight,m=6;const f=o.out&&w>o.out?w-o.out:-m;x=Math.max(-f,Math.min(innerWidth-w+f,x));y=Math.max(m,Math.min(innerHeight-h-m,y));for(const[k,v]of[['position','fixed'],['right','auto'],['bottom','auto'],['left',x+'px'],['top',y+'px'],['transform','none'],['margin','0']])el.style.setProperty(k,v,'important');return[x,y]};
const back=()=>{if(!K)return;try{const p=JSON.parse(localStorage.getItem(K));if(p&&el.offsetWidth)put(p[0]*innerWidth,p[1]*innerHeight)}catch(e){}};
const over=e=>{const r=z.getBoundingClientRect();return Math.hypot(e.clientX-r.left-r.width/2,e.clientY-r.top-r.height/2)<74};
el.addEventListener('pointerdown',e=>{if(e.button)return;if(o.only&&!e.target.closest(o.only)||o.any&&e.target.closest('input,select,textarea'))return;const r=el.getBoundingClientRect();g={x:e.clientX,y:e.clientY,l:r.left,t:r.top,i:e.pointerId};mv=false});
const move=e=>{if(!g||e.pointerId!==g.i)return;const x=e.clientX-g.x,y=e.clientY-g.y;if(!mv){if(Math.hypot(x,y)<7)return;mv=true;el.classList.add('kdg_');if(o.hide){z=document.createElement('div');z.className='kdz';z.textContent='✕';document.body.append(z)}}e.cancelable&&e.preventDefault();e.stopPropagation();put(g.l+x,g.t+y);if(z)z.classList.toggle('on',over(e))};
const up=e=>{if(!g||e.pointerId!==g.i)return;const d=mv,h=z&&over(e);g=null;el.classList.remove('kdg_');if(z){z.remove();z=null}if(!d)return;e.stopPropagation();if(h){o.hide();return}const r=el.getBoundingClientRect();if(K)try{localStorage.setItem(K,JSON.stringify([r.left/innerWidth,r.top/innerHeight]))}catch(x){}o.on&&o.on();setTimeout(()=>mv=false,60)};
addEventListener('pointermove',move,{capture:true,passive:false});addEventListener('pointerup',up,true);addEventListener('pointercancel',up,true);
el.addEventListener('click',e=>{if(mv){e.preventDefault();e.stopPropagation();mv=false}},true);addEventListener('resize',()=>{if(el.isConnected&&el.style.left){const r=el.getBoundingClientRect();if(r.width)put(r.left,r.top)}});requestAnimationFrame(back);return{put,back}}})();

// دائرة القلم (30 ديسمبر 2026): واحدة في المصاحف والكتب والاختبارات. خافتة وظاهرة دائمًا، تُسحب وتلزق في أقرب حرف، ومكانها محفوظ، وتتنحى عن اليد أثناء الكتابة.
// khPen({tap, bar, min, label, el?}) : tap عند الضغط، وbar الشريط الذي يفتح في مكانها، وmin أعلى موضع مسموح (ارتفاع الشريط العلوي الظاهر)
(()=>{if(window.khPen)return;
const PEN='<svg viewBox="0 0 24 24" aria-hidden="true"><path class="b" d="M4 20l1.100-4.800L16.300 4a2 2 0 0 1 2.900 0l.8.800a2 2 0 0 1 0 2.900L8.800 18.900z"/><path d="M14.200 6.100l3.700 3.700M4 20l2.700-.6-2.100-2.100z"/></svg>',
HAND='<svg viewBox="0 0 24 24" aria-hidden="true"><path class="h" d="M9 12V5a1.500 1.500 0 0 1 3 0v5.500l5.400 1.200a2 2 0 0 1 1.500 2.300L18 20h-7.500l-4.700-5.600a1.500 1.500 0 0 1 2.300-1.900z"/></svg>';
window.khPen=o=>{const KEY='khadim-pos-pen',W=48,G=4,e=o.el||document.createElement('button');e.type='button';e.className='khpen'+(o.cls?' '+o.cls:'');e.innerHTML=PEN;o.label&&(e.setAttribute('aria-label',o.label),e.title=o.label);if(!e.isConnected)document.body.append(e);
let P={s:1,y:0};try{const p=JSON.parse(localStorage.getItem(KEY));if(p&&typeof p.y==='number')P=p}catch(x){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(P))}catch(x){}},min=()=>Math.max(G,o.min&&o.min()||0)+G;
let away=0,bk=0;const top=()=>Math.max(min(),Math.min(innerHeight-W-G,P.y*innerHeight)),at=(s,y)=>{e.style.setProperty('left',(s?innerWidth-W-G:G)+'px','important');e.style.setProperty('top',y+'px','important')};
const place=()=>{if(!d&&!away)at(P.s,top())};
// السحب، ثم الالتصاق بأقرب حرف
let d=null;e.addEventListener('pointerdown',v=>{if(v.button)return;v.stopPropagation();const r=e.getBoundingClientRect();d={i:v.pointerId,x:v.clientX-r.left,y:v.clientY-r.top,a:v.clientX,b:v.clientY,m:0};try{e.setPointerCapture(v.pointerId)}catch(x){}});
e.addEventListener('pointermove',v=>{if(!d||v.pointerId!==d.i)return;if(!d.m&&Math.hypot(v.clientX-d.a,v.clientY-d.b)<8)return;d.m=1;e.classList.add('mv');v.preventDefault();e.style.setProperty('left',Math.max(0,Math.min(innerWidth-W,v.clientX-d.x))+'px','important');e.style.setProperty('top',Math.max(0,Math.min(innerHeight-W,v.clientY-d.y))+'px','important')});
let ate=0;const up=v=>{if(!d||v.pointerId!==d.i)return;const g=d;d=null;e.classList.remove('mv');if(!g.m){ate=Date.now();o.tap&&o.tap()}else{ate=Date.now();const r=e.getBoundingClientRect();P={s:r.left+W/2>innerWidth/2?1:0,y:r.top/innerHeight};save();away=0;place()}};
e.addEventListener('pointerup',up);e.addEventListener('pointercancel',v=>{if(d&&d.i===v.pointerId){d=null;e.classList.remove('mv');place()}});
// الضغطة تعمل مع رفع الإصبع مباشرة، والنقر من لوحة المفاتيح وحده يمر من هنا
e.addEventListener('click',v=>{v.stopPropagation();v.preventDefault();if(!v.detail&&Date.now()-ate>350)o.tap&&o.tap()});
addEventListener('resize',place);
const api={el:e,place,
 // لون القلم المختار، والوضع الفعلي: القلم يكتب أو اللمس يتصفح
 look(c,touch,on){e.style.setProperty('--k',c||'#7a6a58');const t=touch?'1':'';if(e.dataset.h!==t){e.dataset.h=t;e.innerHTML=touch?HAND:PEN}e.classList.toggle('on',!!on)},
 // الشريط يفتح في مكان الدائرة، وإن سُحب حُفظ مكانه وتبعته الدائرة
 bar(b){const w=b.offsetWidth,h=b.offsetHeight;if(!w)return;const m=6,x=P.x!=null?P.x*innerWidth:P.s?innerWidth-w-m:m;b.classList.add('kdp');for(const[k,v]of[['position','fixed'],['right','auto'],['bottom','auto'],['left',Math.max(m,Math.min(innerWidth-w-m,x))+'px'],['top',Math.max(min(),Math.min(innerHeight-h-m,top()))+'px'],['transform','none'],['margin','0']])b.style.setProperty(k,v,'important')},
 moved(b){const r=b.getBoundingClientRect();P={s:r.left+r.width/2>=innerWidth/2-1?1:0,y:r.top/innerHeight,x:r.left/innerWidth};save();place()},
 // اليد تكتب قربها: تنتقل إلى الحرف الآخر حتى تنتهي الكتابة. اليد غالبًا أسفل سن القلم، فالمساحة أسفله أوسع
 dodge(x,y){clearTimeout(bk);const near=(s,t)=>{const cx=s?innerWidth-W/2-G:W/2+G,cy=t+W/2;return Math.abs(cx-x)<120&&y-cy<90&&cy-y<230};const y0=top();if(!near(P.s,y0)&&!away)return;if(!near(P.s,y0)){away=0;at(P.s,y0);return}
  const o_=[[1-P.s,y0],[P.s,y>innerHeight/2?min():innerHeight-W-G],[1-P.s,y>innerHeight/2?min():innerHeight-W-G]].find(a=>!near(...a));if(o_){away=1;at(...o_)}},
 rest(){clearTimeout(bk);bk=setTimeout(()=>{away=0;place()},1600)}};place();return api}})();
