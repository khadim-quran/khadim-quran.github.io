// أشكال الصفحة الأصلية: ألوان الطبعة وعناوين سورها، وإطار كتاب المتن. الصور يرسمها _build/looks/gen.js، والشرح في looks_patch.py
const LKS={kt:{pg:'#efe8d8',f:1},none:{pg:'#efe8d8'},m21:{pg:'#fdfef6',h:1},m40:{pg:'#fdfef4',h:1},m05:{pg:'#fefff6',h:1},shm:{pg:'#fffef6',h:1,i:'sh'}},LKH=()=>LKS[paper],LKF=k=>!window.LKM||!LKS[k]||!LKS[k].h;
{const L=(document.documentElement.lang||'ar').slice(0,2),N={ar:['الكتاب الأصلي','بلا إطار','المدينة 1421','المدينة 1440','المدينة 1405','الشمرلي'],en:['Printed book','No frame','Madinah 1421','Madinah 1440','Madinah 1405','Al-Shamarly'],ur:['اصل کتاب','بغیر حاشیہ','مدینہ 1421','مدینہ 1440','مدینہ 1405','الشمرلی'],fr:['Livre imprimé','Sans cadre','Médine 1421','Médine 1440','Médine 1405','Al-Shamarly'],id:['Buku cetak','Tanpa bingkai','Madinah 1421','Madinah 1440','Madinah 1405','Asy-Syamarli']}[L]||[];
Object.keys(LKS).forEach((k,i)=>{const l=LKS[k],h=`tools/looks/${l.h?l.i||k:'kt'}-h.webp`;IMG[k]=[l.f?'tools/looks/kt.webp':'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7',h];ST[k]=l.f?{s:[60,60,60,60],W:1240,o:0}:{s:[9,9,9,9],W:1000,o:0};PNM[k]=N[i]||k})}
window.LKH=LKH;
const LKT=k=>{const l=LKS[k];return l?`<span style="background:${l.pg}">${l.f?`<img src="${IMG[k][0]}" alt="">`:l.h?`<img src="${IMG[k][1]}" alt="" style="height:auto;margin:14px 0 0">`:''}</span>`:`<span style="background:${k==='night'?'#141a17':'#fff'}"><img src="${IMG[k][0]}" alt=""></span>`};
document.head.insertAdjacentHTML('beforeend',`<style id="lks">
:root[data-p=kt],:root[data-p=none]{--bg:#d9cfbb;--pg:#efe8d8;--pn:#e6dac2;--ink:#17130f;--fr:#a5352d;--fa:#f2e6d2;--fb:#1f2138;--fc:#f6efe0;--fd:#1f2138;--fe:#a5352d;--mut:#6a5846;--ui:#fbf6ea;--ln:#d8c9a8}
:root[data-p=m21]{--bg:#e4ebe7;--pg:#fdfef6;--pn:#dff0ea;--ink:#0a0c0b;--fr:#2f7f70;--fa:#d9ebe4;--fb:#2f7f70;--fc:#fff;--fd:#245f54;--fe:#2f7f70;--mut:#47604f;--ui:#fbfdf9;--ln:#cfdfd8}
:root[data-p=m40]{--bg:#e2e9ee;--pg:#fdfef4;--pn:#e4f3fb;--ink:#0a0c0b;--fr:#25aee0;--fa:#dff2fb;--fb:#1c7fa8;--fc:#fff;--fd:#8e3568;--fe:#c2548e;--mut:#47606a;--ui:#fbfdfe;--ln:#cddde6}
:root[data-p=m05]{--bg:#e6e6e2;--pg:#fefff6;--pn:#fefff6;--ink:#0a0a0a;--fr:#141414;--fa:#ddd;--fb:#141414;--fc:#fff;--fd:#141414;--fe:#141414;--mut:#55554f;--ui:#fdfdfa;--ln:#d8d8d0}
:root[data-p=shm]{--bg:#ece4d8;--pg:#fffef6;--pn:#fffef6;--ink:#0c0b0a;--fr:#c4662c;--fa:#fbd9b0;--fb:#c4662c;--fc:#fff8ec;--fd:#17130f;--fe:#c4662c;--mut:#6d5a3a;--ui:#fffcf5;--ln:#ead6bb}
@font-face{font-family:BS1;src:url(tools/looks/bs1.woff2)}[data-p=m05] .bs>i{font-family:BS1;font-style:normal}
[data-p=kt] .page>.ct:not(.m2n){background:var(--pg);padding:.12em .6em;border-radius:.5em}
[data-p=shm] .sh{color:#8a4119}
[data-p=m40] .an{background-image:radial-gradient(closest-side,transparent 52%,#fdfef400 60%),radial-gradient(closest-side,var(--pn) 78%,transparent 82%)}
:root:is([data-p=m21],[data-p=m40],[data-p=m05],[data-p=shm],[data-p=none]) body:not(.nofr) .slot.r .page{box-shadow:2px 0 0 #fff,3px 0 0 #b9b4a8,5px 0 0 #fff,6px 0 0 #b9b4a8,8px 0 0 #fff,9px 0 0 #8f8a80,0 5px 22px -10px #0007}
:root:is([data-p=m21],[data-p=m40],[data-p=m05],[data-p=shm],[data-p=none]) body:not(.nofr) .slot.l .page{box-shadow:-2px 0 0 #fff,-3px 0 0 #b9b4a8,-5px 0 0 #fff,-6px 0 0 #b9b4a8,-8px 0 0 #fff,-9px 0 0 #8f8a80,0 5px 22px -10px #0007}
.pp button img{max-width:100%}.pp [data-pp=kt],.pp [data-pp=none]{order:-1}
</style>`);
