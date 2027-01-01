// «تقرير الأسبوع» في الإعدادات، لحساب المالك وحده (طلب د. إسلام 1 يناير 2027).
// المحتوى من weekly.json في جذر الموقع (يُحرَّر باليد أسبوعيًا). المالك يُعرف ببصمة SHA-256 لبريده، لا بالبريد نفسه، لأن الريبو عام.
(()=>{
const OWNER_SHA=/[?&]wkdemo/.test(location.search)?'7462108984f629db2ced1aeb2dc3e747e53a2e1c607059f72955ab864c724335':'9e19888e75dff2399f816f4f34f3a32797d401623df730eb0b854142eaf991a6';if(/[?&]wkdemo/.test(location.search))localStorage.setItem('khadim-acct',JSON.stringify({e:'demo@example.com'}));if(/[?&]wkother/.test(location.search))localStorage.setItem('khadim-acct',JSON.stringify({e:'someone.else@example.com'}));
const V=(document.currentScript&&document.currentScript.dataset.wv)||'';
const acct=()=>{try{return JSON.parse(localStorage.getItem('khadim-acct')||'null')}catch(e){return null}};
async function isOwner(){const a=acct();if(!a||!a.e)return false;
 try{const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(String(a.e).trim().toLowerCase()));
  return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')===OWNER_SHA}catch(e){return false}}
const esc=t=>String(t).replace(/[&<>"]/g,c=>'&#'+c.charCodeAt(0)+';');
const ymd=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const fmt=s=>{const [y,m,d]=s.split('-').map(Number);try{return new Date(y,m-1,d).toLocaleDateString('ar-EG',{day:'numeric',month:'long'})}catch(e){return s}};
const CSS=`<style id="wkcss">.wkr{margin:6px 0 4px;padding:10px 12px;border:1.5px solid #d3b272;border-radius:16px;background:color-mix(in srgb,#d3b272 10%,transparent);text-align:start}
.wkr h3{margin:0 0 4px!important}.wkr p{margin:2px 0;font-size:14px;opacity:.85}.wkr ul{margin:6px 0;padding-inline-start:18px;line-height:1.7}.wkr li{margin:2px 0}
.wkb{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}.wkb button{flex:1 1 auto;min-height:40px;padding:4px 14px;border-radius:20px;border:1.5px solid #d3b272;background:transparent;color:inherit;font:inherit;cursor:pointer}
.wkb .wks{flex:2 1 auto;background:#6b1a2c;border-color:#6b1a2c;color:#fff3dc}.wkm{min-height:1.2em;font-weight:700}</style>`;
let data=null;
async function load(fresh){const r=await fetch('weekly.json?v='+(fresh?Date.now():V||Date.now()),{cache:fresh?'no-store':'default'});if(!r.ok)throw 0;data=await r.json();return data}
function range(){const t=new Date(),f=new Date(t);f.setDate(t.getDate()-6);return [ymd(f),ymd(t)]}
function items(){const [f,t]=range();return ((data&&data.items)||[]).filter(x=>x&&x.d>=f&&x.d<=t&&x.t)}
function text(){const [f,t]=range();return 'تَقْرِيرُ خَادِمِ الْقُرْآنِ الْكَرِيم — آخِرُ ٧ أَيَّام (مِنْ '+fmt(f)+' إِلَى '+fmt(t)+')\n'+items().map(x=>'• '+x.t).join('\n')+'\nkhadimquran.com'}
function body(sec){const [f,t]=range(),L=items(),a=acct();
 sec.innerHTML=`<h3>تَقْرِيرُ الْأُسْبُوع</h3><p>الْحِسَاب: <bdi>${esc(a&&a.e||'')}</bdi></p><p>آخِرُ ٧ أَيَّام: مِنْ ${fmt(f)} إِلَى ${fmt(t)}</p>${L.length?`<ul>${L.map(x=>`<li>${esc(x.t)}</li>`).join('')}</ul>`:'<p>لَا جَدِيدَ هَذَا الْأُسْبُوع</p>'}<div class="wkb">${L.length?'<button type="button" class="wks">مُشَارَكَةُ تَقْرِيرِ الْأُسْبُوع</button>':''}<button type="button" class="wku">تَحْدِيث</button></div><p class="wkm" role="status"></p>`;
 const m=sec.querySelector('.wkm'),say=s=>{m.textContent=s;clearTimeout(say.t);say.t=setTimeout(()=>m.textContent='',2000)};
 const sh=sec.querySelector('.wks');if(sh)sh.onclick=async e=>{e.stopPropagation();const t=text();
  if(navigator.share){try{await navigator.share({text:t});return}catch(x){if(x&&x.name==='AbortError')return}}
  try{await navigator.clipboard.writeText(t);say('نُسِخ')}catch(x){say('تَعَذَّرَ النَّسْخ')}};
 sec.querySelector('.wku').onclick=e=>{e.stopPropagation();fill(sec,true)}}
async function fill(sec,fresh){try{await load(fresh);body(sec)}catch(e){sec.innerHTML='<h3>تَقْرِيرُ الْأُسْبُوع</h3><p>التَّقْرِيرُ غَيْرُ مُتَاحٍ الْآن</p>'}}
async function mount(box,after){if(box.querySelector('.wkr'))return;if(!await isOwner())return;if(!document.getElementById('wkcss'))document.head.insertAdjacentHTML('beforeend',CSS);
 const sec=document.createElement('section');sec.className='wkr';sec.setAttribute('aria-label','تَقْرِيرُ الْأُسْبُوع');
 if(after&&after.parentNode)after.after(sec);else box.append(sec);fill(sec,false)}
// شاشتا الإعدادات: «الضبط واللغة» في الرئيسية (.setp) بعد الألوان وبطاقة الترحيب وقبل «المزيد»، والقديمة (.qset) بعد الألوان
function seen(n){if(!(n instanceof Element))return;
 const p=n.matches('.setov')?n.querySelector('.setp'):null;if(p){const c=p.querySelector(':scope>.thm'),w=c&&c.nextElementSibling&&c.nextElementSibling.matches('label.setc')?c.nextElementSibling:c;mount(p,w)}
 const q=n.matches('.dlg')?n.querySelector('.qset'):null;if(q)mount(q,q.querySelector('.qthemes'))}
new MutationObserver(r=>r.forEach(x=>x.addedNodes.forEach(seen))).observe(document.body,{childList:true});
})();
