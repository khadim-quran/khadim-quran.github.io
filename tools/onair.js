// «الآن بث مباشر»: شريط بارز أعلى الرئيسية وقت درس الشيخ فقط، بتوقيت القاهرة (الصيفي والشتوي وحدهما).
// الأيام والساعة والدرس من جدول الأكاديمية نفسه (صفوف «جدول»)، وإن تعذّر فالسبت والاثنين والأربعاء 9 مساءً. المدة DUR دقيقة.
// يوم «الاعتذار» لا يظهر. والرابط من زر «غرفة المحاضرات» في الصفحة، فلا يُكتب هنا.
(()=>{
const D=document,app=D.getElementById('app');if(!app)return;
const DUR=60,lg=(D.documentElement.lang||'ar').slice(0,2);
const X={
ar:{n:'الآن بث مباشر',s:'درس الشيخ مصطفى صقر',g:'ادخل',sh:'شرح الشاطبية والدُّرَّة',ty:'شرح طيبة النشر'},
en:{n:'Live now',s:'Sheikh Mustafa Saqr’s lesson',g:'Join',sh:'Explanation of al-Shatibiyyah and al-Durrah',ty:'Explanation of Tayyibat al-Nashr'},
ur:{n:'ابھی براہِ راست',s:'شیخ مصطفیٰ صقر کا درس',g:'شامل ہوں',sh:'شاطبیہ اور درّہ کی شرح',ty:'طیبۃ النشر کی شرح'},
fr:{n:'En direct',s:'Cours du Cheikh Mustafa Saqr',g:'Rejoindre',sh:'Explication d’ach-Chatibiyya et d’ad-Dourra',ty:'Explication de Tayyibat an-Nachr'},
id:{n:'Sedang siaran langsung',s:'Pelajaran Syekh Mustafa Saqr',g:'Masuk',sh:'Syarah asy-Syathibiyyah dan ad-Durrah',ty:'Syarah Thayyibatun Nasyr'}};
const L=X[lg]||X.ar;
const DAYS=[/الأحد|الاحد/,/ال[اإ]ثنين/,/الثلاثاء/,/الأربعاء|الاربعاء/,/الخميس/,/الجمعة/,/السبت/];
const DEF=[{w:6,m:1260,x:'الشاطبية'},{w:1,m:1260,x:'الشاطبية'},{w:3,m:1260,x:'طيبة'}];
const FMT=new Intl.DateTimeFormat('en-u-ca-gregory-nu-latn',{timeZone:'Africa/Cairo',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',hourCycle:'h23'});
function cairo(){const o={};FMT.formatToParts(new Date()).forEach(p=>o[p.type]=+p.value);return{w:new Date(Date.UTC(o.year,o.month-1,o.day)).getUTCDay(),m:o.hour*60+o.minute,d:o.year*1e4+o.month*100+o.day}}
const num=d=>d?d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate():0,day=s=>DAYS.findIndex(r=>r.test(s));
function hour(s){s=acNum(s);const m=s.match(/(\d{1,2})(?:[:.](\d{2}))?/);if(!m)return 1260;let h=+m[1];if(h<12&&!/صباح|ص$|am/i.test(s))h+=12;return h*60+ +(m[2]||0)}
function now(){const c=cairo();let S=[],off=false;
 try{const t=(acGet()||{}).t;if(t)acCSV(t).forEach(r=>{const[k,d,x,h,u]=[0,1,2,3,4].map(i=>(r[i]||'').trim());if(!x)return;
  if(/جدول/.test(k)){const w=day(d);if(w>=0)S.push({w,m:hour(h),x})}
  else if(/اعتذار/.test(k)){const a=num(acDate(d)),e=num(acDate(u)),w=day(d);if(a?c.d>=a&&c.d<=(e||a):(!e||c.d<=e)&&(w<0||w===c.w))off=true}})}catch(e){S=[]}
 if(!S.length)S=DEF;
 return off?null:S.find(s=>s.w===c.w&&c.m>=s.m&&c.m<s.m+DUR)||null}
const CSS=`.onair{position:sticky;top:68px;z-index:30;display:flex;align-items:center;gap:11px;margin:12px 0;padding:10px 13px;border-radius:16px;border:2px solid #f0cf86;background:linear-gradient(180deg,#b3202c,#8a1420);color:#fff;text-decoration:none;text-align:start;box-shadow:0 6px 18px rgba(120,15,25,.35)}
.onair>i{flex:none;width:14px;height:14px;border-radius:50%;background:#fff;animation:onair 1.4s ease-out infinite}
.onair>span{flex:1;min-width:0;display:grid;gap:2px;line-height:1.5}.onair b{font-size:21px;line-height:1.4;color:#fff}.onair small{font-size:15px;color:#fff}
.onair>em{flex:none;font-style:normal;font-weight:700;font-size:17px;line-height:1.5;padding:7px 16px;border-radius:999px;background:#fff6e0;color:#8a1420}
.onair:focus-visible{outline:3px solid #f0cf86;outline-offset:3px}
@keyframes onair{0%{box-shadow:0 0 0 0 rgba(255,255,255,.75)}100%{box-shadow:0 0 0 13px rgba(255,255,255,0)}}
@media(prefers-reduced-motion:reduce){.onair>i{animation:none}}`;
let was=false;
function tick(){const s=now(),old=app.querySelector('.onair'),bar=app.querySelector('.hbar'),mt=app.querySelector('.ac-mt');
 if(s&&!was){was=true;try{acFetch()}catch(e){}}if(!s)was=false;      // صفحة مفتوحة من قبل: يُقرأ الجدول من جديد، فقد يكون فيه اعتذار
 if(!s||!bar||!mt){if(old)old.remove();return}
 const x=/طيبة/.test(s.x)?L.ty:/شاطبية/.test(s.x)?L.sh:s.x;
 if(old&&old.dataset.x===x&&old.href===mt.href)return;if(old)old.remove();
 if(!D.getElementById('onaircss')){const c=D.createElement('style');c.id='onaircss';c.textContent=CSS;D.head.appendChild(c)}
 const a=D.createElement('a');a.className='onair';a.href=mt.href;a.target='_blank';a.rel='noopener noreferrer';a.dataset.x=x;
 a.innerHTML='<i aria-hidden="true"></i><span><b></b><small></small></span><em></em>';
 a.querySelector('b').textContent=L.n;a.querySelector('small').textContent=L.s+(lg==='ar'||lg==='ur'?'، ':', ')+x;a.querySelector('em').textContent=L.g;
 bar.insertAdjacentElement('afterend',a)}
let q=0;const soon=()=>{if(q)return;q=setTimeout(()=>{q=0;tick()},60)};
new MutationObserver(soon).observe(app,{childList:true,subtree:true});
setInterval(tick,20000);D.addEventListener('visibilitychange',()=>{if(!D.hidden)tick()});tick();
})();
