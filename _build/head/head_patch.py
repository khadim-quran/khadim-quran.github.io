# -*- coding: utf-8 -*-
"""رأس الصفحة الرئيسية: البسملة أول سطر في البرنامج وحدها، ثم الختم مع «خادم القرآن الكريم» وسطر الشيخ، ثم أزرار الضبط والمواقيت.
يشتغل بعد أي بناء (آمن لو اتكرر): python3 head_patch.py <site>"""
import sys,re
S=sys.argv[1]
CSS='''<style id="khhdcss">
#app .in>.basm.khb{display:flex;align-items:center;justify-content:center;gap:12px;margin:0 0 12px!important;padding-top:2px;font-size:clamp(21px,5.8vw,26px)!important;line-height:1.7;color:color-mix(in srgb,var(--gold,#b98a3c) 72%,var(--ink,#2b2320))}
#app .in>.basm.khb::before,#app .in>.basm.khb::after{content:"";flex:0 1 46px;height:1px;background:linear-gradient(90deg,transparent,var(--gold,#b98a3c))}
#app .in>.basm.khb::after{background:linear-gradient(270deg,transparent,var(--gold,#b98a3c))}
#app.one .head{margin:0 0 14px!important}
#app.one .head .cart.khc{display:flex!important;align-items:center;justify-content:center;gap:13px;width:auto;max-width:100%;margin:0 auto!important;padding:0!important;border:0!important;background:none!important;box-shadow:none!important;white-space:normal}
#app .khseal{flex:none;width:64px;height:64px;border-radius:50%;box-shadow:0 4px 12px -4px rgba(60,40,10,.55),0 0 0 1px color-mix(in srgb,var(--gold,#b98a3c) 60%,transparent)}
#app .khtt{text-align:start;min-width:0}
#app.one .head .cart.khc .khtt h1{margin:0!important;font-size:clamp(27px,7.6vw,36px)!important;line-height:1.3!important;white-space:nowrap}
#app.one .head .cart.khc .khtt .sub{margin:1px 0 0!important;font-size:clamp(13.5px,3.7vw,17px)!important;line-height:1.5!important;text-wrap:pretty}
#app.one .head .cart.khc .khtt .sub b{font-size:inherit!important;line-height:inherit!important}
#app .khrow{display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:12px}
#app.one .head .khrow .how{min-height:38px;margin:0;padding:1px 18px;font-size:15.5px}
#app .khrow .khfz{margin:0!important}
#app .in>.hbar.khh{margin-top:2px;padding-top:12px;border-top:1px solid color-mix(in srgb,var(--gold,#b98a3c) 40%,transparent)}
html[lang=ur] #app.one .head .cart.khc .khtt h1{line-height:1.9!important;font-size:clamp(26px,7vw,34px)!important}html[lang=ur] #app.one .head .cart.khc .khtt .sub{line-height:2.1!important;margin-top:4px!important}html[lang=ur] #app .acban span{line-height:2}
html[lang=en] #app.one .head .cart.khc .khtt h1,html[lang=fr] #app.one .head .cart.khc .khtt h1,html[lang=id] #app.one .head .cart.khc .khtt h1{white-space:normal;font-size:clamp(22px,6.2vw,32px)!important}
@media(min-width:700px){#app .khseal{width:80px;height:80px}#app.one .head .cart.khc{gap:18px}}
</style>'''
JS='''<script id="khhdjs">(()=>{const run=()=>{const inn=document.querySelector('#app.one .frame .in');if(!inn||inn.dataset.kh2)return;const hd=inn.querySelector(':scope>.head'),hb=inn.querySelector(':scope>.hbar'),bs=hd&&hd.querySelector('.basm'),ct=hd&&hd.querySelector('.cart'),h1=ct&&ct.querySelector('h1');if(!hd||!hb||!bs||!h1)return;inn.dataset.kh2=1;
bs.classList.add('khb');inn.prepend(bs);hd.after(hb);hb.classList.add('khh');ct.classList.add('khc');const i=new Image();i.src='seal-s.webp';i.alt='';i.width=i.height=80;i.className='khseal';i.decoding='async';const t=document.createElement('div');t.className='khtt';t.append(h1);const sb=hd.querySelector('.sub');if(sb)t.append(sb);ct.append(i,t);const hw=hd.querySelector('.how'),fz=hb.querySelector(':scope>.khfz');if(hw){const r=document.createElement('div');r.className='khrow';hw.before(r);r.append(hw);if(fz)r.append(fz)}};
const ban=()=>{const inn=document.querySelector('#app.one .frame .in[data-kh2]'),hb=inn&&inn.querySelector(':scope>.hbar');if(!hb)return;document.querySelectorAll('#app .acban').forEach(e=>{e.querySelectorAll('span').forEach(s=>{if(s.dir!=='auto')s.dir='auto'});if(e.parentElement!==inn||e.previousElementSibling!==hb&&!(e.previousElementSibling&&e.previousElementSibling.classList.contains('acban')))hb.after(e)})};
new MutationObserver(()=>{run();ban()}).observe(document.documentElement,{childList:true,subtree:true});run();ban()})();</script>'''
for f in ('index.html','en.html','ur.html'):
    p=S+'/'+f;x=open(p,encoding='utf-8',newline='').read()
    x=re.sub(r'<style id="khhdcss">.*?</style>','',x,flags=re.S);x=re.sub(r'<script id="khhdjs">.*?</script>','',x,flags=re.S)
    x=x.replace('</head>',CSS+'</head>',1);k=x.rindex('</body>');x=x[:k]+JS+x[k:]
    open(p,'w',encoding='utf-8',newline='').write(x);print('head',f)
