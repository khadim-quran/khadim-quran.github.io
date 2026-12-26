# -*- coding: utf-8 -*-
"""أقسام الكتب الثمانية (طلب الشيخ، 25 ديسمبر 2026) جوه «الكتب» في الرئيسية.
python3 _build/books/books_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)
كتاب جديد = عنصر في books.json: {"s":"tw","t":{"ar":"…","en":"…","ur":"…"},"d":{"ar":"…","en":"…","ur":"…"},"url":"books/x.pdf"}
«lesson»:true = الكتاب درس تفاعلي (صفحة في books/، مثل books/istifham.html يبنيها _build/books/istifham/build.py) يُفتح في نفس النافذة بزر «ابدأ الدرس».
s: mt المتواترة، sh الشاذة، tw التوجيه، rs الرسم، db الضبط، fw الفواصل، tr التراجم، th التحريرات. القسم الفاضي يظهر «قريبًا» وحده.
مرجع PDF على جوجل درايف: "a" اسم المؤلف كاملًا (بالثلاث لغات)، و"drive" رقم الملف: يظهر زر «اقرأ الكتاب» وزر «حمّل الكتاب». الملف لازم يكون «أي شخص لديه الرابط». ملف PDF على الموقع نفسه ("url":"books/x.pdf"): الزرّان يظهران وحدهما. من غير url ولا drive: يظهر «قريبًا».
"h" الاسم المختصر على الغلاف، و"o" هدف الكتاب، و"w" عن المؤلف، و"dl":true رابط تحميل خارجي وحده.
قاعدة الشيخ: اسم الكتاب كاملًا واسم المؤلف كاملًا دائمًا."""
import sys,os,re,json
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));BK=json.load(open(D+'/books.json',encoding='utf-8'))
I=dict(mt='<path d="M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zM12 6v14"/>',
 sh='<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9.500 12h6M9.500 16h4"/>',
 tw='<circle cx="12" cy="12" r="9"/><path d="M15.500 8.500l-2 5-5 2 2-5z"/>',
 rs='<path d="M4 20l1.200-4.500L16.500 4.200a2 2 0 0 1 3 3L8.500 18.700z"/><path d="M14.500 6.300l3 3"/>',
 db='<path d="M4 17c2.500 2.500 13.500 2.500 16 0v-4"/><path d="M8 6l5-2M8 10l5-2"/><circle cx="17" cy="7" r="1.800"/>',
 fw='<circle cx="12" cy="12" r="5"/><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.600 5.600l2.900 2.900M15.500 15.500l2.900 2.900M18.400 5.600l-2.900 2.900M8.500 15.500l-2.900 2.900"/>',
 tr='<circle cx="12" cy="8" r="4"/><path d="M4 21c.6-5 3.700-7.500 8-7.500s7.400 2.500 8 7.500"/>',
 th='<path d="M6 3v7a4 4 0 0 0 4 4h8M6 10v11"/><path d="M15 11l3 3-3 3"/>')
