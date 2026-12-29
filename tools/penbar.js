// يعيد ترتيب لوحة القلم في المصحف: صف واحد قصير (تراجع، ثم الأدوات بالسحب، ثم المزيد والإغلاق)، والألوان فوقه مع القلم والتظليل والخط فقط. يُسحب من طرفه، ويصغر بعد 6 ثوانٍ إلى دائرة بلون القلم
(()=>{const g=i=>document.getElementById(i),tl=g('tl'),B=document.body;if(!tl||!g('t-u')||window.KDM||window.KRO)return;document.documentElement.classList.add('pb2');
const d=(c,...e)=>{const x=document.createElement('div');x.className=c;x.append(...e.filter(Boolean));return x},tools=[...tl.querySelectorAll('[data-tool]')],ord=['p','h','e','u','n','x','i'];tools.sort((a,b)=>ord.indexOf(a.dataset.tool)-ord.indexOf(b.dataset.tool));
const LN=document.documentElement.lang,mo=document.createElement('button');mo.type='button';mo.className='ic pbm';mo.setAttribute('aria-label',{ar:'المزيد',en:'More',ur:'مزید',fr:'Plus',id:'Lainnya'}[LN]||'…');mo.innerHTML='<svg viewBox="0 0 24 24"><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/></svg>';
tools.forEach(b=>b.title=b.textContent.trim());const row=d('pbr',g('t-g'),g('t-u'),d('pbt',...tools),mo,g('t-q')),op=d('pbo',g('cls'),g('t-w')),mr=d('pbx',g('t-c'),g('t-b'),g('t-p'),g('t-m'));
const keep=g('t-x');[...tl.children].forEach(c=>c!==keep&&c.remove());tl.append(row,op,mr);if(keep){keep.style.display='none';tl.append(keep)}
mo.onclick=e=>{e.stopPropagation();mo.setAttribute('aria-expanded',tl.classList.toggle('more'))};
const pbt=row.querySelector('.pbt'),syn=()=>{requestAnimationFrame(()=>pbt.style.touchAction=pbt.scrollWidth>pbt.clientWidth+2?'pan-x':'none');tl.dataset.t=typeof tool==='undefined'?'':tool;const a=tl.querySelector('.pbt [aria-pressed=true]');a&&a.scrollIntoView&&tl.offsetWidth&&a.scrollIntoView({block:'nearest',inline:'nearest'})};const tu=toolsUI;toolsUI=function(){const r=tu.apply(this,arguments);syn();return r};syn();
// الصفحة لا تنكمش تحت الشريط: يُحسب ارتفاعه صفرًا
const lay=layout;layout=function(){const s=tl.style.display;if(B.classList.contains('draw'))tl.style.setProperty('display','none','important');try{return lay.apply(this,arguments)}finally{tl.style.display=s}};
const D=window.khDrag&&khDrag(tl,{key:'penbar',any:1,out:150,cls:'kdp'});
let t=0;const pin=()=>g('t-p').getAttribute('aria-pressed')==='true',arm=()=>{clearTimeout(t);t=setTimeout(()=>{if(!B.classList.contains('draw')||B.classList.contains('mini')||pin())return;if(typeof G!=='undefined'&&G||tl.classList.contains('more'))return arm();g('t-m').click()},6000)};
let was=0;new MutationObserver(()=>{const v=B.classList.contains('draw')&&!B.classList.contains('mini')?1:0;if(v===was)return;was=v;if(v){D&&D.back();syn();arm()}else{clearTimeout(t);tl.classList.remove('more')}}).observe(B,{attributes:true,attributeFilter:['class']});
['pointerdown','input','scroll'].forEach(k=>tl.addEventListener(k,arm,true));g('book').addEventListener('pointerup',()=>was&&arm(),true);
// القلم ظاهر خافتًا أعلى الصفحة من أول مرة، ومن أخفاه من الضبط يبقى مخفيًّا
try{if(localStorage.getItem('khadim-mushaf-pn2')===null){LS.s('pn2',1);LS.s('pn',1);window.MU&&MU.pen&&MU.pen()}}catch(e){}
if(B.classList.contains('draw'))layout()})();
