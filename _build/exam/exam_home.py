# -*- coding: utf-8 -*-
"""إعلان «اختبار الشيخ بدأ» في الرئيسية العربية، وزر «اختبر» في أخبار الأكاديمية.
الاختبار المفتوح (st=open) يظهر من يوم تاريخه d ولمدة يومين (أو حتى to لو مكتوب)، ولا يظهر لمن أدّاه.
المصدر: exams/list.json، ثم ما نشره الشيخ على الخادم (exams/config.json). آمن لو اتكرر: python3 exam_home.py <site>"""
import sys,re
S=sys.argv[1]
JS=r'''/*exh0*/{const EXK='khadim-exams-home',dk=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const exNow=()=>{let L=[];try{L=JSON.parse(localStorage.getItem(EXK)||'[]')}catch(e){}let R=[];try{R=JSON.parse(localStorage.getItem('khadim-exams')||'[]').map(r=>r.ex)}catch(e){}const t=dk(new Date());return L.find(x=>x&&x.st==='open'&&x.d&&!R.includes(x.id)&&x.d<=t&&t<=(x.to||dk(new Date(new Date(x.d+'T12:00').getTime()+864e5))))};
const exEsc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),exGo=x=>'exam.html#e='+encodeURIComponent(x.id);
const _ab=acBanner;acBanner=function(){_ab();app.querySelector('.acban.acex')?.remove();const x=exNow();if(!x)return;const b=document.createElement('button');b.type='button';b.className='acban acex';b.innerHTML=`<b>اختبار الشيخ بدأ</b><span>«${exEsc(x.t)}». ادخل واختبر الآن</span>`;b.onclick=()=>{location.href=exGo(x)};const bar=app.querySelector('.hbar');(bar||app.firstChild).insertAdjacentElement(bar?'afterend':'beforebegin',b)};
const _ar=acRender;acRender=function(){_ar();const s=app.querySelector('.acad');if(!s)return;s.querySelector('.acexgo')?.remove();const x=exNow();if(!x)return;const a=document.createElement('a');a.className='acexgo';a.href=exGo(x);a.innerHTML=`<b>اختبر</b><span>${exEsc(x.t)}</span>`;s.prepend(a)};
const exLoad=async()=>{const j=(u,o)=>fetch(u,o).then(r=>r.ok?r.json():null).catch(()=>null),c=await j('exams/config.json',{cache:'no-cache'});let L=(await j('exams/list.json',{cache:'no-cache'}))||[];
 if(c&&c.api){const r=await j(c.api,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({a:'list'})});if(r&&Array.isArray(r.L))for(const x of r.L){const i=L.findIndex(y=>y.id===x.id);i<0?L.push(x):L[i]=x}}
 L=L.map(x=>({id:x.id,t:x.t,st:x.st,d:x.d,to:x.to}));const o=localStorage.getItem(EXK),n=JSON.stringify(L);if(o!==n){localStorage.setItem(EXK,n);if(app.querySelector('.acad'))acRender();else acBanner()}};
exLoad()}/*exh1*/
'''
CSS='<style id="khexh">#app .acban.acex{border-color:#c49a45;background:linear-gradient(180deg,#f8e7bd,var(--card,#fffdf7))}#app .acban.acex b{background:linear-gradient(180deg,#7c3340,#561f29);color:#fdf1d3}#app .acad .acexgo{display:flex;align-items:center;gap:12px;margin:0 0 12px;padding:10px 14px;border:1.5px solid #c49a45;border-radius:16px;background:linear-gradient(180deg,#f8e7bd,#fffdf6);color:#561f29;text-decoration:none}#app .acad .acexgo b{flex:none;padding:4px 16px;border-radius:999px;background:linear-gradient(180deg,#7c3340,#561f29);color:#fdf1d3}#app .acad .acexgo span{min-width:0;font-weight:700}</style>'
p=S+'/index.html';x=open(p,encoding='utf-8',newline='').read()
x=re.sub(r'/\*exh0\*/.*?/\*exh1\*/\n?','',x,flags=re.S);x=re.sub(r'<style id="khexh">.*?</style>','',x,flags=re.S)
a='acFetch();\n';assert x.count(a)==1,x.count(a)
x=x.replace(a,a+JS,1).replace('</head>',CSS+'</head>',1)
open(p,'w',encoding='utf-8',newline='').write(x);print('exam home banner ok')
