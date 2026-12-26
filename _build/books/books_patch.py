# -*- coding: utf-8 -*-
"""أقسام الكتب الثمانية (طلب الشيخ، 25 ديسمبر 2026) جوه «الكتب» في الرئيسية.
python3 _build/books/books_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)
كتاب جديد = عنصر في books.json: {"s":"tw","t":{"ar":"…","en":"…","ur":"…"},"d":{"ar":"…","en":"…","ur":"…"},"url":"books/x.pdf"}
«lesson»:true = الكتاب درس تفاعلي (صفحة في books/، مثل books/istifham.html يبنيها _build/books/istifham/build.py) يُفتح في نفس النافذة بزر «ابدأ الدرس».
s: mt المتواترة، sh الشاذة، tw التوجيه، rs الرسم، db الضبط، fw الفواصل، tr التراجم، th التحريرات. القسم الفاضي يظهر «قريبًا» وحده.
مرجع PDF على جوجل درايف: "a" اسم المؤلف كاملًا (بالثلاث لغات)، و"drive" رقم الملف: يظهر زر «اقرأ الكتاب» وزر «حمّل الكتاب». الملف لازم يكون «أي شخص لديه الرابط». ملف PDF على الموقع نفسه ("url":"books/x.pdf"): الزرّان يظهران وحدهما. من غير url ولا drive: يظهر «قريبًا».
"c" صورة الغلاف من books/covers/ (اسم الملف من غير .webp، عرض 420): غلاف الكتاب على النت، ولو مفيش فأول صفحة من الملف؛ ومن غيرها يظهر غلاف ملوّن بلون القسم. "h" الاسم المختصر على الغلاف الملوّن، و"o" هدف الكتاب، و"w" عن المؤلف، و"dl":true رابط تحميل خارجي وحده.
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
L={'index.html':('ar',dict(all='كل الكتب',n='8 أقسام',soon='قريبًا',open='اقرأ الكتاب',down='حمّل PDF',goal='هدف الكتاب',auth='عن المؤلف',by='المؤلف',close='إغلاق',view='طريقة العرض',vs=dict(g='أغلفة',l='قائمة',c='بطاقات'),lesson='ابدأ الدرس',nw='جديد',c=['كتاب واحد','كتابان','%n كتب','%n كتابًا'],intro='كل كتاب ينزل في قسمه أول بأول بإذن الله.'),
 dict(mt=('القراءات المتواترة','القراءات العشر من الشاطبية والدرة والطيبة'),sh=('القراءات الشاذة','ما رُوي خارج القراءات العشر المتواترة'),
 tw=('التوجيه','وجه كل قراءة في اللغة والمعنى'),rs=('الرسم','كتابة كلمات المصحف بالرسم العثماني'),
 db=('الضبط','علامات المصحف: الحركات والسكون والشدّة والمد'),fw=('الفواصل','رؤوس الآي وعدّها'),
 tr=('التراجم','سِيَر القراء والرواة'),th=('التحريرات','تنقيح أوجه القراءات ونسبتها إلى طرقها')))
,'en.html':('en',dict(all='All books',n='8 sections',soon='Soon',open='Read the book',down='Download PDF',goal='Purpose of the book',auth='About the author',by='Author',close='Close',view='View',vs=dict(g='Covers',l='List',c='Cards'),lesson='Start the lesson',nw='New',c=['1 book','%n books','%n books','%n books'],intro='Each book will be added to its section as it is completed, in sha Allah.'),
 dict(mt=('Mutawatir Qira’at','The ten Qira’at through al-Shatibiyyah, al-Durrah and al-Tayyibah'),sh=('Shadh Qira’at','Readings transmitted outside the ten mutawatir Qira’at'),
 tw=('Tawjih','The basis of each reading in language and meaning'),rs=('Rasm','How the words of the Mushaf are written in the Uthmani script'),
 db=('Dabt','The signs of the Mushaf: vowels, sukun, shaddah and madd'),fw=('Fawasil','Verse endings and how they are counted'),
 tr=('Biographies','The lives of the reciters and transmitters'),th=('Tahrirat','Verifying the ways of recitation and tracing each to its route')))
,'ur.html':('ur',dict(all='تمام کتابیں',n='8 حصے',soon='جلد',open='کتاب پڑھیں',down='PDF ڈاؤن لوڈ',goal='کتاب کا مقصد',auth='مصنف کا تعارف',by='مصنف',close='بند کریں',view='ترتیب',vs=dict(g='سرورق',l='فہرست',c='کارڈ'),lesson='سبق شروع کریں',nw='نیا',c=['1 کتاب','%n کتابیں','%n کتابیں','%n کتابیں'],intro='ہر کتاب مکمل ہوتے ہی اپنے حصے میں شامل ہوگی، ان شاء اللہ۔'),
 dict(mt=('قراءاتِ متواترہ','شاطبیہ، درہ اور طیبہ کے طریق سے دس قراءات'),sh=('قراءاتِ شاذہ','دس متواتر قراءات کے علاوہ مروی قراءات'),
 tw=('توجیہ','ہر قراءت کی لغوی اور معنوی وجہ'),rs=('رسم','رسمِ عثمانی میں مصحف کے کلمات کی کتابت'),
 db=('ضبط','مصحف کی علامات: حرکات، سکون، شد اور مد'),fw=('فواصل','آیات کے اختتام اور ان کی گنتی'),
 tr=('تراجم','قراء اور راویوں کے حالات'),th=('تحریرات','قراءات کی وجوہ کی تنقیح اور طرق کی طرف نسبت')))}
CSS='''html body .bknew{all:unset;display:inline-flex!important;align-items:center;gap:3px;width:auto!important;height:auto!important;margin:0 0 0 0;margin-inline-start:6px;padding:1px 9px 1px 7px!important;border-radius:20px!important;vertical-align:middle;font:700 13px/1.5 "SheikhText","Amiri",sans-serif!important;color:#4a3408!important;background:linear-gradient(180deg,#fff1c4,#e2c27a 55%,#c49a45)!important;border:1px solid #a8843c!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 2px 5px -2px rgba(90,60,10,.55)!important;white-space:nowrap;flex:none!important;position:static!important}
html body .bknew svg{all:unset;display:block!important;width:13px!important;height:13px!important;flex:none!important;fill:#fffbea!important;stroke:#8a6420!important;stroke-width:1.4!important;stroke-linejoin:round}
html body .hxb [data-k] .bknew{margin-inline-start:4px;font-size:11.5px!important;padding:0 7px 0 5px!important}html body .hxb .hrm .bknew{align-self:flex-start;margin:2px 0 0}
html body .top.bktop{display:flex!important;flex-wrap:nowrap!important;align-items:center;gap:8px}html body .top.bktop .home{display:none!important}html body .top.bktop h2{order:0!important;flex:1 1 auto!important;width:auto!important;min-width:0;margin:0!important;text-align:center!important}html body .top.bktop .pill{order:0!important;flex:none}
.bktw{position:sticky;top:0;z-index:6;margin:0 -6px 10px;padding:6px 0;background:var(--paper)}
.bkts{display:flex;gap:9px;overflow-x:auto;overscroll-behavior-x:contain;padding:4px 14px 8px;scrollbar-width:none;-webkit-mask-image:linear-gradient(90deg,transparent,#000 18px calc(100% - 18px),transparent);mask-image:linear-gradient(90deg,transparent,#000 18px calc(100% - 18px),transparent)}.bkts::-webkit-scrollbar{display:none}
.bkts button{position:relative;flex:none;display:flex;flex-direction:column;align-items:center;gap:3px;min-width:80px;padding:9px 11px 7px;border:1.5px solid color-mix(in srgb,var(--gold) 65%,transparent);border-radius:16px;background:color-mix(in srgb,var(--gold) 9%,var(--paper));color:var(--green);font:700 16.5px/1.35 "SheikhText","Amiri",serif;white-space:nowrap;cursor:pointer}.bkts i{display:grid;place-items:center;width:34px;height:34px}.bkts svg{width:29px;height:29px}
.bkts em{font:700 13px/1.4 "SheikhText","Amiri",serif;font-style:normal;color:var(--mute)}.bkts .no{border-style:dashed}.bkts .no i,.bkts .no span{opacity:.72}
.bkts [aria-selected=true]{background:linear-gradient(180deg,#823642,#5c222b);border-color:#d9b566;border-style:solid;color:#fdf1d3;box-shadow:0 4px 9px -4px rgba(60,15,22,.7)}.bkts [aria-selected=true] em{color:#f0d595}.bkts [aria-selected=true] i,.bkts [aria-selected=true] span{opacity:1}.bkts .nw::after{content:"";position:absolute;top:7px;inset-inline-end:8px;width:10px;height:10px;border-radius:50%;background:#e0ae3f;box-shadow:0 0 0 2px var(--paper)}
.bkts button:focus-visible,.bkvs button:focus-visible{outline:3px solid var(--gold);outline-offset:1px}
.bkh{display:flex;align-items:center;gap:10px;margin:0 0 12px}.bkh p{flex:1;margin:0;font-size:15.5px;line-height:1.6;color:var(--mute)}.bkh.no .bkvs{display:none}.bkh.no p{text-align:center}
.bkvs{flex:none;display:flex;gap:2px;padding:3px;border:1px solid var(--gold);border-radius:13px}.bkvs button{display:grid;place-items:center;width:42px;height:42px;padding:0;border:0;border-radius:10px;background:none;color:var(--mute);cursor:pointer}.bkvs svg{width:20px;height:20px}.bkvs [aria-pressed=true]{background:#6a2a33;color:#fdf1d3}
.bke{display:flex;flex-direction:column;align-items:center;gap:6px;padding:26px 16px;border:1.5px dashed var(--gold);border-radius:16px;text-align:center}.bke svg{width:46px;height:46px;color:var(--gold)}.bke b{font:700 21px/1.4 "SheikhText","Amiri",serif;color:var(--green)}.bke p{margin:0;font-size:16px;line-height:1.7;color:var(--mute)}
.bkl{display:grid;gap:12px}.bkl[data-v=g]{grid-template-columns:repeat(2,minmax(0,1fr))}@media(min-width:760px){.bkl[data-v=g]{grid-template-columns:repeat(4,minmax(0,1fr))}}
.bkb{display:flex;flex-direction:column;align-items:center;gap:12px;width:100%;box-sizing:border-box;padding:14px;border:1.5px solid var(--gold);border-radius:16px;background:var(--paper);color:inherit;font:inherit;text-align:center;box-shadow:var(--sh)}button.bkb{cursor:pointer}
.bkx{display:flex;flex-direction:column;align-items:center;gap:7px;width:100%;min-width:0}.bkx>b{font:700 21px/1.45 "SheikhText","Amiri",serif;color:var(--green)}.bkx p{margin:0;font-size:16px;line-height:1.75;color:var(--mute)}
.bkv{flex:none;display:grid;place-items:center;width:104px;aspect-ratio:3/4;padding:9px;box-sizing:border-box;border-radius:9px;background:var(--c,#6a2a33);box-shadow:inset 0 0 0 4px var(--c,#6a2a33),inset 0 0 0 5px #d9b566,0 5px 10px -4px rgba(0,0,0,.5);color:#f3d999;font:700 18px/1.5 "SheikhText","Amiri",serif;text-align:center;overflow:hidden}
.bkl[data-v=l] .bkb{flex-direction:row;padding:10px 12px;text-align:start}.bkl[data-v=l] .bkx,.bkl[data-v=l] .bka{align-items:flex-start}.bkl[data-v=l] .bkx{gap:2px}.bkl[data-v=l] .bkv{width:42px;padding:0;box-shadow:inset 0 0 0 2px var(--c,#6a2a33),inset 0 0 0 3px #d9b566}.bkl[data-v=l] .bkv span{display:none}.bkl[data-v=l] .bkx>b{font-size:18px}.bkl[data-v=l] .bka{font-size:15px}.bkl:not([data-v=c]) .bka small{display:none}.bkl[data-v=g] .bkx>b{font-size:17px}.bkl[data-v=g] .bka{font-size:14.5px}
.bkd{position:relative;display:flex;flex-direction:column;align-items:center;gap:14px;width:min(420px,92vw);max-height:86vh;overflow:auto;box-sizing:border-box;padding:22px 18px;border:1.5px solid var(--gold);border-radius:18px;background:var(--paper);text-align:center}.bkcl{position:absolute;top:10px;inset-inline-end:10px}
.bkv[data-h="1"]{--c:#4a3a63}.bkv[data-h="2"]{--c:#1f4f5e}.bkv[data-h="3"]{--c:#6b4a1c}.bkv[data-h="4"]{--c:#2d5a3d}.bkv[data-h="5"]{--c:#7a4320}.bkv[data-h="6"]{--c:#34466e}.bkv[data-h="7"]{--c:#23594f}
.bkv.im,.bkl[data-v=l] .bkv.im{width:150px;aspect-ratio:5/7;padding:0;background:none;box-shadow:none;border-radius:0;overflow:visible;display:flex;align-items:flex-end;justify-content:center}.bkl[data-v=l] .bkv.im{width:64px}.bkv.im{position:relative}.bkv.im img{position:absolute;bottom:0;left:50%;translate:-50% 0;display:block;width:auto;height:auto;max-width:100%;max-height:100%;border-radius:3px 6px 6px 3px;box-shadow:0 0 0 1px rgba(60,40,10,.18),0 10px 16px -7px rgba(40,25,5,.6),0 2px 4px rgba(40,25,5,.25)}
.bkl[data-v=g]{gap:22px 14px}.bkl[data-v=g] .bkb{padding:0;border:0;background:none;box-shadow:none;border-radius:8px;gap:10px;justify-content:flex-start}.bkl[data-v=g] .bkv.im{width:100%;max-width:190px}.bkl[data-v=g] .bkx{gap:2px}.bkl[data-v=g] .bkb:active img{transform:scale(.97)}.bkb:focus-visible{outline:3px solid var(--gold);outline-offset:4px}
html:not([lang=ar]):not([lang=ur]) .bkv{font-size:12px;line-height:1.4;padding:8px}
.bkn{width:100%;padding-top:10px;border-top:1px solid color-mix(in srgb,var(--gold) 45%,transparent);text-align:start}.bkn h4{margin:0 0 3px;font:700 17px/1.5 "SheikhText","Amiri",serif;color:var(--green)}.bkr .btn svg{width:22px;height:22px;flex:none}.bkr .btn{display:inline-flex;align-items:center;justify-content:center;gap:7px}.bkr .btn{flex:1 1 auto!important;max-width:none!important;white-space:nowrap}
.bks{font:700 16px/1.4 "SheikhText","Amiri",serif;color:var(--gold);border:1px solid var(--gold);border-radius:20px;padding:4px 22px}
.bka{display:flex;flex-direction:column;align-items:center;gap:4px;font:700 18px/1.5 "SheikhText","Amiri",serif;color:#6a2a33}:root[data-theme=dark] .bka{color:var(--gold2,#e9cf8f)}.bkr{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;width:100%;margin-top:6px}.bkr .btn{flex:1 1 110px;padding-inline:8px;text-decoration:none;max-width:240px;margin:0}
html body .hxb [data-k] .bkcn{display:inline-grid;place-items:center;min-width:20px;height:20px;margin-inline-start:6px;padding:0 5px;border-radius:10px;background:#fdf1d3;color:#6a2a33;font:700 12.5px/1 system-ui,sans-serif;font-style:normal;vertical-align:middle;box-shadow:inset 0 0 0 1px #c49a45}'''
def js(lg,u,sec):
    q=lambda s:json.dumps(s,ensure_ascii=False)
    A=','.join('{k:%s,t:%s,d:%s,i:%s}'%(q(k),q(v[0]),q(v[1]),q(I[k])) for k,v in sec.items())
    B=','.join('{s:%s,t:%s,d:%s,u:%s,l:%d,n:%s,a:%s,g:%s,h:%s,o:%s,w:%s,c:%s}'%(q(b['s']),q(b['t'][lg]),q(b.get('d',{}).get(lg,'')),q(b.get('url') or ('https://drive.google.com/file/d/%s/view'%b['drive'] if b.get('drive') else '')),1 if b.get('lesson') else 0,q(b.get('new','')),q(b.get('a',{}).get(lg,'')),q('https://drive.google.com/uc?export=download&id='+b['drive'] if b.get('drive') else b['url'] if b.get('url','').endswith('.pdf') or b.get('dl') else ''),q(b.get('h',{}).get(lg,'')),q(b.get('o',{}).get(lg,'')),q(b.get('w',{}).get(lg,'')),q('books/covers/'+b['c']+'.webp' if b.get('c') else '')) for b in BK)
    return '''/*books0*/const BKU={all:%s,n:%s,soon:%s,open:%s,down:%s,goal:%s,auth:%s,by:%s,close:%s,view:%s,vs:%s,lesson:%s,nw:%s,c:%s,intro:%s};const bkCnt=n=>BKU.c[n===1?0:n===2?1:n<=10?2:3].replace('%%n',AR(n));const BKS=[%s],BKL=[%s];
// طريقة عرض الكتب يختارها الطالب وتتحفظ على جهازه: g مربعات، l قائمة، c بطاقات كبيرة بالتعريف
const BKVK='khadim-books-view',BKVI={g:'<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',l:'<path d="M4 6h16M4 12h16M4 18h16"/>',c:'<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/>'};
let bkV='g',bkS='all';try{bkS=sessionStorage.getItem('khadim-books-sec')||'all'}catch(e){}try{const v=localStorage.getItem(BKVK);if(BKVI[v])bkV=v}catch(e){}
const bkCov=b=>b.c?`<span class="bkv im" aria-hidden="true"><img src="${b.c}" alt="" decoding="async"></span>`:`<span class="bkv" data-h="${BKS.findIndex(s=>s.k===b.s)}" aria-hidden="true"><span>${b.h||b.t}</span></span>`,bkBy=b=>b.a?`<span class="bka"><small>${BKU.by}</small>${b.a}</span>`:'',
bkBtn=b=>`<div class="bkr">${!b.u?`<small class="bks">${BKU.soon}</small>`:b.l?`<a class="btn" href="${b.u}" data-bku="${b.u}">${BKU.lesson}</a>`:`${b.u===b.g&&!b.u.endsWith('.pdf')?'':`<a class="btn" href="${b.u}" data-bku="${b.u}" target="_blank" rel="noopener">${BKU.open}</a>`}${b.g?`<a class="btn alt" href="${b.g}" download data-bku="${b.u}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M12 11v6M9.500 14.500L12 17l2.500-2.500"/></svg>${BKU.down}</a>`:''}`}</div>`;
// صفحة واحدة: شريط الأقسام فوق (يتحرك يمينًا وشمالًا)، وتحته أغلفة كتب القسم المختار من غير دخول ولا رجوع
const booksHome=()=>booksSec(bkS);
function booksSec(k){if(k!=='all'&&!BKS.some(s=>s.k===k))k='all';
 const ic=p=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`,T=[{k:'all',t:BKU.all,d:'',i:BKVI.g}],of=k=>k==='all'?BKL:BKL.filter(b=>b.s===k);T.push(...BKS.filter(s=>of(s.k).length),...BKS.filter(s=>!of(s.k).length)); // الأقسام التي فيها كتب أولًا، بترتيب الشيخ
 app.innerHTML=`<div class="top bktop"><button class="ib" id="bk" aria-label="${TX.back}">${TX.arrow}</button><h2>${TX.books}</h2></div>`+frame(`<div class="bktw"><div class="bkts" role="tablist" aria-label="${TX.books}">${T.map(s=>{const c=of(s.k).length;return `<button role="tab" id="bkt-${s.k}" data-bs="${s.k}" aria-controls="bkp"${c?'':' class="no"'}><i>${ic(s.i)}</i><span>${s.t}</span><em>${c?AR(c):BKU.soon}</em></button>`}).join('')}</div></div><div id="bkp" role="tabpanel"><div class="bkh"><p></p><div class="bkvs" role="group" aria-label="${BKU.view}">${Object.keys(BKVI).map(v=>`<button data-bv="${v}" aria-label="${BKU.vs[v]}" title="${BKU.vs[v]}" aria-pressed="${v===bkV}">${ic(BKVI[v])}</button>`).join('')}</div></div><div class="bkl"></div></div>`);
 const box=app.querySelector('.bkl'),bar=app.querySelector('.bkts'),H=app.querySelector('.bkh');
 const full=b=>`${bkCov(b)}<div class="bkx"><b>${b.t}</b>${BKN().includes(b)?bkBadge(0):''}${bkBy(b)}<p>${b.d}</p>${b.o?`<div class="bkn"><h4>${BKU.goal}</h4><p>${b.o}</p></div>`:''}${b.w?`<div class="bkn"><h4>${BKU.auth}</h4><p>${b.w}</p></div>`:''}${bkBtn(b)}</div>`;
 const draw=()=>{const L=of(k),N=BKN(),s=T.find(s=>s.k===k);bkS=k;try{sessionStorage.setItem('khadim-books-sec',k)}catch(e){}
  app.querySelectorAll('.hpg').forEach(e=>e.remove());
  bar.querySelectorAll('button').forEach(e=>{const on=e.dataset.bs===k;e.setAttribute('aria-selected',on);e.tabIndex=on?0:-1;e.classList.toggle('nw',N.some(b=>b.s===e.dataset.bs))});
  app.querySelector('#bkp').setAttribute('aria-labelledby','bkt-'+k);H.querySelector('p').textContent=s.d;H.classList.toggle('no',!L.length);box.dataset.v=L.length?bkV:'';box.dataset.s=k;
  box.innerHTML=!L.length?`<div class="bke"><i>${ic(s.i)}</i><b>${BKU.soon}</b><p>${BKU.intro}</p></div>`:L.map((b,i)=>bkV==='c'?`<article class="bkb">${full(b)}</article>`:`<button class="bkb" data-bi="${i}" data-bu="${b.u}">${bkCov(b)}<span class="bkx"><b>${b.t}</b>${bkBy(b)}${N.includes(b)?bkBadge(0):''}</span></button>`).join('');
  box.querySelectorAll('[data-bi]').forEach(e=>e.onclick=()=>{const d=document.createElement('div');d.className='dlg';d.innerHTML=`<div class="bkd" role="dialog" aria-modal="true"><button class="ib bkcl" aria-label="${BKU.close}">✕</button>${full(L[+e.dataset.bi])}</div>`;document.body.appendChild(d);const q=()=>{d.remove();draw();const n=box.querySelector(`[data-bi="${e.dataset.bi}"]`);if(n)n.focus({preventScroll:true})};d.onclick=x=>{if(x.target===d||x.target.closest('.bkcl'))q()};d.onkeydown=x=>{if(x.key==='Escape')q()};d.querySelector('.bkcl').focus()})};
 const mid=e=>{const a=bar.getBoundingClientRect(),b=e.getBoundingClientRect();bar.scrollBy({left:b.left+b.width/2-a.left-a.width/2,behavior:'auto'})};
 const pick=(e,f)=>{k=e.dataset.bs;draw();mid(e);if(f)e.focus({preventScroll:true});const w=app.querySelector('.bktw'),y=w.parentNode.getBoundingClientRect().top;if(y<0)scrollBy(0,y)};
 bar.onclick=x=>{const e=x.target.closest('button');if(e)pick(e)};
 bar.onkeydown=x=>{const r=getComputedStyle(bar).direction==='rtl',m={ArrowLeft:r?1:-1,ArrowRight:r?-1:1}[x.key];if(!m)return;x.preventDefault();const A=[...bar.children],n=A[A.findIndex(e=>e.dataset.bs===k)+m];if(n)pick(n,1)};
 app.querySelectorAll('[data-bv]').forEach(e=>e.onclick=()=>{bkV=e.dataset.bv;try{localStorage.setItem(BKVK,bkV)}catch(x){}app.querySelectorAll('[data-bv]').forEach(o=>o.setAttribute('aria-pressed',o===e));draw()});
 draw();document.getElementById('bk').onclick=home;scrollTo(0,0);mid(bar.querySelector(`[data-bs="${k}"]`))}
// علامة «جديد» (نجمة دهبية + العدد): الكتاب اللي فيه "new" في books.json، لمدة 60 يومًا، لحد ما الطالب يفتحه (يتحفظ على جهازه)
const BKSEEN='khadim-books-seen',bkSeen=()=>{try{return JSON.parse(localStorage.getItem(BKSEEN)||'[]')}catch(e){return []}};
function BKN(){const s=bkSeen(),t=Date.now();return BKL.filter(b=>b.n&&t-Date.parse(b.n)<5184e6&&!s.includes(b.u))}
const bkBadge=n=>`<span class="bknew"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.8 5.9 6.5.8-4.8 4.5 1.2 6.4L12 17.1l-5.7 3.1 1.2-6.4-4.8-4.5 6.5-.8z"/></svg>${BKU.nw}${n?' '+AR(n):''}</span>`;
function bkMark(){const N=BKN(),by={};N.forEach(b=>by[b.s]=(by[b.s]||0)+1);
 document.querySelectorAll('.bknew').forEach(e=>{if(!N.length)e.remove()});if(!N.length)return;
 const add=(el,n,where)=>{if(!el)return;const has=where==='afterend'?(el.nextElementSibling&&el.nextElementSibling.classList.contains('bknew')):!!el.querySelector(':scope>.bknew');if(!has)el.insertAdjacentHTML(where||'beforeend',bkBadge(n))};
 document.querySelectorAll('.hxb .hrm b').forEach(e=>add(e,N.length,'afterend'));
 document.querySelectorAll('.secs [data-main=b] h3').forEach(e=>add(e,N.length,'afterend'));
 document.querySelectorAll('.hxb [data-k]').forEach(e=>{if(by[e.dataset.k])add(e,by[e.dataset.k])});}
function bkCount(){document.querySelectorAll('.hxb [data-k]').forEach(e=>{const c=BKL.filter(b=>b.s===e.dataset.k).length;if(!c||e.querySelector(':scope>.bkcn'))return;e.insertAdjacentHTML('beforeend',`<em class="bkcn" title="${bkCnt(c)}">${AR(c)}</em>`)})}
new MutationObserver(()=>{bkMark();bkCount()}).observe(document.body,{childList:true,subtree:true});addEventListener('pageshow',bkMark);
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('[data-bku]');if(!a)return;try{const s=bkSeen();if(!s.includes(a.dataset.bku)){s.push(a.dataset.bku);localStorage.setItem(BKSEEN,JSON.stringify(s))}}catch(x){}});
// من فروع البطاقة في الرئيسية: يفتح صفحة الكتب على القسم نفسه
window.khBooks={L:BKS,go:k=>booksSec(k||'all')};window.khSurs=i=>{if(i===undefined)return SURS;useSur(SURS[i]);surHome()};/*books1*/
'''%(q(u['all']),q(u['n']),q(u['soon']),q(u['open']),q(u['down']),q(u['goal']),q(u['auth']),q(u['by']),q(u['close']),q(u['view']),q(u['vs']),q(u['lesson']),q(u['nw']),q(u['c']),q(u['intro']),A,B)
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
