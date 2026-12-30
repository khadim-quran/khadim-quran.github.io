(()=>{const R=document.documentElement;if(!R.classList.contains('m2'))return;const g=i=>document.getElementById(i),B=document.body,bt=g('bt'),bb=g('bb');
const me=document.documentElement.lang,X={ar:{mp:'خريطة حفظي',m:'المزيد',cl:'الألوان',pn:'القلم',nt:'ملاحظاتي',ky:'شرح الألوان',fs:'ملء الشاشة',sh:'شكل الصفحة',st:'الضبط',gd:'دليل المستخدم',pg:'صفحة',hz:'الحزب',jz:'الجزء',q:['الربع الأول','الربع الثاني','الربع الثالث','الربع الرابع']},en:{mp:'My hifz map',m:'More',cl:'Colours',pn:'Pen',nt:'My notes',ky:'Colour key',fs:'Full screen',sh:'Page look',st:'Settings',gd:'User guide',pg:'Page',hz:'Hizb',jz:'Juz',q:['quarter 1','quarter 2','quarter 3','quarter 4']},ur:{mp:'میرے حفظ کا نقشہ',m:'مزید',cl:'رنگ',pn:'قلم',nt:'میرے نوٹس',ky:'رنگوں کی وضاحت',fs:'پوری اسکرین',sh:'صفحے کا انداز',st:'ترتیبات',gd:'رہنما',pg:'صفحہ',hz:'حزب',jz:'پارہ',q:['پہلا ربع','دوسرا ربع','تیسرا ربع','چوتھا ربع']}}[me];
// مرة واحدة: كل المصاحف تفتح بالألوان. وبعدها اختيار القارئ هو الباقي
if(!LS.g('colv',0)){LS.s('colv',1);if(MU.plain())MU.setPl(0)}
// علامة بداية الربع: الوسام والشريط الذهبي معًا، ظاهرة من الأصل، ويخفيها القارئ من الضبط. اختيار واحد لكل المصاحف
{const K='khadim-mushaf-rubmark',W={ar:['علامة بداية الربع','وسام في هامش الصفحة، وشريط ذهبي عند أول كلمة','ربع','الحزب'],en:['Quarter marks','A medallion in the margin and a gold band at the first word','ربع','الحزب'],ur:['ربع کے آغاز کا نشان','صفحے کے حاشیے میں نشان، اور پہلے لفظ پر سنہری پٹی','ربع','الحزب']}[me],on=()=>{try{return localStorage.getItem(K)!=='0'}catch(e){return true}},ap=()=>R.classList.toggle('norb',!on());ap();
window.KMrb={ui:()=>`<label class="setc m2pv"><input type="checkbox" id="s-rb"${on()?' checked':''}><span>${W[0]}<small>${W[1]}</small></span><i aria-hidden="true" dir="rtl"><b>${W[2]}<br>${W[3]}<u>3</u></b><s></s></i></label>`,wire:()=>{const c=g('s-rb');if(c)c.onchange=()=>{try{localStorage.setItem(K,c.checked?'1':'0')}catch(e){}ap()}}}}
// السطر العلوي
const ti=g('ti'),sr=g('b-sr'),tb=g('trb'),tm=g('tms');if(tb)bt.append(tb);if(tm)bt.append(tm);
const pr=document.createElement('div');pr.id='m2p';pr.innerHTML='<i></i>';bt.append(pr);
let bySr=0;if(sr)sr.onclick=e=>{e.stopPropagation();bySr=1;ti.click();bySr=0};
const ix=()=>{ixT='s';index()};
bt.addEventListener('click',e=>{if(bySr||!e.target.closest('#ti'))return;e.stopImmediatePropagation();e.preventDefault();ix()},true);
bt.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target===ti){e.stopImmediatePropagation();e.preventDefault();ix()}},true);
const track=()=>window.khTrack&&khTrack.s.c||'r';
const head=()=>{const r=rubOf(...firstStart(cur)),s=ti.querySelector('small');if(!s)return;if(s.dataset.m2!==String(cur)){const nm=SN(first(cur)[0]);ti.innerHTML=`${esc(nm)}<i class="vv" aria-hidden="true"></i><small data-k="1" data-m2="${cur}">${X.pg} ${AR(cur)} · ${X.hz} ${AR(Math.floor(r/4)+1)} · ${X.q[r%4]}</small>`;ti.title='';ti.setAttribute('aria-label',`${g('b-ix').textContent.trim()}: ${nm}, ${s.textContent}`)}
 pr.firstChild.style.width=(track()==='h'&&window.KH_REV?100-cur/NP*100:cur/NP*100)+'%';[...book.children].forEach((e,i)=>e.classList.toggle('cu',i===cur-1))};
