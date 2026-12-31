// يعيد ترتيب لوحة القلم في المصحف: صف واحد قصير (تراجع، ثم الأدوات بالسحب، ثم المزيد والإغلاق)، والألوان فوقه مع القلم والتظليل والخط فقط. يُسحب من طرفه، وسهم صغير يفتح كل الأدوات. ويصغر مع أول لمسة خارجه أو بعد 6 ثوانٍ إلى دائرة القلم (khPen في drag.js)، وتبقى خافتة وقت القراءة. والتظليل له خمس درجات لكل لون (ضغطة مطوّلة)
(()=>{const g=i=>document.getElementById(i),tl=g('tl'),B=document.body;if(!tl||!g('t-u')||window.KDM||window.KRO)return;document.documentElement.classList.add('pb2');
const d=(c,...e)=>{const x=document.createElement('div');x.className=c;x.append(...e.filter(Boolean));return x},tools=[...tl.querySelectorAll('[data-tool]')],ord=['p','h','e','u','n','x','i'];tools.sort((a,b)=>ord.indexOf(a.dataset.tool)-ord.indexOf(b.dataset.tool));
const LN=document.documentElement.lang,mo=document.createElement('button');mo.type='button';mo.className='ic pbm';mo.setAttribute('aria-label',{ar:'كُلُّ الْأَدَوَات',en:'All tools',ur:'تمام اوزار',fr:'Tous les outils',id:'Semua alat'}[LN]||'…');mo.innerHTML='<svg viewBox="0 0 24 24"><path d="M5 9l7 7 7-7"/></svg>';
tools.forEach(b=>b.title=b.textContent.trim());const row=d('pbr',g('t-g'),g('t-u'),d('pbt',...tools),mo,g('t-q')),op=d('pbo',g('cls'),g('t-w')),mr=d('pbx',g('t-c'),g('t-b'),g('t-p'),g('t-m'));
const keep=g('t-x');[...tl.children].forEach(c=>c!==keep&&c.remove());tl.append(row,op,mr);if(keep){keep.style.display='none';tl.append(keep)}
mo.onclick=e=>{e.stopPropagation();const m=tl.classList.toggle('more');mo.setAttribute('aria-expanded',m);LS.s('tlmore',m?1:0);PF&&PF.bar(tl)};
const pbt=row.querySelector('.pbt'),syn=()=>{requestAnimationFrame(()=>pbt.style.touchAction=pbt.scrollWidth>pbt.clientWidth+2?'pan-x':'none');tl.dataset.t=typeof tool==='undefined'?'':tool;const a=tl.querySelector('.pbt [aria-pressed=true]');a&&a.scrollIntoView&&tl.offsetWidth&&a.scrollIntoView({block:'nearest',inline:'nearest'});tl.offsetWidth&&PF.bar(tl)};// درجات التظليل: من الغامق للفاتح لكل لون، وآخر درجة محفوظة. لون التظليل مستقل عن لون القلم. اللون المحفوظ #rrggbb (الدرجة الوسطى القديمة) أو #rrggbbaa
const AL=[72,55,40,27,16],AD=[50,45,40,24,13],HK=LS.g('hlk',{}),CO=LS.g('colk',{h:col.slice(0,7),o:col.slice(0,7)}),al=(b,i)=>(b==='#222222'?AD:AL)[i],lv=b=>HK[b]??2,enc=(b,i)=>i===2?b:b+Math.round(al(b,i)*2.55).toString(16).padStart(2,'0'),
sol=(b,i)=>'#'+[1,3,5].map(k=>Math.round(255-(255-parseInt(b.slice(k,k+2),16))*al(b,i)/100).toString(16).padStart(2,'0')).join('');
const TX={ar:['دَرَجَةُ اللَّوْن','غَامِق','فَاتِح','مَرِّرْ عَلَى الْكَلِمَاتِ لِتَظْلِيلِهَا. وَلِدَرَجَةِ اللَّوْن: اضْغَطْ مُطَوَّلًا عَلَى «تَظْلِيل»','إِظْهَارُ أَدَوَاتِ الْقَلَم'],en:['Shade','Dark','Light','Slide over the words to highlight them. For the shade, press and hold “Highlight”','Show the pen tools'],ur:['رنگ کی گہرائی','گہرا','ہلکا','الفاظ پر انگلی پھیر کر نمایاں کریں۔ رنگ کی گہرائی کے لیے «تظلیل» کے بٹن کو دبائے رکھیں','قلم کے اوزار دکھائیں'],fr:['Nuance','Foncé','Clair','Glissez sur les mots pour les surligner. Pour la nuance, appuyez longuement sur le surligneur','Afficher les outils du stylet'],id:['Tingkat warna','Gelap','Terang','Geser di atas kata untuk menyorotnya. Untuk tingkat warna, tekan lama tombol stabilo','Tampilkan alat pena']},tx=TX[LN]||TX.en;
const shd=d('pbs');shd.hidden=true;shd.setAttribute('role','group');shd.setAttribute('aria-label',tx[0]);op.after(shd);
const shades=v=>{shd.hidden=!v;if(!v)return;const b=CO.h;shd.innerHTML=`<small>${tx[1]}</small>${AL.map((_,i)=>`<button type="button" data-sh="${i}" aria-pressed="${i===lv(b)}" aria-label="${tx[0]} ${i+1}/5"><i style="--k:${sol(b,i)}"></i></button>`).join('')}<small>${tx[2]}</small>`};
// دائرة القلم هي نفسها #pn: معالجاتها القديمة تُرفع، ومكانها وسحبها من khPen
const pn=g('pn');for(const k of['onpointerdown','onpointermove','onpointerup','onpointercancel','onclick'])pn[k]=null;
const bt_=g('bt'),PF=khPen({el:pn,label:tx[4],tap:()=>{op_=Date.now();if(B.classList.contains('draw'))grow();else{g('b-ed').click();LS.g('tlmore',0)&&tl.classList.add('more')}mo.setAttribute('aria-expanded',tl.classList.contains('more'))},min:()=>{if(!bt_||!B.classList.contains('ui')||B.classList.contains('draw'))return 0;const b=bt_.getBoundingClientRect();return b.height&&b.top>-b.height/2?b.bottom:0}});
// الوضع الفعلي لحظة بلحظة: بعد أول كتابة بالقلم يصير الإصبع للتصفح وحده، فيُنار زر «لمس» مع لمسة الإصبع، وزر الأداة مع القلم
let live='';const eff=e=>tool==='i'?'i':!e||e.pointerType!=='touch'?tool:(typeof penSeen!=='undefined'&&penSeen||window.MU&&MU.near&&MU.near())?'i':tool,
lit=e=>{const v=eff(e);live=v;tl.querySelectorAll('[data-tool]').forEach(b=>{const on=b.dataset.tool===v;b.getAttribute('aria-pressed')!==String(on)&&b.setAttribute('aria-pressed',on);b.classList.toggle('sel',b.dataset.tool===tool&&!on)});PF.look(tool==='h'?sol(CO.h,lv(CO.h)):tool==='e'||tool==='n'||tool==='i'?'':tool==='x'?'#e0453a':col.slice(0,7),v==='i'&&B.classList.contains('draw'),B.classList.contains('draw'))};
for(const k of['pointerdown','pointermove'])addEventListener(k,e=>{if(!B.classList.contains('draw')||e.target.closest&&!e.target.closest('#book'))return;if(k==='pointermove'&&e.pointerType!=='pen')return;eff(e)!==live&&lit(e)},true);
addEventListener('pointerdown',e=>{if(B.classList.contains('draw')&&e.target.closest&&e.target.closest('#book'))requestAnimationFrame(()=>lit(e))});
let lk='';const tu=toolsUI;toolsUI=function(){const h=tool==='h',k=h?'h':'o';if(k!==lk&&lk)col=CO[k];else if(!lk)col=CO[k];else CO[k]=col.slice(0,7);lk=k;col=CO[k];LS.s('col',col);LS.s('colk',CO);const r=tu.apply(this,arguments);
if(h){g('cls').querySelectorAll('[data-c]').forEach(b=>b.firstElementChild.style.setProperty('--k',sol(b.dataset.c,lv(b.dataset.c))));col=enc(col,lv(col));if(!shd.hidden)shades(1)}else shades(0);
lit();syn();return r};
shd.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('[data-sh]');if(!b)return;HK[CO.h]=+b.dataset.sh;LS.s('hlk',HK);shades(0);toolsUI()});
// ضغطة مطوّلة على «تظليل» أو على أي لون معه تفتح الدرجات، والضغطة العادية تستعمل آخر درجة
{let lp=0,x=0,y=0,ate=0;const hb=tl.querySelector('[data-tool=h]'),stop=()=>clearTimeout(lp),at=e=>e.target.closest('[data-tool=h]')||tool==='h'&&e.target.closest('#cls [data-c]'),opn=c=>{ate=1;tool='h';LS.s('tool',tool);if(c.dataset.c){lk='h';col=c.dataset.c}toolsUI();shades(1);navigator.vibrate&&navigator.vibrate(12)};
tl.addEventListener('pointerdown',e=>{ate=0;stop();const c=at(e);if(!c||e.button)return;x=e.clientX;y=e.clientY;lp=setTimeout(()=>opn(c),420)},true);
addEventListener('pointermove',e=>{if(Math.hypot(e.clientX-x,e.clientY-y)>8)stop()},true);['pointerup','pointercancel'].forEach(k=>addEventListener(k,stop,true));
tl.addEventListener('contextmenu',e=>{const c=at(e);if(!c)return;e.preventDefault();stop();if(shd.hidden)opn(c)});
tl.addEventListener('click',e=>{if(ate){ate=0;e.stopPropagation();e.preventDefault();return}if(e.target.closest('[data-tool=h]')&&tool==='h'){e.stopPropagation();shades(shd.hidden)}},true);
hb.addEventListener('click',()=>setTimeout(()=>tool==='h'&&shd.hidden&&toast(tx[3])))}
// الصفحة لا تنكمش تحت الشريط: يُحسب ارتفاعه صفرًا
let still=0;const lay=layout;layout=function(){if(still)return;const s=tl.style.display;if(B.classList.contains('draw'))tl.style.setProperty('display','none','important');try{return lay.apply(this,arguments)}finally{tl.style.display=s}};
const D=window.khDrag&&khDrag(tl,{any:1,cls:'kdp',on:()=>PF.moved(tl)});toolsUI();
let t=0;const pin=()=>g('t-p').getAttribute('aria-pressed')==='true',arm=()=>{clearTimeout(t);t=setTimeout(()=>{if(!B.classList.contains('draw')||B.classList.contains('mini')||pin())return;if(typeof G!=='undefined'&&G||!shd.hidden||tl.contains(document.activeElement)&&document.activeElement.type==='color')return arm();shrink()},6000)};
// التصغير والتكبير بلا إعادة رسم الصفحة: الدائرة تحلّ محل الشريط في مكانه
const quiet=f=>{still=1;try{f()}finally{still=0}},shown=()=>B.classList.contains('draw')&&!B.classList.contains('mini'),shrink=()=>{shades(0);quiet(()=>g('t-m').click())};
// يفتح مع رفع الإصبع مباشرة، والضغطة التي تليها لا تصل إلى زر تحته
let op_=0;const grow=()=>{if(B.classList.contains('mini')){op_=Date.now();quiet(()=>B.classList.remove('mini'))}};
tl.addEventListener('click',e=>{if(e.isTrusted&&e.detail&&Date.now()-op_<350){e.stopImmediatePropagation();e.preventDefault()}},true);
let was=0,cl_='';new MutationObserver(()=>{const v=B.classList.contains('draw')&&!B.classList.contains('mini')?1:0,u=B.className;if(u!==cl_){cl_=u;PF.place()}if(v===was)return;was=v;if(v){PF.bar(tl);syn();arm()}else clearTimeout(t);lit();PF.place()}).observe(B,{attributes:true,attributeFilter:['class']});
['pointerdown','input','scroll'].forEach(k=>tl.addEventListener(k,arm,true));g('book').addEventListener('pointerup',()=>was&&arm(),true);
// أول لمسة خارج الشريط تصغّره. إن كانت ضغطة واحدة فلا تكتب ولا تظلّل، وإن كانت سحبة كُتبت من أولها
let W=null,eat=0;const OUT='#tl,#pn,#sh,#np,#mn,.kdz,.bar,#pl,button:not(#book *),a,input,textarea';
addEventListener('pointerdown',e=>{W=null;eat=0;if(!shown()||pin()||e.button||!e.target.closest||e.target.closest('#tl,#pn'))return;shrink();if(e.target.closest(OUT))return;if(tool==='i')eat=1;else W={id:e.pointerId,x:e.clientX,y:e.clientY}},true);
addEventListener('pointerup',()=>{if(eat){eat=0;long=true}},true);
const wt=()=>W&&typeof G!=='undefined'&&G&&!G.sw&&'phue'.includes(G.t);
const mv=move;move=function(e){if(wt()&&e.pointerId===W.id){if(Math.hypot(e.clientX-W.x,e.clientY-W.y)<8){W.f=W.f||e;return}const f=W.f;W=null;if(f&&f!==e)mv.call(this,f)}return mv.apply(this,arguments)};
const wu=e=>{if(!W||e.pointerId!==W.id)return;if(wt()&&hist.length&&!document.elementsFromPoint(W.x,W.y).some(n=>n.closest&&n.closest('.nbm')))hist.pop();W=null};addEventListener('pointerup',wu,true);addEventListener('pointercancel',wu,true);
// القلم ظاهر خافتًا أعلى الصفحة من أول مرة، ومن أخفاه من الضبط يبقى مخفيًّا
try{if(localStorage.getItem('khadim-mushaf-pn2')===null){LS.s('pn2',1);LS.s('pn',1);window.MU&&MU.pen&&MU.pen()}}catch(e){}
// الدائرة والشريط يتنحيان عن مكان اليد أثناء الكتابة
{let w=null;addEventListener('pointerdown',e=>{if(!B.classList.contains('draw')||!e.target.closest||!e.target.closest('#book')||eff(e)==='i')return;w=e.pointerId;PF.dodge(e.clientX,e.clientY)},true);
addEventListener('pointermove',e=>{if(e.pointerId!==w)return;PF.dodge(e.clientX,e.clientY);if(shown()&&pin()){const b=tl.getBoundingClientRect(),n=e.clientY>b.top-70&&e.clientY<b.bottom+40;if(n)tl.style.setProperty('top',(e.clientY>innerHeight/2?8:innerHeight-b.height-8)+'px','important')}},true);
for(const k of['pointerup','pointercancel'])addEventListener(k,e=>{if(e.pointerId===w){w=null;PF.rest();if(shown()&&pin())setTimeout(()=>w===null&&PF.bar(tl),1600)}},true)}
if(bt_){try{new ResizeObserver(()=>PF.place()).observe(bt_)}catch(e){}bt_.addEventListener('transitionend',()=>PF.place())}
if(B.classList.contains('draw'))layout()})();
