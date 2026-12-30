# -*- coding: utf-8 -*-
"""لا يظهر شكل قديم لحظة الفتح (29 ديسمبر 2026، طلب د. إسلام).
الصفحات تُرسم أولًا بشكلها الأساسي، ثم تُركّب عليها التعديلات، فكان القارئ يرى الشكل القديم ثم الجديد.
الآن تبقى الصفحة مخفية وعليها أيقونة البرنامج حتى يكتمل الشكل، ثم تظهر مرة واحدة. والمصحف يظهر ومعه صفحته مرسومة (أو بعد 2.5 ثانية لو النت بطيء). ولو تعطل شيء تظهر وحدها بعد 12 ثانية.
python3 _build/open/ready_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,re
S=sys.argv[1];A='<!--rdy0-->';Z='<!--rdy1-->'
H=A+('<style>html:not(.rdy) body{opacity:0!important}html:not(.rdy) *,html:not(.rdy) *::before,html:not(.rdy) *::after{transition:none!important}'
 'html:not(.rdy)::after{content:"";position:fixed;inset:0;margin:auto;width:84px;height:84px;border-radius:22px;background:url(apple-touch-icon.png) center/cover;box-shadow:0 8px 22px -8px #0007;animation:rdyp 1.6s ease-in-out infinite}'
 '@keyframes rdyp{50%{opacity:.6}}@media(prefers-reduced-motion:reduce){html:not(.rdy)::after{animation:none}}#khslow{position:fixed;inset:auto 0 9vh;z-index:9;padding:0 24px;text-align:center;font:700 19px/1.8 system-ui,sans-serif;color:#6a2a33}#khslow p{margin:0 auto 12px;max-width:420px;padding:10px 16px;border-radius:16px;background:#fffdf6}#khslow a{display:inline-block;padding:10px 24px;border-radius:26px;background:#1f6a4c;color:#fff;text-decoration:none}</style>'
 '<script>(()=>{const h=document.documentElement,g=()=>h.classList.add("rdy");addEventListener("DOMContentLoaded",()=>{const t=Date.now();let n=0,q=0;const f=()=>{const e=document.body.getElementsByTagName("*").length;q=e===n?q+1:0;n=e;const b=document.getElementById("book"),w=Date.now()-t,y=!b||b.querySelector(".page,div.rww")||w>(document.querySelector("script.rwx")?9000:2500);if(!y)q=0;y&&(q>=4||w>900&&!b)?g():requestAnimationFrame(f)};requestAnimationFrame(f)});let D=0;addEventListener("DOMContentLoaded",()=>{D=1});setTimeout(()=>{if(D)g();else addEventListener("DOMContentLoaded",()=>setTimeout(g,4000))},12000);const v=setInterval(()=>{const a=document.getElementById("app");if(h.classList.contains("rdy"))clearInterval(v);else if(performance.now()>2500&&a&&a.classList.contains("h2")&&a.innerText.length>150){clearInterval(v);g()}},250);'
 # النسخة الجديدة من sw.js تبقى منتظرة ما دام في القديمة تحميل معلّق، فنوقف التحميل لتستلم، ثم نفتح النسخة المحفوظة
 'const W=navigator.serviceWorker,L=()=>!h.classList.contains("rdy")&&!D;let nc=0,rg=null;if(W){W.addEventListener("controllerchange",()=>{nc=1});W.register("sw.js").then(r=>{rg=r;return r.update()}).catch(()=>{});'
 'const k=setInterval(async()=>{if(!L())return clearInterval(k);if(performance.now()<5000||!nc&&!(rg&&rg.waiting))return;clearInterval(k);try{if(Date.now()-(+sessionStorage.getItem("khadim-heal")||0)<12e4||!await caches.match(location.pathname,{ignoreSearch:true})||!L())return;sessionStorage.setItem("khadim-heal",Date.now());const go=()=>location.reload();if(nc)go();else{W.addEventListener("controllerchange",go,{once:true});setTimeout(go,2500);window.stop()}}catch(e){}},500)}'
 'setTimeout(()=>{if(!L())return;const d=document.createElement("div");d.id="khslow";d.setAttribute("role","status");d.innerHTML=\'@MSG@\';h.appendChild(d);const i=setInterval(()=>{if(h.classList.contains("rdy")){clearInterval(i);d.remove()}},200)},7000)})()</script>')+Z
MS={'ar':'<p>النِّتُّ بَطِيءٌ الْآن، وَالْبَرْنَامَجُ مَا زَالَ يَنْزِل. اتْرُكِ الصَّفْحَةَ مَفْتُوحَة.</p><a href="https://meet.google.com/prp-rfxo-fnh">غُرْفَةُ الْمُحَاضَرَات</a>','en':'<p>The connection is slow and the app is still downloading. Please keep this page open.</p>','ur':'<p>انٹرنیٹ سست ہے اور پروگرام ابھی ڈاؤن لوڈ ہو رہا ہے۔ یہ صفحہ کھلا رکھیں۔</p>'}
for b in('index','en','ur','mushaf','mushaf-en','mushaf-ur','riwayat','riwayat-en','riwayat-ur'):
    p=f'{S}/{b}.html';t=open(p,encoding='utf-8',newline='').read()
    t=re.sub(re.escape(A)+'.*?'+re.escape(Z),'',t,flags=re.S)
    m=re.search(r'<meta charset="utf-8">',t);assert m,p
    open(p,'w',encoding='utf-8',newline='').write(t[:m.end()]+H.replace('@MSG@',MS['en' if b.endswith('en') else 'ur' if b.endswith('ur') else 'ar'])+t[m.end():]);print('ready ok',b)
