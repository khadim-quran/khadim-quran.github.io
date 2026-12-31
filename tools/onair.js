// شريط درس الشيخ أعلى الرئيسية، بتوقيت القاهرة (الصيفي والشتوي وحدهما). حالاته:
//   اعتذار: طول اليوم · تغيّر الموعد: من أول اليوم · عدّ تنازلي: قبل الدرس بـ SOON دقيقة، ثم تنبيه أقوى (hot) في آخر HOT دقيقة · «الآن بث مباشر»: من البداية إلى النهاية.
// المصدر جدول الأكاديمية: ورقة «البث» (اليوم، التاريخ، الحالة، من، إلى، ملاحظة) صف لكل درس بتاريخه، وإن لم يوجد صف اليوم
// فصفوف «جدول» في «الأخبار» لمدة DUR دقيقة، وإن تعذّر كله فالسبت والاثنين والأربعاء 9 مساءً. وصف «اعتذار» في «الأخبار» يعمل أيضًا.
// الرابط من زر «غرفة المحاضرات» في الصفحة، فلا يُكتب هنا.
// والمشاركة: khLesson() تعطي درس اليوم، أو القادم إن لم يكن اليوم درس، فترسمه share.js بطاقة جاهزة. ورابط index.html#dars يفتح البطاقة مباشرة.
(()=>{
const D=document,app=D.getElementById('app');if(!app)return;
const DUR=60,SOON=360,HOT=30,DOOR=30,KEY='khadim-air-v1',URL_='https://docs.google.com/spreadsheets/d/1UOTVDp-ASNbqGtqVAJTlrPNtAlVRUWTp8QRJ-_l5ABU/export?format=csv&gid=730001001';
const lg=(D.documentElement.lang||'ar').slice(0,2);
const X={
ar:{n:'الْآنَ بَثٌّ مُبَاشِر',s:'دَرْسُ الشَّيْخِ مُصْطَفَى صَقْر',a:'دَرْسُ الشَّيْخِ مُصْطَفَى صَقْر بَعْدَ',k:'تَيْسِيرًا عَلَيْكُم، يَظْهَرُ رَابِطُ الدُّخُولِ هُنَا قَبْلَ الدَّرْسِ بِنِصْفِ سَاعَة',k2:'وَجَمِيعُ رَوَابِطِ الْأَكَادِيمِيَّةِ ثَابِتَةٌ دَائِمًا أَسْفَلَ الصَّفْحَة، وَمِنْهَا «غُرْفَةُ الْمُحَاضَرَات»',f:'بَاقِي أَقَلُّ مِنْ نِصْفِ سَاعَةٍ عَلَى دَرْسِ الشَّيْخِ مُصْطَفَى صَقْر',o:'اعْتَذَرَ الشَّيْخُ مُصْطَفَى صَقْر عَنْ دَرْسِ الْيَوْم',c:'مَوْعِدٌ جَدِيدٌ لِدَرْسِ الْيَوْم',t:(a,b)=>`مِن ${a} إِلَى ${b} بِتَوْقِيتِ الْقَاهِرَة`,am:'صَبَاحًا',pm:'مَسَاءً',g:'ادْخُلْ',sh:'شرح الشاطبية والدُّرَّة',ty:'شَرْحُ طَيِّبَةِ النَّشْر',N:'الشَّيْخُ مُصْطَفَى فَتْحِي صَقْر',d:['دَرْسُ الْيَوْم','دَرْسُ الْغَد','الدَّرْسُ الْقَادِم','اعْتِذَارٌ عَنْ دَرْسِ الْيَوْم'],S:['شَارِكْ دَرْسَ الْيَوْم','شَارِكِ الِاعْتِذَار'],e:'لِلدُّخُولِ إِلَى الدَّرْسِ مُبَاشَرَة'},
en:{n:'Live now',s:'Sheikh Mustafa Saqr’s lesson',a:'Sheikh Mustafa Saqr’s lesson starts in',k:'For your convenience, the link to join appears here half an hour before the lesson',k2:'All the Academy links are always at the bottom of the page, including the “Lecture room”',f:'Less than half an hour to Sheikh Mustafa Saqr’s lesson',o:'Sheikh Mustafa Saqr has excused himself from today’s lesson',c:'New time for today’s lesson',t:(a,b)=>`${a} to ${b}, Cairo time`,am:'AM',pm:'PM',g:'Join',sh:'Explanation of al-Shatibiyyah and al-Durrah',ty:'Explanation of Tayyibat al-Nashr',N:'Sheikh Mustafa Fathi Saqr',d:['Today’s lesson','Tomorrow’s lesson','Next lesson','No lesson today'],S:['Share today’s lesson','Share this notice'],e:'Join the lesson directly'},
ur:{n:'ابھی براہِ راست',s:'شیخ مصطفیٰ صقر کا درس',a:'شیخ مصطفیٰ صقر کا درس شروع ہونے میں',k:'آپ کی سہولت کے لیے شامل ہونے کا لنک درس سے آدھا گھنٹہ پہلے یہیں ظاہر ہوگا',k2:'اکیڈمی کے تمام لنکس ہمیشہ صفحے کے نیچے موجود ہیں، جن میں «لیکچر روم» بھی ہے',f:'شیخ مصطفیٰ صقر کے درس میں آدھے گھنٹے سے بھی کم وقت باقی ہے',o:'شیخ مصطفیٰ صقر نے آج کے درس سے معذرت کی ہے',c:'آج کے درس کا نیا وقت',t:(a,b)=>`${a} سے ${b} تک، قاہرہ کے وقت کے مطابق`,am:'صبح',pm:'رات',g:'شامل ہوں',sh:'شاطبیہ اور درّہ کی شرح',ty:'طیبۃ النشر کی شرح',N:'شیخ مصطفیٰ فتحی صقر',d:['آج کا درس','کل کا درس','اگلا درس','آج درس نہیں ہوگا'],S:['آج کا درس شیئر کریں','یہ اطلاع شیئر کریں'],e:'درس میں براہِ راست شامل ہوں'},
fr:{n:'En direct',s:'Cours du Cheikh Mustafa Saqr',a:'Cours du Cheikh Mustafa Saqr dans',k:'Pour vous faciliter l’accès, le lien apparaît ici une demi-heure avant le cours',k2:'Tous les liens de l’Académie restent en bas de la page, dont la « Salle de cours »',f:'Moins d’une demi-heure avant le cours du Cheikh Mustafa Saqr',o:'Le Cheikh Mustafa Saqr s’excuse pour le cours d’aujourd’hui',c:'Nouvel horaire du cours d’aujourd’hui',t:(a,b)=>`de ${a} à ${b}, heure du Caire`,g:'Rejoindre',sh:'Explication d’ach-Chatibiyya et d’ad-Dourra',ty:'Explication de Tayyibat an-Nachr',N:'Cheikh Mustafa Fathi Saqr',d:['Le cours d’aujourd’hui','Le cours de demain','Prochain cours','Pas de cours aujourd’hui'],S:['Partager le cours du jour','Partager cet avis'],e:'Rejoindre directement le cours'},
id:{n:'Sedang siaran langsung',s:'Pelajaran Syekh Mustafa Saqr',a:'Pelajaran Syekh Mustafa Saqr dimulai dalam',k:'Untuk memudahkan Anda, tautan masuk muncul di sini setengah jam sebelum pelajaran',k2:'Semua tautan Akademi selalu ada di bagian bawah halaman, termasuk “Ruang kuliah”',f:'Kurang dari setengah jam lagi pelajaran Syekh Mustafa Saqr',o:'Syekh Mustafa Saqr berhalangan mengajar hari ini',c:'Waktu baru pelajaran hari ini',t:(a,b)=>`pukul ${a} sampai ${b} waktu Kairo`,g:'Masuk',sh:'Syarah asy-Syathibiyyah dan ad-Durrah',ty:'Syarah Thayyibatun Nasyr',N:'Syekh Mustafa Fathi Saqr',d:['Pelajaran hari ini','Pelajaran besok','Pelajaran berikutnya','Tidak ada pelajaran hari ini'],S:['Bagikan pelajaran hari ini','Bagikan pemberitahuan ini'],e:'Masuk langsung ke pelajaran'}};
const L=X[lg]||X.ar,p2=n=>String(n).padStart(2,'0');
const clk=m=>{m%=1440;const h=m/60|0,i=p2(m%60);const x=h<12?L.am:L.pm,v=`${h%12||12}:${i}`;return L.pm?lg==='ur'?x+' '+v:v+' '+x:`${p2(h)}:${i}`};
const DAYS=[/الأحد|الاحد/,/ال[اإ]ثنين/,/الثلاثاء/,/الأربعاء|الاربعاء/,/الخميس/,/الجمعة/,/السبت/],day=s=>DAYS.findIndex(r=>r.test(s));
const DEF=[{w:6,m:1260,x:'الشاطبية'},{w:1,m:1260,x:'الشاطبية'},{w:3,m:1260,x:'طيبة'}];
const FMT=new Intl.DateTimeFormat('en-u-ca-gregory-nu-latn',{timeZone:'Africa/Cairo',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',second:'numeric',hourCycle:'h23'});
function cairo(){const o={};FMT.formatToParts(new Date()).forEach(p=>o[p.type]=+p.value);return{w:new Date(Date.UTC(o.year,o.month-1,o.day)).getUTCDay(),s:o.hour*3600+o.minute*60+o.second,d:o.year*1e4+o.month*100+o.day}}
const num=d=>d?d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate():0;
// «9» و«٩ مساءً» و«9:30 م» و21:00 كلها مساء، والصباح لا بد أن يُكتب «ص» أو «صباحًا». و12 في النهاية منتصف الليل
function hour(s,end){s=acNum(s);const m=s.match(/(\d{1,2})(?:[:.](\d{1,2}))?/);if(!m)return null;let h=+m[1],i=+(m[2]||0);const am=/صباح|فجر|ص\s*$|am\s*$/i.test(s);
 if(h>24||i>59)return null;if(h===12){if(end&&!/ظهر/.test(s))h=24;else if(am)h=0}else if(h<12&&!am)h+=12;return h*60+i}
const rows=t=>acCSV(t).map(r=>[0,1,2,3,4,5].map(i=>(r[i]||'').trim()));
let mk='',mv=null;
function plan(d,w){const t=(acGet()||{}).t||'',v=localStorage.getItem(KEY)||'',k=d+'|'+t+'|'+v;if(k===mk)return mv;mk=k;
 const S=[];let off=null,row=null;
 try{rows(t).forEach(([k,dd,x,h,u])=>{if(!x)return;
  if(/جدول/.test(k)){const i=day(dd);if(i>=0)S.push({w:i,m:hour(h)??1260,x})}
  else if(/اعتذار/.test(k)){const a=num(acDate(dd)),e=num(acDate(u)),i=day(dd);if(a?d>=a&&d<=(e||a):(!e||d<=e)&&(i<0||i===w))off={note:x,news:1}}})}catch(e){}
 try{rows(v).forEach(r=>{if(num(acDate(r[1]))===d)row=r})}catch(e){}
 const b=(S.length?S:DEF).find(s=>s.w===w)||null;
 if(row&&/اعتذ/.test(row[2]))off={note:row[5]||(off?off.note:''),news:!!off};
 if(off)return mv={off,b};
 if(!row&&!b)return mv=null;
 const a=(row&&hour(row[3]))??(b?b.m:1260);let e=row?hour(row[4],1):null;if(e===null||e<=a)e=a+DUR;
 return mv={b,a,e,note:row?row[5]:'',chg:!!row&&(!b||a!==b.m)}}
const topic=p=>p.b?(/طيبة/.test(p.b.x)?L.ty:/شاطبية/.test(p.b.x)?L.sh:p.b.x):'';
// r رابط Meet نفسه: يفتح التطبيق من واتساب مباشرة، بلا صفحة وسيطة
window.khLesson=()=>{const mt=app.querySelector('.ac-mt'),rm=mt&&mt.getAttribute('href').match(/meet\.google\.com\/[\w-]+/),c=cairo(),z=Date.UTC(c.d/1e4|0,(c.d/100|0)%100-1,c.d%100,12);
 for(let i=0;i<15;i++){const q=new Date(z+i*864e5),p=plan(q.getUTCFullYear()*1e4+(q.getUTCMonth()+1)*100+q.getUTCDate(),q.getUTCDay());if(!p||(p.off&&i)||(!p.off&&!i&&c.s>=p.e*60))continue;
  const dt=q.toLocaleDateString({ar:'ar-EG-u-nu-latn',ur:'ur-PK-u-nu-latn',fr:'fr-FR',id:'id-ID'}[lg]||'en-GB',{timeZone:'UTC',weekday:'long',day:'numeric',month:'long',year:'numeric'});
  return p.off?{off:1,h:L.d[3],t:L.o,by:'',dt,tm:'',n:p.off.note}:{h:L.d[i>1?2:i],t:topic(p)||L.s,by:L.N,dt,tm:L.t(clk(p.a),clk(p.e)),n:p.note,e:L.e,r:rm?rm[0]:''}}
 return null};
function state(){const c=cairo(),p=plan(c.d,c.w);if(!p)return null;const tp=topic(p),J=(...z)=>z.filter(Boolean).join(' · ');
 if(p.off)return{k:'off',b:L.o,t:p.off.note||tp,news:p.off.news};
 const l=p.a*60-c.s,at=L.t(clk(p.a),clk(p.e));
 if(l<=0)return c.s<p.e*60?{k:'live',b:L.n,t:J(L.s,tp,p.note),go:1}:null;
 if(l<=SOON*60)return{k:'soon',hot:l<=HOT*60,b:l<=HOT*60?L.f:L.a,t:J(p.chg&&L.c,tp,at,p.note),x:l>DOOR*60?L.k:'',l,go:l<=DOOR*60};
 return p.chg?{k:'chg',b:L.c,t:J(L.s,at,p.note)}:null}
const CSS=`.onair{display:flex;align-items:center;gap:11px;margin:12px 0;padding:11px 14px;border-radius:16px;border:2px solid #f0cf86;color:#fff;text-decoration:none;text-align:start;background:linear-gradient(180deg,#1f6a4c,#124431);box-shadow:0 6px 18px rgba(20,50,35,.3)}
.onair.live{position:sticky;top:68px;z-index:30;background:linear-gradient(180deg,#b3202c,#8a1420);box-shadow:0 6px 18px rgba(120,15,25,.35)}
.onair.off{background:linear-gradient(180deg,#5d4a3c,#3f3027);box-shadow:0 6px 18px rgba(60,45,35,.3)}
.onair>i{flex:none;width:14px;height:14px;border-radius:50%;background:#fff;animation:onair 1.4s ease-out infinite}
.onair>span{flex:1;min-width:0;display:grid;gap:2px;line-height:1.5}.onair b{font-size:20px;line-height:1.45;color:#fff}.onair small{font-size:15px;line-height:1.6;color:#fff}html[lang=ur] .onair b,html[lang=ur] .onair small{line-height:2}
.onair>span>div{display:block;text-decoration:none;color:#ffe3a1;font:700 38px/1.2 system-ui,sans-serif;font-variant-numeric:tabular-nums;direction:ltr;text-align:center;letter-spacing:1px}
.onair.soon b,.onair.soon small{text-align:center}
.onair>em{flex:none;font-style:normal;font-weight:700;font-size:17px;line-height:1.5;padding:7px 16px;border-radius:999px;background:#fff6e0;color:#8a1420}.onair.soon>em{color:#124431}
.onair.hot{position:sticky;top:68px;z-index:30;padding:15px 14px;border-width:3px;background:linear-gradient(180deg,#b04a08,#7f3003);animation:onairh 1.6s ease-in-out infinite}.onair.hot{flex-wrap:wrap}.onair.hot>span{flex-basis:100%}.onair.hot>em{flex:1 0 100%;box-sizing:border-box;text-align:center;font-size:21px;padding:9px 16px}.onair .lk{margin-top:5px;padding-top:6px;border-top:1px solid #f0cf8680;color:#ffe3a1;font-weight:700}.onair.hot b{font-size:22px}.onair.hot>span>div{font-size:50px;color:#fff}.onair.hot>em{color:#7f3003}
@keyframes onairh{0%,100%{box-shadow:0 6px 18px rgba(120,50,5,.35)}50%{box-shadow:0 0 0 7px rgba(240,175,70,.55)}}
.onair:focus-visible{outline:3px solid #f0cf86;outline-offset:3px}
.onairs{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:46px;margin:-4px 0 12px;padding:5px 14px;border:1.5px solid #d3b272;border-radius:23px;background:#fffaf0;color:#6b1a2c;font:inherit;font-weight:700;font-size:17px;line-height:1.5;cursor:pointer}.onairs svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.onairs:focus-visible{outline:3px solid #d9ac45;outline-offset:2px}
#app[data-air=off] .acban.acap{display:none}
@keyframes onair{0%{box-shadow:0 0 0 0 rgba(255,255,255,.75)}100%{box-shadow:0 0 0 13px rgba(255,255,255,0)}}
@media(max-height:640px){.onair.hot{position:static}}
@media(prefers-reduced-motion:reduce){.onair>i,.onair.hot{animation:none}}`;
// الجدول يُقرأ عند الفتح، وعند الرجوع إلى الصفحة، وكل 3 دقائق وهي مفتوحة
let at=0;function pull(){if(D.hidden||Date.now()-at<6e4)return;at=Date.now();try{acFetch()}catch(e){}
 const c=new AbortController();setTimeout(()=>c.abort(),8000);
 fetch(URL_+'&t='+Date.now(),{signal:c.signal,cache:'no-store'}).then(r=>r.ok?r.text():Promise.reject()).then(t=>{if(/التاريخ/.test(t.slice(0,300))&&/الحالة/.test(t.slice(0,300))){localStorage.setItem(KEY,t);tick()}}).catch(()=>{})}
// العدّاد داخل shadow: تغيّره كل ثانية لا يوقظ مراقبي الصفحة
let sh=null;const left=l=>{const h=l/3600|0;return(h?h+':':'')+p2((l%3600)/60|0)+':'+p2(l%60)};
function tick(){const s=state(),old=app.querySelector('.onair'),bar=app.querySelector('.hbar'),mt=app.querySelector('.ac-mt');
 const air=s&&s.k==='off'&&s.news?'off':'';if((app.dataset.air||'')!==air)app.dataset.air=air;
 const sb=app.querySelector('.onairs');if(!s||!bar||(s.go&&!mt)){if(old)old.remove();if(sb)sb.remove();return}
 const id=[s.k,s.b,s.t,s.x,s.go?mt.getAttribute('href'):''].join('|');
 if(!old||old.dataset.id!==id){if(old)old.remove();if(sb)sb.remove();
  if(!D.getElementById('onaircss')){const c=D.createElement('style');c.id='onaircss';c.textContent=CSS;D.head.appendChild(c)}
  const a=D.createElement(s.go?'a':'div');a.className='onair '+s.k+(s.hot?' hot':'');a.dataset.id=id;if(s.go){a.href=mt.getAttribute('href');if(mt.target){a.target=mt.target;a.rel=mt.rel}}
  a.innerHTML=(s.k==='live'?'<i aria-hidden="true"></i>':'')+'<span><b></b>'+(s.k==='soon'?'<div role="timer"></div>':'')+(s.t?'<small></small>':'')+(s.x?'<small class="lk"></small><small class="lk2"></small>':'')+'</span>'+(s.go?'<em></em>':'');
  a.querySelector('b').textContent=s.b;if(s.t)a.querySelector('small').textContent=s.t;if(s.x){a.querySelector('.lk').textContent=s.x;a.querySelector('.lk2').textContent=L.k2}if(s.go)a.querySelector('em').textContent=L.g;
  sh=s.k==='soon'?a.querySelector('div').attachShadow({mode:'open'}):null;bar.insertAdjacentElement('afterend',a);
  if(window.khShare){const b=D.createElement('button');b.type='button';b.className='onairs';b.dataset.kh='a:mt';b.innerHTML=(window.khShareIcon||'')+'<span></span>';b.lastChild.textContent=L.S[s.k==='off'?1:0];a.insertAdjacentElement('afterend',b)}}
 if(sh&&s.k==='soon')sh.textContent=left(s.l)}
let q=0;new MutationObserver(()=>{if(!q)q=setTimeout(()=>{q=0;tick()},60)}).observe(app,{childList:true,subtree:true});
setInterval(()=>{if(!D.hidden)tick()},1000);setInterval(pull,18e4);D.addEventListener('visibilitychange',()=>{if(!D.hidden){tick();pull()}});tick();pull();
// رابط مباشر للشيخ: index.html#dars
const dars=()=>{if(location.hash!=='#dars'||!window.khShareLesson)return;history.replaceState(null,'',location.pathname+location.search);setTimeout(()=>khShareLesson(),1500)};addEventListener('hashchange',dars);dars();
})();