L={'index.html':('ar',dict(n='8 أقسام',soon='قريبًا',open='اقرأ الكتاب',down='حمّل PDF',goal='هدف الكتاب',auth='عن المؤلف',by='المؤلف',close='إغلاق',view='طريقة العرض',vs=dict(g='مربعات',l='قائمة',c='بطاقات'),lesson='ابدأ الدرس',nw='جديد',c=['كتاب واحد','كتابان','%n كتب','%n كتابًا'],intro='كل كتاب ينزل في قسمه أول بأول بإذن الله.'),
 dict(mt=('القراءات المتواترة','القراءات العشر من الشاطبية والدرة والطيبة'),sh=('القراءات الشاذة','ما رُوي خارج القراءات العشر المتواترة'),
 tw=('التوجيه','وجه كل قراءة في اللغة والمعنى'),rs=('الرسم','كتابة كلمات المصحف بالرسم العثماني'),
 db=('الضبط','علامات المصحف: الحركات والسكون والشدّة والمد'),fw=('الفواصل','رؤوس الآي وعدّها'),
 tr=('التراجم','سِيَر القراء والرواة'),th=('التحريرات','تنقيح أوجه القراءات ونسبتها إلى طرقها')))
,'en.html':('en',dict(n='8 sections',soon='Soon',open='Read the book',down='Download PDF',goal='Purpose of the book',auth='About the author',by='Author',close='Close',view='View',vs=dict(g='Tiles',l='List',c='Cards'),lesson='Start the lesson',nw='New',c=['1 book','%n books','%n books','%n books'],intro='Each book will be added to its section as it is completed, in sha Allah.'),
 dict(mt=('Mutawatir Qira’at','The ten Qira’at through al-Shatibiyyah, al-Durrah and al-Tayyibah'),sh=('Shadh Qira’at','Readings transmitted outside the ten mutawatir Qira’at'),
 tw=('Tawjih','The basis of each reading in language and meaning'),rs=('Rasm','How the words of the Mushaf are written in the Uthmani script'),
 db=('Dabt','The signs of the Mushaf: vowels, sukun, shaddah and madd'),fw=('Fawasil','Verse endings and how they are counted'),
 tr=('Biographies','The lives of the reciters and transmitters'),th=('Tahrirat','Verifying the ways of recitation and tracing each to its route')))
,'ur.html':('ur',dict(n='8 حصے',soon='جلد',open='کتاب پڑھیں',down='PDF ڈاؤن لوڈ',goal='کتاب کا مقصد',auth='مصنف کا تعارف',by='مصنف',close='بند کریں',view='ترتیب',vs=dict(g='خانے',l='فہرست',c='کارڈ'),lesson='سبق شروع کریں',nw='نیا',c=['1 کتاب','%n کتابیں','%n کتابیں','%n کتابیں'],intro='ہر کتاب مکمل ہوتے ہی اپنے حصے میں شامل ہوگی، ان شاء اللہ۔'),
 dict(mt=('قراءاتِ متواترہ','شاطبیہ، درہ اور طیبہ کے طریق سے دس قراءات'),sh=('قراءاتِ شاذہ','دس متواتر قراءات کے علاوہ مروی قراءات'),
 tw=('توجیہ','ہر قراءت کی لغوی اور معنوی وجہ'),rs=('رسم','رسمِ عثمانی میں مصحف کے کلمات کی کتابت'),
 db=('ضبط','مصحف کی علامات: حرکات، سکون، شد اور مد'),fw=('فواصل','آیات کے اختتام اور ان کی گنتی'),
 tr=('تراجم','قراء اور راویوں کے حالات'),th=('تحریرات','قراءات کی وجوہ کی تنقیح اور طرق کی طرف نسبت')))}
