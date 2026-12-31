# -*- coding: utf-8 -*-
"""شكل «المكتبة» في الرئيسية بعد أقسام الشيخ الـ17 (31 ديسمبر): تجربة شكلين قبل اختيار د. إسلام.
col: فكرة د. إسلام: المكتبة عمود طويل على اليمين فيه الأقسام واحدًا تحت الآخر، والمربعات (اقرأ، حفظ جديد، المراجعة، مصاحف الروايات...) أصغر بجانبه.
grid: البطاقة كما هي بعرض الصفحة، والأقسام ثلاثة في الصف بخط أصغر، والقسم الذي ليس فيه كتب بعدُ باهت.
الاختيار للتجربة: ?libv=col أو ?libv=grid في الرابط (يُحفظ على الجهاز في khadim-libv)، و?libv=0 يرجع للشكل الحالي. DEF هو الافتراضي لمن لم يختر.
python3 _build/books/libview_patch.py <الموقع>   (آمن لو اتكرر، في finish.sh بعد resume_patch)"""
import sys,re,json,os
S=sys.argv[1];DEF='grid'
# عدد الكتب المتاحة في كل قسم (كما في bkOk: ملف أو درايف أو متن في صفحة المتون)
BK=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'books.json'),encoding='utf-8'));NB={}
for b in BK:
    if b.get('url') or b.get('drive') or b.get('c') in('durrah','shatibiyyah','tayyibah','tuhfa','jazariyyah'):NB[b['s']]=NB.get(b['s'],0)+1
CSS='''<style id="khlibv">
html[data-libv=col] nav.hg{grid-template-columns:minmax(0,43fr) minmax(0,57fr)!important;grid-auto-flow:row dense;align-items:stretch}
html[data-libv=col] nav.hg>*{grid-column:2!important}
html[data-libv=col] nav.hg>.lib{grid-column:1!important;grid-row:1/span 12!important;align-self:stretch;display:flex!important;flex-direction:column;padding:0 7px 9px!important}
html[data-libv=col] nav.hg>:is(.a,.b,.c){aspect-ratio:auto!important;display:grid!important;grid-template-columns:30px minmax(0,1fr) auto;align-items:center;gap:0 8px;min-height:58px;padding:6px 10px!important;text-align:start}
html[data-libv=col] nav.hg>:is(.a,.b,.c) svg{width:28px;height:28px;grid-row:1/3}
html[data-libv=col] nav.hg>:is(.a,.b,.c) b{grid-column:2;font-size:16px!important}
html[data-libv=col] nav.hg>:is(.a,.b,.c) small{grid-column:2;font-size:12.5px!important}
html[data-libv=col] nav.hg>:is(.a,.b,.c) :is(.pr,.pt){grid-column:3;grid-row:1/3;align-self:center;margin:0!important}
html[data-libv=col] nav.hg>:is(.a,.b,.c) .pr{display:none}
html[data-libv=col] nav.hg>:is(.d,.e,.xc){padding:8px 10px!important;gap:0 8px}
html[data-libv=col] nav.hg>:is(.d,.e,.xc) b{font-size:16px!important}
html[data-libv=col] nav.hg>.tmc{padding:8px 10px!important;gap:0 8px}
html[data-libv=col] nav.hg>.tmc .tmr{padding:2px 8px;min-height:38px;font-size:13.5px}
html[data-libv=col] .lib .f{grid-template-columns:30px minmax(0,1fr)!important;gap:0 7px!important;padding:8px 2px 6px!important}
html[data-libv=col] .lib .f svg{width:28px!important;height:28px!important}
html[data-libv=col] .lib .f b{font-size:19px!important}
html[data-libv=col] .lib .f em{position:static!important;grid-column:1/-1;justify-self:start;margin:0 0 4px}
html[data-libv=col] nav.hg>:is(.d,.e,.xc) .pr{display:none!important}
html[data-libv=col] nav.hg>.tmc .tmrs{gap:5px}
html[data-libv=col] .lib .f :is(.pr,.pt){display:none!important}
html[data-libv=col] .lib .ls{flex:1;width:100%;display:flex!important;flex-direction:column;gap:5px}
html[data-libv=col] .lib .ls button{flex:1 0 auto;min-height:31px;height:auto!important;padding:3px 8px!important;font-size:13.5px!important;line-height:1.3;text-align:start;white-space:normal}
@media(min-width:760px){html[data-libv=col] nav.hg>.lib{grid-row:1/span 8!important}html[data-libv=col] .lib .ls button{font-size:15px!important}html[data-libv=col] nav.hg>:is(.a,.b,.c){min-height:70px}}
html[data-libv=grid] .lib .ls{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:6px!important}
html[data-libv=grid] .lib .ls button{min-height:44px;padding:2px 4px!important;font-size:13px!important;line-height:1.3}
html[data-libv] .lib .ls button.ls0{opacity:.5}
html[data-libv] .lib .ls button .lsn{position:static!important;inset:auto!important;box-shadow:none!important;border:0!important;display:inline-grid;place-items:center;min-width:18px;height:18px;margin-inline-start:5px;padding:0 4px;border-radius:9px;background:#fdf1d3;color:#5a2530;font:700 11.5px/1 sans-serif;font-style:normal;vertical-align:1px}
@media(min-width:760px){html[data-libv=grid] .lib .ls{grid-template-columns:repeat(6,minmax(0,1fr))!important}html[data-libv=grid] .lib .ls button{font-size:14px!important}}
</style>'''
JS='''<script id="khlibvj">(()=>{const K='khadim-libv',q=new URLSearchParams(location.search).get('libv');let v=null;try{if(q!==null){if(q==='0')localStorage.removeItem(K);else localStorage.setItem(K,q)}v=localStorage.getItem(K)}catch(e){}v=v||%r;if(!v)return;document.documentElement.dataset.libv=v;const NB=%s,m=()=>{document.querySelectorAll('.lib .ls button[data-ls]:not([data-n])').forEach(b=>{const n=NB[b.dataset.ls]||0;b.dataset.n=n;if(n)b.firstElementChild.insertAdjacentHTML('beforeend',`<em class="lsn">${/^(ar|ur)/.test(document.documentElement.lang)?String(n).replace(/\\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]):n}</em>`);else b.classList.add('ls0')})};new MutationObserver(m).observe(document.documentElement,{childList:true,subtree:true})})()</script>'''%(DEF,json.dumps(NB))
for f in('index.html','en.html','ur.html'):
    p=S+'/'+f;x=open(p,encoding='utf-8',newline='').read()
    x=re.sub(r'<style id="khlibv">.*?</style>','',x,flags=re.S);x=re.sub(r'<script id="khlibvj">.*?</script>','',x,flags=re.S)
    x=x.replace('</head>',CSS+JS+'</head>',1);open(p,'w',encoding='utf-8',newline='').write(x);print('libview',f)
