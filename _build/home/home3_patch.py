# -*- coding: utf-8 -*-
"""رئيسية أهدأ وقسم الأذكار (طلب د. إسلام واقتراح الشيخ، 1 يناير 2027).
الترتيب: القرآن الكريم (اقرأ، الحفظ، المراجعة، الروايات، المتون، الترجمات)، ثم «الأذكار وأدوات المسلم» (العربية: بطاقة الأذكار تفتح adhkar.html)،
ثم «المكتبة والاختبارات» (أقسام المكتبة التي فيها كتب ظاهرة، والباقي خلف «كل الأقسام»)، ثم توجيهات الشيخ وأخبار الأكاديمية، ثم قسم الأطفال آخر الصفحة.
والطفل (الشكل ولد أو بنت في الترحيب: w = b أو y أو g) يجد قسم الأطفال بعد القرآن مباشرة. وسطر صغير تحت البحث ينقل إلى كل قسم.
يشغّله finish.sh بعد rc5_patch وقبل adult_build:   python3 _build/home/home3_patch.py <site>   (آمن لو اتكرر)"""
import sys,re,json
S=sys.argv[1]
T={
'index':dict(q='الْقُرْآنُ الْكَرِيم',dt='الْأَذْكَارُ وَأَدَوَاتُ الْمُسْلِم',b='الْمَكْتَبَةُ وَالِاخْتِبَارَات',k='قِسْمُ الْأَطْفَال',
  nav=['الْقُرْآن','الْأَذْكَار','الْمَكْتَبَة','الْأَطْفَال'],more='كُلُّ الْأَقْسَام ({n})',less='أَقَلّ',
  dk=dict(t='الْأَذْكَار',s='أَذْكَارُ الْيَوْمِ وَاللَّيْلَة، وَالسَّفَرِ وَالْحَضَر، وَمَعَ كُلِّ ذِكْرٍ مَنْ رَوَاه',c=[['sabah','الصَّبَاح'],['masa','الْمَسَاء'],['nawm','النَّوْم'],['badsalah','بَعْدَ الصَّلَاة'],['safar','السَّفَر']],all='كُلُّ الْأَذْكَار'),mh='الْمُتُونُ الْخَمْسَةُ فِي التَّجْوِيدِ وَالْقِرَاءَات',mu=[["tuhfa", "تحفة الأطفال والغلمان في تجويد القرآن", "للإمام سليمان بن حسين بن محمد الجمزوري"], ["jazariyyah", "المقدمة فيما يجب على قارئ القرآن أن يعلمه، المشهورة بـ المقدمة الجزرية", "للإمام أبي الخير محمد بن محمد بن محمد بن علي بن يوسف المعروف بابن الجزري"], ["shatibiyyah", "حرز الأماني ووجه التهاني، المشهورة بـ الشاطبية", "للإمام أبي محمد القاسم بن فِيرُّه بن خلف بن أحمد الرُّعيني الشاطبي"], ["durrah", "الدرة المضية في القراءات الثلاث المرضية", "للإمام أبي الخير محمد بن محمد بن محمد بن علي بن يوسف المعروف بابن الجزري"], ["tayyibah", "طيبة النشر في القراءات العشر", "للإمام أبي الخير محمد بن محمد بن محمد بن علي بن يوسف المعروف بابن الجزري"]],pg='صَفْحَة {p}'),
'en':dict(q='The Noble Quran',dt='Muslim tools',b='Library and tests',k='Kids section',nav=['Quran','Muslim tools','Library','Kids'],more='All sections ({n})',less='Fewer',dk=None,mh='The five mutun of tajwid and the qira’at',mu=[["tuhfa", "Tuhfat al-Atfal wal-Ghilman fi Tajwid al-Quran", "Imam Sulayman ibn Husayn ibn Muhammad al-Jamzuri"], ["jazariyyah", "Al-Muqaddimah (al-Jazariyyah)", "Imam Ibn al-Jazari"], ["shatibiyyah", "Hirz al-Amani wa Wajh al-Tahani (al-Shatibiyyah)", "Imam al-Qasim ibn Firruh al-Shatibi"], ["durrah", "Al-Durrah al-Mudiyyah fi al-Qira’at al-Thalath al-Mardiyyah", "Imam Ibn al-Jazari"], ["tayyibah", "Tayyibat al-Nashr fi al-Qira’at al-‘Ashr", "Imam Ibn al-Jazari"]],pg='Page {p}'),
'ur':dict(q='قرآنِ کریم',dt='مسلم کے اوزار',b='کتب خانہ اور امتحانات',k='بچوں کا حصہ',nav=['قرآن','مسلم کے اوزار','کتب خانہ','بچے'],more='تمام حصے ({n})',less='کم',dk=None,mh='تجوید اور قراءات کے پانچ متون',mu=[["tuhfa", "تحفة الأطفال والغلمان في تجويد القرآن", "للإمام سليمان بن حسين بن محمد الجمزوري"], ["jazariyyah", "المقدمة فيما يجب على قارئ القرآن أن يعلمه، المشهورة بـ المقدمة الجزرية", "للإمام أبي الخير محمد بن محمد بن محمد بن علي بن يوسف المعروف بابن الجزري"], ["shatibiyyah", "حرز الأماني ووجه التهاني، المشهورة بـ الشاطبية", "للإمام أبي محمد القاسم بن فِيرُّه بن خلف بن أحمد الرُّعيني الشاطبي"], ["durrah", "الدرة المضية في القراءات الثلاث المرضية", "للإمام أبي الخير محمد بن محمد بن محمد بن علي بن يوسف المعروف بابن الجزري"], ["tayyibah", "طيبة النشر في القراءات العشر", "للإمام أبي الخير محمد بن محمد بن محمد بن علي بن يوسف المعروف بابن الجزري"]],pg='صفحہ {p}'),
}
CSS='''<style id="h3css">
#app.h2 .h3t{display:flex;align-items:center;gap:10px;margin:22px 2px 10px;font:700 clamp(18px,5vw,21px)/1.5 "SheikhText","Amiri",serif;color:var(--gold,#94701f)}#app.h2 .h3t::before,#app.h2 .h3t::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,var(--gold,#c9a24a))}#app.h2 .h3t::after{transform:scaleX(-1)}
#app.h2 .hxw>.h3t:first-of-type{margin-top:12px}
.h3q{display:flex;gap:7px;margin:10px 0 2px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}.h3q::-webkit-scrollbar{display:none}
.h3q button{flex:1 0 auto;min-height:40px;padding:2px 14px;border:1.5px solid color-mix(in srgb,var(--gold,#c9a24a) 75%,transparent);border-radius:20px;background:var(--paper,#fffdf6);color:var(--wine,#6a2a33);font:700 16.5px/1.3 "SheikhText","Amiri",serif;white-space:nowrap;cursor:pointer}
.h3q button:active{background:color-mix(in srgb,var(--gold,#c9a24a) 20%,transparent)}
:root:is([data-theme=dark],[data-theme=green]) .h3q button{background:#ffffff10;color:#f0cd7c}
.hg.hg2{margin-top:0}.hg2>:is(.e,.xc){grid-column:span 3!important;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:1px;min-height:112px!important;padding:8px 6px!important;text-align:center}
.hg2>:is(.e,.xc) svg{width:32px!important;height:32px!important}.hg2>:is(.e,.xc) b{font-size:19px!important}.hg2>:is(.e,.xc) small{font-size:13.5px}.hg2>.e .pr{width:70%!important;margin:4px 0 0!important}.hg2>.e .pt{text-align:center}.hg2>.e:last-child{grid-column:1/-1!important}
.lib .ls .h3e{display:none}.lib.h3o .ls .h3e{display:block}.lib .ls .h3mr{grid-column:1/-1;min-height:38px!important;border-style:dashed!important;background:none!important;color:#f8dd97!important;font-size:16px!important}
.h3k{margin-top:4px}
.h3v{display:inline-grid;place-items:center;width:20px;height:20px;margin-inline-start:5px;vertical-align:middle;border-radius:50%;background:#ffffff26;border:1px solid #f3cf7a80}.h3v svg{width:12px!important;height:12px!important;margin:0!important;fill:none;stroke:#f8e3ae;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.hdk .hdt{padding-inline-end:30px}.hdk .hsh svg{width:15px!important;height:15px!important;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;margin:0}
.h3ms .rwg .hi{align-items:flex-start;padding-block:9px;line-height:1.6}.h3ms .rwg .hi small{margin-top:2px;line-height:1.55}.h3ms .rwg .hi em{display:block;font-style:normal;font-size:13px;color:#2b7a50;font-weight:700}
.htl .hdk{position:relative;display:block;margin:0 0 12px;padding:10px 14px 12px;border:1.5px solid #d3b272;border-radius:22px;background:linear-gradient(170deg,#2b7a50,#144a31);color:#fff3dc;text-decoration:none;box-shadow:0 8px 14px -10px #000a}
.hdk .hdt{display:grid;grid-template-columns:44px minmax(0,1fr);align-items:center;gap:0 12px;color:inherit;text-decoration:none}.hdk .hdt svg{grid-row:1/3;width:40px;height:40px;color:#f3cf7a}.hdk .hdt b{font:700 23px/1.4 "SheikhText","Amiri",serif}.hdk .hdt small{font-size:14.5px;line-height:1.5;color:#f6e6c3}
.hdk .hdc{display:flex;flex-wrap:wrap;gap:7px;margin-top:9px}.hdk .hdc a{flex:1 1 auto;display:grid;place-items:center;min-height:40px;padding:2px 12px;border:1px solid #d9b56699;border-radius:13px;background:#ffffff17;color:#fdf1d3;font:700 16.5px/1.3 "SheikhText","Amiri",serif;text-decoration:none;white-space:nowrap}
.hdk .hdc a.on{background:linear-gradient(#f6dc93,#d9ac45);color:#3b1a14;border-color:#fff4d2}.hdk .hdc a:active{background:#ffffff33}
</style>'''
JS=r'''<script id="h3js">(()=>{const T=__T__,app=document.getElementById('app');if(!app)return;
const $=s=>app.querySelector(s),mk=(t,c,h)=>{const e=document.createElement(t);e.className=c;if(h!=null)e.innerHTML=h;return e};
const sv=p=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const kid=()=>{try{const K=JSON.parse(localStorage.getItem('khadim-kids')||'{}')||{},i=localStorage.getItem('khadim-kid'),A=Object.keys(K).filter(k=>/^k:/.test(k)),k=K['k:'+i]||(A.length?K[A[0]]:null);return!!k&&['b','y','g'].includes(k.w)}catch(e){return false}};
const nowK=()=>{const h=new Date().getHours();return h>=3&&h<12?'sabah':h>=14&&h<21?'masa':(h>=21||h<3)?'nawm':''};
const H=(t,id)=>{const e=mk('h2','h3t',t);e.id=id;return e};
let B=null,K=null,Q=null,MV=0,MT=0;
const HI='<path d="M7 11V6.500a1.500 1.500 0 0 1 3 0V11M10 10V4.500a1.500 1.500 0 0 1 3 0V10M13 10V5.500a1.500 1.500 0 0 1 3 0V12M16 9a1.500 1.500 0 0 1 3 0v5a7 7 0 0 1-7 7h-.5a6.500 6.500 0 0 1-5.200-2.600L3.500 15a1.500 1.500 0 0 1 2.200-2L7 14.300V11"/>',CV='<path d="M6 9.500l6 6 6-6"/>';
const AN=n=>document.documentElement.lang==='ar'?String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]):String(n);
// قائمة المتون الخمسة بترتيب الشيخ وأسمائها الكاملة: الضغط على البطاقة يفتحها، ومنها إلى المتن مباشرة (طلب د. إسلام 1 يناير)
function mtS(){const o=mk('div','hdr rws h3ms'),f=document.activeElement,ic=(app.querySelector('.hg .d2 svg')||{}).outerHTML||'';
 o.innerHTML=`<nav role="dialog" aria-modal="true" aria-label="${T.mh}"><div class="hh">${ic}<b>${T.mh}</b><button type="button" class="hc" aria-label="×">×</button></div><div class="rwg">${T.mu.map(([k,n,a])=>{let p=0;try{p=+localStorage.getItem('khadim-mushaf-'+k+'~page')||0}catch(e){}return`<a class="hi g2" href="matn.html?m=${k}"><i>${ic}</i><span>${n}<small>${a}</small>${p>1?`<em>${T.pg.replace('{p}',AN(p))}</em>`:''}</span></a>`}).join('')}</div></nav>`;
 const x=()=>{o.remove();removeEventListener('keydown',kk,true);f&&f.focus&&f.focus({preventScroll:true})},kk=e=>{if(e.key==='Escape'){e.stopPropagation();x()}};addEventListener('keydown',kk,true);o.onclick=e=>{if(e.target===o||e.target.closest('.hc'))x()};document.body.append(o);o.querySelector('.hc').focus()}
function chev(g){for(const c of g.querySelectorAll(':scope>.d,:scope>.d2')){const sm=c.querySelector('small');if(sm&&!sm.querySelector('.h3v'))sm.insertAdjacentHTML('beforeend',`<i class="h3v" aria-hidden="true">${sv(CV)}</i>`);if(c.matches('.d2')&&!c.dataset.h3s){c.dataset.h3s=1;c.setAttribute('aria-haspopup','dialog');c.addEventListener('click',e=>{if(e.target.closest('.hsh'))return;e.preventDefault();mtS()})}}}
function lay(){if(MV>40)return;   // حماية: لا يدخل في دوران لو نقل سكربت آخر نفس العناصر
const w=$('.hxw'),g=w&&w.querySelector('nav.hg'),tl=$('.htl');if(!g||!tl||!(g.dataset.h3||g.querySelector('.lib')))return;chev(g);
 if(!g.dataset.h3){g.dataset.h3=1;
  app.querySelectorAll('[data-h3w]').forEach(e=>e.remove());   // بعد الرجوع بزر المتصفح تُبنى الرئيسية من جديد
  Q=H(T.q,'h3-q');g.before(Q);
  const g2=mk('nav','hg hg2');['.lib','.e','.xc'].forEach(s=>{const e=g.querySelector(s);e&&g2.append(e)});
  B=mk('section','h3lb');B.dataset.h3w=1;B.append(H(T.b,'h3-b'),g2);
  const P=w.querySelector('.hxp');K=mk('section','h3k');K.dataset.h3w=1;K.append(H(T.k,'h3-k'));if(P)K.append(P);
  const nv=mk('nav','h3q');nv.dataset.h3w=1;nv.setAttribute('aria-label',T.q);nv.innerHTML=T.nav.map((x,i)=>`<button type="button" data-g="${['h3-q','h3-t','h3-b','h3-k'][i]}">${x}</button>`).join('');
  nv.onclick=e=>{const b=e.target.closest('[data-g]');if(!b)return;const t=document.getElementById(b.dataset.g);t&&t.scrollIntoView({behavior:'smooth',block:'start'})};w.prepend(nv)}
 // عنوان الأدوات، وبطاقة الأذكار (العربية)
 const h2=tl.querySelector('h2');if(h2&&h2.textContent!==T.dt){h2.textContent=T.dt;h2.id='h3-t'}
 if(T.dk&&!tl.querySelector('.hdk')){const d=T.dk,n=nowK(),c=mk('div','hdk',`<a class="hdt" href="adhkar.html">${sv(HI)}<b>${d.t}</b><small>${d.s}</small></a><div class="hdc">${d.c.map(([k,x])=>`<a href="adhkar.html#${k}"${k===n?' class="on"':''}>${x}</a>`).join('')}<a href="adhkar.html">${d.all}</a></div>`);const x=document.createElement('span');x.className='hsh';x.setAttribute('role','button');x.tabIndex=0;x.setAttribute('aria-label',((window.khShareT||{}).h||'')+': '+d.t);x.title=(window.khShareT||{}).h||'';Object.assign(x.dataset,{kh:'c:az',t:d.t,a:d.s,col:'#1f6a45',ic:HI});x.innerHTML=window.khShareIcon||'';x.onkeydown=z=>{if(z.key==='Enter'||z.key===' '){z.preventDefault();x.click()}};c.append(x);h2.after(c)}
 {const c=tl.querySelector('.hdk');if(c&&h2&&c.previousElementSibling!==h2)h2.after(c)}   // رمضان يُضاف بعدها أحيانًا، والأذكار أولًا
 // المكتبة: الأقسام التي فيها كتب ظاهرة، والباقي خلف «كل الأقسام»
 const lb=B&&B.querySelector('.lib'),ls=lb&&lb.querySelector('.ls');if(ls){const L=[...ls.querySelectorAll('button[data-ls]')];L.forEach(b=>b.classList.toggle('h3e',!b.querySelector('em')));const ne=L.filter(b=>!b.querySelector('em')).length;let m=ls.querySelector('.h3mr');
  if(ne&&!m){m=mk('button','h3mr');m.type='button';m.onclick=()=>{lb.classList.toggle('h3o');m.textContent=lb.classList.contains('h3o')?T.less:T.more.replace('{n}',L.length)};ls.append(m)}if(m){if(!ne)m.remove();else{const x=lb.classList.contains('h3o')?T.less:T.more.replace('{n}',L.length);if(m.textContent!==x)m.textContent=x}}}
 // الترتيب: بعد مربعات القرآن: (الأطفال للطفل) ← الأذكار والأدوات ← المكتبة والاختبارات ← توجيهات الشيخ ← الأكاديمية ← (الأطفال للكبار)
 const kd=kid(),seq=[kd?K:null,tl,B,$('.tjw'),$('.acad'),kd?null:K].filter(Boolean);let p=w;for(const e of seq){if(p.nextElementSibling!==e){p.after(e);MV++;clearTimeout(MT);MT=setTimeout(()=>MV=0,1500)}p=e}}
new MutationObserver(lay).observe(document.body,{childList:true,subtree:true});lay();
addEventListener('storage',e=>{if(e.key==='khadim-kid'||e.key==='khadim-kids')lay()})})();</script>'''
for f,t in T.items():
    p=f'{S}/{f}.html';x=open(p,encoding='utf-8',newline='').read()
    x=re.sub(r'<style id="h3css">.*?</style>','',x,flags=re.S);x=re.sub(r'<script id="h3js">.*?</script>','',x,flags=re.S)
    k=x.rindex('</body>');x=x[:k]+CSS+JS.replace('__T__',json.dumps(t,ensure_ascii=False))+x[k:]
    open(p,'w',encoding='utf-8',newline='').write(x);print('home3',f)
