# -*- coding: utf-8 -*-
"""لا يظهر شكل قديم لحظة الفتح (29 ديسمبر 2026، طلب د. إسلام).
الصفحات تُرسم أولًا بشكلها الأساسي، ثم تُركّب عليها التعديلات، فكان القارئ يرى الشكل القديم ثم الجديد.
الآن تبقى الصفحة مخفية وعليها أيقونة البرنامج حتى يكتمل الشكل، ثم تظهر مرة واحدة. والمصحف يظهر ومعه صفحته مرسومة (أو بعد 2.5 ثانية لو النت بطيء). ولو تعطل شيء تظهر وحدها بعد 12 ثانية.
python3 _build/open/ready_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,re
S=sys.argv[1];A='<!--rdy0-->';Z='<!--rdy1-->'
H=A+('<style>html:not(.rdy) body{opacity:0!important}html:not(.rdy) *,html:not(.rdy) *::before,html:not(.rdy) *::after{transition:none!important}'
 'html:not(.rdy)::after{content:"";position:fixed;inset:0;margin:auto;width:84px;height:84px;border-radius:22px;background:url(apple-touch-icon.png) center/cover;box-shadow:0 8px 22px -8px #0007;animation:rdyp 1.6s ease-in-out infinite}'
 '@keyframes rdyp{50%{opacity:.6}}@media(prefers-reduced-motion:reduce){html:not(.rdy)::after{animation:none}}</style>'
 '<script>(()=>{const h=document.documentElement,g=()=>h.classList.add("rdy");addEventListener("DOMContentLoaded",()=>{const t=Date.now();let n=0,q=0;const f=()=>{const e=document.body.getElementsByTagName("*").length;q=e===n?q+1:0;n=e;const b=document.getElementById("book"),w=Date.now()-t,y=!b||b.querySelector(".page,div.rww")||w>(document.querySelector("script.rwx")?9000:2500);if(!y)q=0;y&&(q>=4||w>900&&!b)?g():requestAnimationFrame(f)};requestAnimationFrame(f)});setTimeout(g,12000);const v=setInterval(()=>{const a=document.getElementById("app");if(h.classList.contains("rdy"))clearInterval(v);else if(performance.now()>2500&&a&&a.classList.contains("h2")&&a.innerText.length>150){clearInterval(v);g()}},250)})()</script>')+Z
for b in('index','en','ur','mushaf','mushaf-en','mushaf-ur','riwayat','riwayat-en','riwayat-ur'):
    p=f'{S}/{b}.html';t=open(p,encoding='utf-8',newline='').read()
    t=re.sub(re.escape(A)+'.*?'+re.escape(Z),'',t,flags=re.S)
    m=re.search(r'<meta charset="utf-8">',t);assert m,p
    open(p,'w',encoding='utf-8',newline='').write(t[:m.end()]+H+t[m.end():]);print('ready ok',b)
