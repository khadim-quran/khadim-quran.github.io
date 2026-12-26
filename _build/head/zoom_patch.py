# -*- coding: utf-8 -*-
"""حجم الخط في الواجهة الرئيسية: يكبّر الأيقونات وحدها (‎.hxw‎ من «اقرأ واحفظ وراجع» إلى «الكتب»)، والترويسة وما سواها ثابت (طلب د. إسلام، 25 ديسمبر 2026).
الصفحات الداخلية تكبر كلها كما هي.   python3 _build/head/zoom_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,re
S=sys.argv[1]
A="document.documentElement.style.setProperty('--fz',(b*l).toFixed(3));";B="document.documentElement.style.setProperty('--fzb',b);document.documentElement.style.setProperty('--fzl',l);"
CSS='''<style id="khzoom">#app.hx{zoom:var(--fzb,1)}#app.hx .hxw{zoom:var(--fzl,1)}
#app.hx .hbar.khh>.basm.khb{font-size:15px!important;line-height:1.4;margin:2px 0 0!important}
html.fzbig .hxd{gap:7px}html.fzbig .hxd a{min-width:0}
.hxw .hxv .hrc{display:flex!important;flex-wrap:wrap;gap:8px}.hxw .hxv .hrc>*{flex:1 1 auto!important;min-width:0;width:auto!important;white-space:nowrap;padding-inline:10px!important;text-align:center;justify-content:center}.hxw .hxv.hxb .hrc>*{white-space:normal}.hxp .ch a{white-space:normal!important;font-size:clamp(15px,4.4vw,19px)!important}
html.fzbig .hxw .hrm svg{flex:none;max-width:52px;max-height:52px}</style><script id="khfit">/* الكلام لا يخرج من مربعه مهما كان حجم الخط أو عرض الشاشة: يصغر حتى يدخل */
(()=>{const L='.hg b,.hg small,.hxd b,.hxd small,.hxp .ch a,.hxw .hrc>*,.hxw .hrm b,.hxw .hrm small,.hxr b,.hxr small,.hxc b,.rs1,.setp button',app=document.getElementById('app');if(!app)return;let t=0;
const one=e=>{const B=e.closest('a,button')||e.parentElement;if(!B||!B.offsetWidth)return;const c=getComputedStyle(B),r=document.createRange(),nw=/^(B|STRONG)$/.test(e.tagName)&&!!e.closest('.hrm,.hxd,.hg');e.style.removeProperty('font-size');if(nw)e.style.whiteSpace='nowrap';r.selectNodeContents(e);
 for(let k=0;k<6;k++){const b=B.getBoundingClientRect(),z=b.width/B.offsetWidth||1,p=Math.max(5,Math.min(parseFloat(c.paddingLeft)||0,parseFloat(c.paddingRight)||0))*z,p0=e===B?null:e.parentElement.getBoundingClientRect(),l=Math.max(b.left+p,p0?p0.left:-1e9),h=Math.min(b.right-p,p0?p0.right:1e9),w=r.getBoundingClientRect(),o=Math.max(l-w.left,w.right-h);if(o<=1)break;const f=parseFloat(getComputedStyle(e).fontSize),n=Math.max(11,Math.min(f-.5,f*(h-l)/w.width));if(n>=f)break;e.style.setProperty('font-size',n.toFixed(1)+'px','important')}};
const run=()=>{t=0;document.querySelectorAll(L).forEach(e=>{if(e.offsetWidth)one(e)});
 /* الأزرار المتجاورة بحجم خط واحد */document.querySelectorAll('.hg,.hxd,.hxp .ch,.hxw .hxv .hrc').forEach(g=>['b','small',':scope>*'].forEach(s=>{const E=[...g.querySelectorAll(s)].filter(e=>e.offsetWidth);if(E.length<2)return;const m=Math.min(...E.map(e=>parseFloat(getComputedStyle(e).fontSize)));if(E.some(e=>e.style.fontSize))E.forEach(e=>e.style.setProperty('font-size',m+'px','important'))}))};
const go=()=>{clearTimeout(t);t=setTimeout(run,60)};new MutationObserver(go).observe(document.body,{childList:true,subtree:true});new MutationObserver(go).observe(document.documentElement,{attributes:true,attributeFilter:['class','style','lang']});addEventListener('resize',go);document.fonts&&document.fonts.ready.then(go);document.fonts&&document.fonts.addEventListener&&document.fonts.addEventListener('loadingdone',go);window.khFit=go;go()})()</script>'''
for f in('index','en','ur'):
    p=f'{S}/{f}.html';t=open(p,encoding='utf-8',newline='').read()
    t=re.sub(r'<script id="khfit">.*?</script>','',re.sub(r'<style id="khzoom">.*?</style>','',t,flags=re.S),flags=re.S).replace(B,'')
    assert t.count(A)==1,(f,t.count(A));t=t.replace(A,A+B)
    n=t.count('html.fzbig body .tools{');t=t.replace('html.fzbig body .tools{','html.fzbig body #app:not(.hx) .tools{').replace('html.fzbig body .thm{','html.fzbig body #app:not(.hx) .thm{').replace('html.fzbig body .act{','html.fzbig body #app:not(.hx) .act{')
    k=t.rindex('</body>');t=t[:k]+CSS+t[k:]
    open(p,'w',encoding='utf-8',newline='').write(t);print('zoom ok',f)