new MutationObserver(head).observe(ti,{childList:true});head();
// السطر السفلي و«المزيد»
const sv=p=>`<svg viewBox="0 0 24 24" aria-hidden="true">${p}</svg>`,mr=document.createElement('button');mr.type='button';mr.id='b-mr';mr.className='ic';mr.innerHTML=sv('<circle cx="5.500" cy="12" r="1.300"/><circle cx="12" cy="12" r="1.300"/><circle cx="18.500" cy="12" r="1.300"/>')+`<span>${X.m}</span>`;bb.append(mr);
// أيقونات رفيعة من عائلة واحدة
for(const[i,p]of[['b-hm','<path d="M4 11.200L12 4.500l8 6.700M6 9.800V19.500h12V9.800"/>'],['b-ix','<path d="M9 6.500h11M9 12h11M9 17.500h11"/><circle cx="4.800" cy="6.500" r=".7"/><circle cx="4.800" cy="12" r=".7"/><circle cx="4.800" cy="17.500" r=".7"/>'],['b-au','<path d="M4.500 16v-3.500a7.500 7.500 0 0 1 15 0V16"/><rect x="3.500" y="14" width="4" height="6" rx="1.800"/><rect x="16.500" y="14" width="4" height="6" rx="1.800"/>']]){const v=g(i)&&g(i).querySelector('svg');if(v)v.innerHTML=p}
// أول الدخول: تظهر الأزرار لحظات ثم تترك الصفحة كاملة
if(!LS.g('stay',0)){let t=setTimeout(()=>{if(B.classList.contains('ui')&&!g('sh').classList.contains('on')&&!document.getElementById('qs')&&!edit)MU.setV(1,true)},5000);for(const e of['pointerdown','keydown'])addEventListener(e,()=>clearTimeout(t),{once:true,capture:true})}
const ic=(id,f)=>{const s=g(id)&&g(id).querySelector('svg');return s?s.outerHTML:sv(f)};
mr.onclick=()=>{const c=g('b-nt')&&g('b-nt').querySelector('.mncnt'),n=c&&!c.hidden?c.textContent:'',L=[['b-ed',X.pn],['b-nt',X.nt,1],['b-ly',X.ky],['b-bg',X.fs],['b-th',X.sh],['b-st',X.st],['b-gd',X.gd]].filter(x=>g(x[0]));if(window.KMmap)L.splice(2,0,['KMmap',X.mp]);if(window.KMmine)L.splice(3,0,['KMmine',KMmineT]);
 open_(`<h2>${X.m}</h2><div class="m2g">${L.map(x=>`<button type="button" data-m2="${x[0]}"${x[2]?` aria-pressed="${g(x[0]).getAttribute('aria-pressed')}"`:''}><i>${ic(x[0],x[0]==='KMmine'?'<path d="M6 4h11.500a1 1 0 0 1 1 1v14.500H7A2 2 0 0 1 5 17.500V5a1 1 0 0 1 1-1zM5 17.500a2 2 0 0 1 2-2h11.500M9 8h6M9 11h6"/>':'<path d="M4.500 4.500h6v6h-6zM13.500 4.500h6v6h-6zM4.500 13.500h6v6h-6zM15 16.500l1.700 1.700 3-3.400"/>')}</i><span>${x[1]}${x[2]&&n?` <em>${n}</em>`:''}</span></button>`).join('')}</div>`);
 g('sh').querySelectorAll('[data-m2]').forEach(b=>b.onclick=e=>{e.stopPropagation();shut();/^KM/.test(b.dataset.m2)?window[b.dataset.m2]():g(b.dataset.m2).click()})};
// الرجوع إلى المصحف من البرنامج بضغطة واحدة: المصحف يبقى مصغّرًا
addEventListener('pagehide',()=>{try{const c=track(),t=window.khTrack&&khTrack.s[c],f=location.pathname.split('/').pop()||'mushaf.html',q=new URLSearchParams();if(typeof RIW!=='undefined')q.set('r',RIW);q.set('t',c);
 localStorage.setItem('khadim-from-mushaf',JSON.stringify({f,u:f+'?'+q+(t&&t.p===cur?'':'#'+firstStart(cur).join(':')),p:cur,s:SN(first(cur)[0]),r:typeof RIW!=='undefined'?(g('b-rw').querySelector('b')||{}).textContent:'',t:Date.now()}))}catch(e){}});
layout();{let h=bt.offsetHeight,t;try{new ResizeObserver(()=>{if(Math.abs(bt.offsetHeight-h)<3)return;h=bt.offsetHeight;clearTimeout(t);t=setTimeout(()=>{if(!FXm()&&B.classList.contains('ui')&&!edit)layout()},80)}).observe(bt)}catch(e){}}})();