CSS='''html body .bknew{all:unset;display:inline-flex!important;align-items:center;gap:3px;width:auto!important;height:auto!important;margin:0 0 0 0;margin-inline-start:6px;padding:1px 9px 1px 7px!important;border-radius:20px!important;vertical-align:middle;font:700 13px/1.5 "SheikhText","Amiri",sans-serif!important;color:#4a3408!important;background:linear-gradient(180deg,#fff1c4,#e2c27a 55%,#c49a45)!important;border:1px solid #a8843c!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 2px 5px -2px rgba(90,60,10,.55)!important;white-space:nowrap;flex:none!important;position:static!important}
html body .bknew svg{all:unset;display:block!important;width:13px!important;height:13px!important;flex:none!important;fill:#fffbea!important;stroke:#8a6420!important;stroke-width:1.4!important;stroke-linejoin:round}
html body .hxb [data-k] .bknew{margin-inline-start:4px;font-size:11.5px!important;padding:0 7px 0 5px!important}html body .bkt .bknew{margin:0}html body .hxb .hrm .bknew{align-self:flex-start;margin:2px 0 0}
.bkin{margin:4px 0 14px;text-align:center;color:var(--mute);font-size:16px;line-height:1.7}
.bkg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:14px}@media(min-width:760px){.bkg{grid-template-columns:repeat(4,minmax(0,1fr))}}
.bkt{display:flex;flex-direction:column;align-items:center;gap:6px;padding:16px 10px 12px;border:1.5px solid var(--gold);border-radius:16px;background:var(--paper);color:inherit;font:inherit;text-align:center;box-shadow:var(--sh)}
button.bkt{cursor:pointer}.bkt.on{box-shadow:0 0 0 3px var(--gold)}.bkt i{display:grid;place-items:center;width:58px;height:58px;border-radius:16px;background:var(--green);color:var(--gold2,#e9cf8f);margin-bottom:2px}.bkt i svg{width:32px;height:32px}
.bkt b{font:700 21px/1.35 "SheikhText","Amiri",serif;color:var(--green)}.bkt p{margin:0;flex:1;font-size:14.5px;line-height:1.6;color:var(--mute)}
.bkvs{display:flex;gap:4px;margin:12px 0 16px;padding:4px;border:1px solid var(--gold);border-radius:14px}.bkvs button{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;min-height:44px;padding:4px;border:0;border-radius:10px;background:none;color:var(--mute);font:700 15px/1.3 "SheikhText","Amiri",serif;cursor:pointer;white-space:nowrap}.bkvs svg{width:19px;height:19px;flex:none}.bkvs [aria-pressed=true]{background:#6a2a33;color:#fdf1d3}
.bkl{display:grid;gap:12px}.bkl[data-v=g]{grid-template-columns:repeat(2,minmax(0,1fr))}@media(min-width:760px){.bkl[data-v=g]{grid-template-columns:repeat(4,minmax(0,1fr))}}
.bkb{display:flex;flex-direction:column;align-items:center;gap:12px;width:100%;box-sizing:border-box;padding:14px;border:1.5px solid var(--gold);border-radius:16px;background:var(--paper);color:inherit;font:inherit;text-align:center;box-shadow:var(--sh)}button.bkb{cursor:pointer}
.bkx{display:flex;flex-direction:column;align-items:center;gap:7px;width:100%;min-width:0}.bkx>b{font:700 21px/1.45 "SheikhText","Amiri",serif;color:var(--green)}.bkx p{margin:0;font-size:16px;line-height:1.75;color:var(--mute)}
.bkv{flex:none;display:grid;place-items:center;width:104px;aspect-ratio:3/4;padding:9px;box-sizing:border-box;border-radius:9px;background:#6a2a33;box-shadow:inset 0 0 0 4px #6a2a33,inset 0 0 0 5px #d9b566,0 5px 10px -4px rgba(0,0,0,.5);color:#f3d999;font:700 18px/1.5 "SheikhText","Amiri",serif;text-align:center;overflow:hidden}
.bkl[data-v=l] .bkb{flex-direction:row;padding:10px 12px;text-align:start}.bkl[data-v=l] .bkx,.bkl[data-v=l] .bka{align-items:flex-start}.bkl[data-v=l] .bkx{gap:2px}.bkl[data-v=l] .bkv{width:42px;padding:0;box-shadow:inset 0 0 0 2px #6a2a33,inset 0 0 0 3px #d9b566}.bkl[data-v=l] .bkv span{display:none}.bkl[data-v=l] .bkx>b{font-size:18px}.bkl[data-v=l] .bka{font-size:15px}.bkl:not([data-v=c]) .bka small{display:none}.bkl[data-v=g] .bkx>b{font-size:17px}.bkl[data-v=g] .bka{font-size:14.5px}
.bkd{position:relative;display:flex;flex-direction:column;align-items:center;gap:14px;width:min(420px,92vw);max-height:86vh;overflow:auto;box-sizing:border-box;padding:22px 18px;border:1.5px solid var(--gold);border-radius:18px;background:var(--paper);text-align:center}.bkcl{position:absolute;top:10px;inset-inline-end:10px}
html:not([lang=ar]):not([lang=ur]) .bkv{font-size:12px;line-height:1.4;padding:8px}
.bkn{width:100%;padding-top:10px;border-top:1px solid color-mix(in srgb,var(--gold) 45%,transparent);text-align:start}.bkn h4{margin:0 0 3px;font:700 17px/1.5 "SheikhText","Amiri",serif;color:var(--green)}.bkr .btn svg{width:22px;height:22px;flex:none}.bkr .btn{display:inline-flex;align-items:center;justify-content:center;gap:7px}.bkr .btn{flex:1 1 auto!important;max-width:none!important;white-space:nowrap}
.bks{font:700 16px/1.4 "SheikhText","Amiri",serif;color:var(--gold);border:1px solid var(--gold);border-radius:20px;padding:4px 22px}
.bka{display:flex;flex-direction:column;align-items:center;gap:4px;font:700 18px/1.5 "SheikhText","Amiri",serif;color:#6a2a33}:root[data-theme=dark] .bka{color:var(--gold2,#e9cf8f)}.bkr{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;width:100%;margin-top:6px}.bkr .btn{flex:1 1 110px;padding-inline:8px;text-decoration:none;max-width:240px;margin:0}
.bkt small{font:700 14px/1.4 "SheikhText","Amiri",serif;color:var(--gold);border:1px solid var(--gold);border-radius:20px;padding:1px 14px}
.bkt small.bkc{color:#fdf1d3;background:var(--green);border-color:var(--green);padding:2px 16px;font-size:15px}
html body .hxb [data-k] .bkcn{display:inline-grid;place-items:center;min-width:20px;height:20px;margin-inline-start:6px;padding:0 5px;border-radius:10px;background:#fdf1d3;color:#6a2a33;font:700 12.5px/1 system-ui,sans-serif;font-style:normal;vertical-align:middle;box-shadow:inset 0 0 0 1px #c49a45}'''
def js(lg,u,sec):
    q=lambda s:json.dumps(s,ensure_ascii=False)
    A=','.join('{k:%s,t:%s,d:%s,i:%s}'%(q(k),q(v[0]),q(v[1]),q(I[k])) for k,v in sec.items())
    B=','.join('{s:%s,t:%s,d:%s,u:%s,l:%d,n:%s,a:%s,g:%s,h:%s,o:%s,w:%s}'%(q(b['s']),q(b['t'][lg]),q(b.get('d',{}).get(lg,'')),q(b.get('url') or ('https://drive.google.com/file/d/%s/view'%b['drive'] if b.get('drive') else '')),1 if b.get('lesson') else 0,q(b.get('new','')),q(b.get('a',{}).get(lg,'')),q('https://drive.google.com/uc?export=download&id='+b['drive'] if b.get('drive') else b['url'] if b.get('url','').endswith('.pdf') or b.get('dl') else ''),q(b.get('h',{}).get(lg,'')),q(b.get('o',{}).get(lg,'')),q(b.get('w',{}).get(lg,''))) for b in BK)
    return '''/*books0*/const BKU={n:%s,soon:%s,open:%s,down:%s,goal:%s,auth:%s,by:%s,close:%s,view:%s,vs:%s,lesson:%s,nw:%s,c:%s,intro:%s};const bkCnt=n=>BKU.c[n===1?0:n===2?1:n<=10?2:3].replace('%%n',AR(n));const BKS=[%s],BKL=[%s];
function booksHome(){app.innerHTML=`<div class="top"><button class="ib" id="bk" aria-label="${TX.back}">${TX.arrow}</button><h2>${TX.books}</h2></div>`+frame(`<p class="bkin">${BKU.intro}</p><div class="bkg">${BKS.map(s=>{const c=BKL.filter(b=>b.s===s.k).length,g=c?'button':'div';return `<${g} class="bkt" data-bs="${s.k}"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${s.i}</svg></i><b>${s.t}</b><p>${s.d}</p><small${c?' class="bkc"':''}>${c?bkCnt(c):BKU.soon}</small></${g}>`}).join('')}</div>`);
 document.getElementById('bk').onclick=home;app.querySelectorAll('button[data-bs]').forEach(b=>b.onclick=()=>booksSec(b.dataset.bs));scrollTo(0,0)}
// طريقة عرض الكتب يختارها الطالب وتتحفظ على جهازه: g مربعات، l قائمة، c بطاقات كبيرة بالتعريف
const BKVK='khadim-books-view',BKVI={g:'<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',l:'<path d="M4 6h16M4 12h16M4 18h16"/>',c:'<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/>'};
let bkV='c';try{const v=localStorage.getItem(BKVK);if(BKVI[v])bkV=v}catch(e){}
const bkCov=b=>`<span class="bkv" aria-hidden="true"><span>${b.h||b.t}</span></span>`,bkBy=b=>b.a?`<span class="bka"><small>${BKU.by}</small>${b.a}</span>`:'',
bkBtn=b=>`<div class="bkr">${!b.u?`<small class="bks">${BKU.soon}</small>`:b.l?`<a class="btn" href="${b.u}" data-bku="${b.u}">${BKU.lesson}</a>`:`${b.u===b.g&&!b.u.endsWith('.pdf')?'':`<a class="btn" href="${b.u}" data-bku="${b.u}" target="_blank" rel="noopener">${BKU.open}</a>`}${b.g?`<a class="btn alt" href="${b.g}" download data-bku="${b.u}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M12 11v6M9.500 14.500L12 17l2.500-2.500"/></svg>${BKU.down}</a>`:''}`}</div>`;
function booksSec(k){const s=BKS.find(x=>x.k===k),L=BKL.filter(b=>b.s===k),N=BKN(),bg=b=>N.includes(b)?bkBadge(0):'';
 const full=b=>`${bkCov(b)}<div class="bkx"><b>${b.t}</b>${bg(b)}${bkBy(b)}<p>${b.d}</p>${b.o?`<div class="bkn"><h4>${BKU.goal}</h4><p>${b.o}</p></div>`:''}${b.w?`<div class="bkn"><h4>${BKU.auth}</h4><p>${b.w}</p></div>`:''}${bkBtn(b)}</div>`;
 app.innerHTML=`<div class="top"><button class="ib" id="bk" aria-label="${TX.back}">${TX.arrow}</button><h2>${s.t}</h2></div>`+frame(`${L.length>1?`<div class="bkvs" role="group" aria-label="${BKU.view}">${Object.keys(BKVI).map(v=>`<button data-bv="${v}" aria-pressed="${v===bkV}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">${BKVI[v]}</svg>${BKU.vs[v]}</button>`).join('')}</div>`:''}<div class="bkl" data-v="${L.length>1?bkV:'c'}"></div>`);
 const box=app.querySelector('.bkl'),draw=()=>{const v=box.dataset.v;box.innerHTML=L.map((b,i)=>v==='c'?`<article class="bkb">${full(b)}</article>`:`<button class="bkb" data-bi="${i}">${bkCov(b)}<span class="bkx"><b>${b.t}</b>${bkBy(b)}${bg(b)}</span></button>`).join('');
  box.querySelectorAll('[data-bi]').forEach(e=>e.onclick=()=>{const d=document.createElement('div');d.className='dlg';d.innerHTML=`<div class="bkd" role="dialog" aria-modal="true"><button class="ib bkcl" aria-label="${BKU.close}">✕</button>${full(L[+e.dataset.bi])}</div>`;document.body.appendChild(d);const q=()=>{d.remove();e.focus()};d.onclick=x=>{if(x.target===d||x.target.closest('.bkcl'))q()};d.onkeydown=x=>{if(x.key==='Escape')q()};d.querySelector('.bkcl').focus()})};
 app.querySelectorAll('[data-bv]').forEach(e=>e.onclick=()=>{bkV=box.dataset.v=e.dataset.bv;try{localStorage.setItem(BKVK,bkV)}catch(x){}app.querySelectorAll('[data-bv]').forEach(o=>o.setAttribute('aria-pressed',o===e));draw()});
 draw();document.getElementById('bk').onclick=booksHome;scrollTo(0,0)}
// علامة «جديد» (نجمة دهبية + العدد): الكتاب اللي فيه "new" في books.json، لمدة 60 يومًا، لحد ما الطالب يفتحه (يتحفظ على جهازه)
const BKSEEN='khadim-books-seen',bkSeen=()=>{try{return JSON.parse(localStorage.getItem(BKSEEN)||'[]')}catch(e){return []}};
function BKN(){const s=bkSeen(),t=Date.now();return BKL.filter(b=>b.n&&t-Date.parse(b.n)<5184e6&&!s.includes(b.u))}
const bkBadge=n=>`<span class="bknew"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.8 5.9 6.5.8-4.8 4.5 1.2 6.4L12 17.1l-5.7 3.1 1.2-6.4-4.8-4.5 6.5-.8z"/></svg>${BKU.nw}${n?' '+AR(n):''}</span>`;
function bkMark(){const N=BKN(),by={};N.forEach(b=>by[b.s]=(by[b.s]||0)+1);
 document.querySelectorAll('.bknew').forEach(e=>{if(!N.length)e.remove()});if(!N.length)return;
 const add=(el,n,where)=>{if(!el)return;const has=where==='afterend'?(el.nextElementSibling&&el.nextElementSibling.classList.contains('bknew')):!!el.querySelector(':scope>.bknew');if(!has)el.insertAdjacentHTML(where||'beforeend',bkBadge(n))};
 document.querySelectorAll('.hxb .hrm b').forEach(e=>add(e,N.length,'afterend'));
 document.querySelectorAll('.secs [data-main=b] h3').forEach(e=>add(e,N.length,'afterend'));
 document.querySelectorAll('.hxb [data-k]').forEach(e=>{if(by[e.dataset.k])add(e,by[e.dataset.k])});
 document.querySelectorAll('.bkt[data-bs] > b').forEach(e=>{const k=e.parentNode.dataset.bs;if(by[k])add(e,by[k],'afterend')})}
function bkCount(){document.querySelectorAll('.hxb [data-k]').forEach(e=>{const c=BKL.filter(b=>b.s===e.dataset.k).length;if(!c||e.querySelector(':scope>.bkcn'))return;e.insertAdjacentHTML('beforeend',`<em class="bkcn" title="${bkCnt(c)}">${AR(c)}</em>`)})}
new MutationObserver(()=>{bkMark();bkCount()}).observe(document.body,{childList:true,subtree:true});addEventListener('pageshow',bkMark);
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('[data-bku]');if(!a)return;try{const s=bkSeen();if(!s.includes(a.dataset.bku)){s.push(a.dataset.bku);localStorage.setItem(BKSEEN,JSON.stringify(s))}}catch(x){}});
// من فروع البطاقة في الرئيسية: القسم الذي فيه كتب يُفتح، وغيره يُشار إليه في صفحة الأقسام
window.khBooks={L:BKS,go:k=>{if(k&&BKL.some(b=>b.s===k))return booksSec(k);booksHome();const e=k&&app.querySelector(`[data-bs="${k}"]`);if(e){e.classList.add('on');e.scrollIntoView({block:'center'})}}};window.khSurs=i=>{if(i===undefined)return SURS;useSur(SURS[i]);surHome()};/*books1*/
'''%(q(u['n']),q(u['soon']),q(u['open']),q(u['down']),q(u['goal']),q(u['auth']),q(u['by']),q(u['close']),q(u['view']),q(u['vs']),q(u['lesson']),q(u['nw']),q(u['c']),q(u['intro']),A,B)
for f,(lg,u,sec) in L.items():
    p=S+'/'+f;x=open(p,encoding='utf-8',newline='').read()
    def r(a,b):
        global x
        if b in x: return
        assert x.count(a)==1,(f,x.count(a),a);x=x.replace(a,b)
    x=re.sub(r'/\*books0\*/.*?/\*books1\*/\n','',x,flags=re.S);x=re.sub('<style id="bkcss">.*?</style>','',x,flags=re.S)
    k=x.index('function quranHome(){');x=x[:k]+js(lg,u,sec)+x[k:]
    k=x.index('</head>');x=x[:k]+'<style id="bkcss">'+CSS+'</style>'+x[k:]
    r('soon(TX.n[1],TX.books,TX.booksd)','`<button class="sec mt" data-main="b"><span class="med">${TX.n[1]}</span><span><h3>${TX.books}</h3><p>${TX.booksd}</p></span><span class="cnt">${BKU.n}</span></button>`')
    r("if(b.dataset.main==='q')quranHome()});","if(b.dataset.main==='q')quranHome();if(b.dataset.main==='b')booksHome()});")
    r('{t:TX.books,d:TX.soon,go:null}','{t:TX.books,d:TX.booksd,go:booksHome},...BKS.map(s=>({t:s.t,d:TX.books,go:booksHome}))')
    open(p,'w',encoding='utf-8',newline='').write(x);print('books ok',f)
