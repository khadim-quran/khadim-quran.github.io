# -*- coding: utf-8 -*-
"""رأس الصفحة الرئيسية وأدوات البرنامج (قرار د. إسلام 25 ديسمبر مساءً):
- شريط علوي رفيع: اسم المشترك وصورته في ركن، وأيقونات صغيرة (التثبيت، المزيد، الإشعارات) في الركن التاني.
- الترس (الضبط) ثابت في نفس الركن فوق في كل شاشات البرنامج، مايتحركش مع النزول.
- البسملة أول سطر في الصفحة نفسها، ثم «خادم القرآن الكريم» في النص بخط البرنامج وتحته سطر الشيخ، ثم «كيف أبدأ؟».
- المواقيت ورمضان والزيارات في صف واحد.
- مفيش زرار تكبير وتصغير: حجم الخط من الترس بس، والافتراضي «كبير» (1.12) لمن لم يختر.
يشتغل بعد أي بناء (آمن لو اتكرر): python3 head_patch.py <site>"""
import sys,re,os,glob
S=sys.argv[1]
CSS='''<style id="khhdcss">
#app.one>.frame{margin-top:0!important}#app.one>.frame>.in{padding-top:6px!important}
#app .in>.hbar.khh{display:flex!important;flex-wrap:wrap!important;align-items:center;justify-content:space-between;gap:6px;margin:0 0 10px!important;padding:0!important;border:0!important}
#app .hbar.khh>.wgb{order:1;flex:1 1 0;width:auto;min-width:0;margin:0;justify-content:flex-start}
#app .hbar.khh>.wgb button{min-height:40px;max-width:100%;padding:1px 4px;padding-inline-end:12px;gap:5px;font-size:15px;overflow:hidden}
#app .hbar.khh>.wgb span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#app .hbar.khh>.wgb img{height:32px}
#app .hbar.khh>.wgb small{display:none}
#app .wgb .wge2{display:none!important}
#app .khhi{font-style:normal}@media(max-width:400px){#app .khhi{display:none}}
#app .hbar.khh>.setrow{order:2;flex:0 0 auto!important;display:flex!important;flex-wrap:nowrap;gap:5px;width:auto!important;margin:0!important;margin-inline-end:44px!important;justify-content:flex-end}
#app .hbar.khh>.setrow .setb{flex:none!important;width:40px;height:40px;min-height:0!important;padding:0!important;border-radius:50%!important;justify-content:center;gap:0}
#app .hbar.khh>.setrow .setb>span{display:none}
#app .hbar.khh>.setrow .setb svg{width:21px;height:21px}
#app .hbar.khh>.setrow.op{flex:1 1 100%!important;flex-wrap:wrap;justify-content:center;margin-inline-end:0!important}
#app .hbar.khh>.setrow.op .setb:not(:first-child):not(.ntb):not(.hxm){width:auto;padding:0 14px!important;border-radius:21px!important;gap:6px}
#app .hbar.khh>.setrow.op .setb:not(:first-child):not(.ntb):not(.hxm)>span{display:inline}
#app .hbar.khh>.basm{order:3;flex:1 1 100%}
#app .hbar.khh>.head{order:4;flex:1 1 100%}
#app .hbar.khh .lvb{display:contents!important}
#app .hbar.khh .lvb button{order:5;flex:1 1 0!important;min-width:0!important;max-width:none!important;min-height:44px!important;margin:0!important;padding:3px 8px!important;border-radius:16px!important;font-size:clamp(13px,3.6vw,16px)!important;line-height:1.3!important;text-wrap:balance}
#app .hbar.khh>.kvs{order:6;flex:0 0 auto;width:auto!important;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:44px;margin:0!important;padding:2px 10px;border:1.5px solid color-mix(in srgb,var(--gold,#b98a3c) 70%,transparent);border-radius:16px;font-size:12px;line-height:1.3;color:var(--mute,#6f625a);text-align:center}
#app .hbar.khh>.kvs b{font-size:15px;color:var(--wine,#6a2a33)}
#app .hbar.khh>.kvs span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
#app .hbar.khh>.kvs::before{content:"";width:22px;height:16px;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/svg%3E") center/contain no-repeat;color:var(--gold,#b98a3c)}
:root[data-theme=dark] #app .hbar.khh>.kvs b,:root[data-theme=green] #app .hbar.khh>.kvs b{color:var(--gold,#d9b45b)}
#app.one .setrow>.setb:first-child,#app .top>.gear:not(.gdq){position:fixed!important;z-index:95;top:calc(14px + env(safe-area-inset-top,0px));inset-inline-end:14px;inset-inline-start:auto;width:46px!important;height:46px!important;min-height:0!important;margin:0!important;padding:0!important;display:grid!important;place-items:center;border-radius:50%!important;border:1.5px solid var(--gold,#b98a3c)!important;background:var(--paper,#fffdf7)!important;color:var(--wine,#6a2a33)!important;box-shadow:0 5px 14px -6px rgba(40,25,10,.55)!important}
:root[data-theme=dark] #app.one .setrow>.setb:first-child,:root[data-theme=dark] #app .top>.gear:not(.gdq),:root[data-theme=green] #app.one .setrow>.setb:first-child,:root[data-theme=green] #app .top>.gear:not(.gdq){color:var(--gold,#d9b45b)!important}
#app.one .setrow>.setb:first-child>span{display:none}
#app.one .setrow>.setb:first-child svg,#app .top>.gear:not(.gdq) svg{width:23px;height:23px}
#app .top:has(>.gear){padding-inline-end:58px!important}
#app .hbar.khh>.basm.khb{display:flex;align-items:center;justify-content:center;gap:12px;margin:6px 0 4px!important;font-size:clamp(20px,5.6vw,25px)!important;line-height:1.7;color:color-mix(in srgb,var(--gold,#b98a3c) 72%,var(--ink,#2b2320))}
#app .hbar.khh>.basm.khb::before,#app .hbar.khh>.basm.khb::after{content:"";flex:0 1 44px;height:1px;background:linear-gradient(90deg,transparent,var(--gold,#b98a3c))}
#app .hbar.khh>.basm.khb::after{background:linear-gradient(270deg,transparent,var(--gold,#b98a3c))}
#app.one .hbar.khh>.head{margin:0 0 8px!important;text-align:center}
#app.one .head .cart.khc{display:block!important;margin:0 auto!important;padding:0!important;border:0!important;background:none!important;box-shadow:none!important;white-space:normal}
#app.one .head .cart.khc h1{margin:0!important;font-size:clamp(32px,9vw,44px)!important;line-height:1.3!important}
#app.one .head .cart.khc .khorn{display:flex;align-items:center;justify-content:center;gap:9px;margin:2px auto 6px;color:var(--gold,#b98a3c);font-size:11px!important;line-height:1!important}
#app .khorn::before,#app .khorn::after{content:"";width:58px;height:1px;background:linear-gradient(90deg,transparent,var(--gold,#b98a3c))}
#app .khorn::after{background:linear-gradient(270deg,transparent,var(--gold,#b98a3c))}
#app.one .head .cart.khc .sub.khsub{display:block!important;margin:0!important;font-size:clamp(15px,4.2vw,18px)!important;line-height:1.6!important;color:var(--mute,#6f625a)}
#app.one .head .cart.khc .sub.khsub b{display:inline!important;font-size:inherit!important;line-height:inherit!important}
#app.one .head .how{min-height:36px;margin-top:10px;padding:1px 18px;font-size:15.5px}
html[lang=ur] #app.one .head .cart.khc h1{line-height:1.9!important}html[lang=ur] #app.one .head .cart.khc .sub.khsub{line-height:2.1!important}html[lang=ur] #app .acban span{line-height:2}html[lang=ur] #app .hbar.khh .lvb button{line-height:1.7!important}
html[lang=en] #app.one .head .cart.khc h1,html[lang=fr] #app.one .head .cart.khc h1,html[lang=id] #app.one .head .cart.khc h1{font-size:clamp(27px,7.4vw,38px)!important}
</style>'''
JS='''<script id="khhdjs">(()=>{const run=()=>{const inn=document.querySelector('#app.one .frame .in');if(!inn||inn.dataset.kh3)return;const hb=inn.querySelector(':scope>.hbar'),hd=inn.querySelector('.head'),bs=hd&&hd.querySelector('.basm'),ct=hd&&hd.querySelector('.cart'),h1=ct&&ct.querySelector('h1');if(!hb||!hd||!bs||!h1||!hb.querySelector('.setrow'))return;inn.dataset.kh3=1;
inn.prepend(hb);hb.classList.add('khh');bs.classList.add('khb');hb.append(bs,hd);ct.classList.add('khc');
if(!ct.querySelector('.khorn')){const o=document.createElement('div');o.className='khorn';o.setAttribute('aria-hidden','true');o.textContent='۞';h1.after(o)}const sb=hd.querySelector('.sub');if(sb){sb.classList.add('khsub');ct.append(sb)}};
const ban=()=>{const inn=document.querySelector('#app.one .frame .in[data-kh3]'),hb=inn&&inn.querySelector(':scope>.hbar');if(!hb)return;document.querySelectorAll('#app .acban').forEach(e=>{e.querySelectorAll('span').forEach(s=>{if(s.dir!=='auto')s.dir='auto'});if(e.parentElement!==inn||e.previousElementSibling!==hb&&!(e.previousElementSibling&&e.previousElementSibling.classList.contains('acban')))hb.after(e)})};
const hi=()=>{const sp=document.querySelector('#app .wgb button>span');if(!sp||sp.querySelector('i'))return;const t=sp.textContent,k=t.indexOf(' ');if(k<1)return;const i=document.createElement('i');i.className='khhi';i.textContent=t.slice(0,k+1);sp.textContent=t.slice(k+1);sp.prepend(i)};
new MutationObserver(()=>{run();ban();hi()}).observe(document.documentElement,{childList:true,subtree:true});run();ban();hi()})();</script>'''
for f in ('index.html','en.html','ur.html'):
    p=S+'/'+f;x=open(p,encoding='utf-8',newline='').read()
    x=re.sub(r'<style id="khhdcss">.*?</style>','',x,flags=re.S);x=re.sub(r'<script id="khhdjs">.*?</script>','',x,flags=re.S)
    x=x.replace('</head>',CSS+'</head>',1);k=x.rindex('</body>');x=x[:k]+JS+x[k:]
    open(p,'w',encoding='utf-8',newline='').write(x);print('head',f)
# زرار تكبير وتصغير الخط اتشال من البرنامج كله، والحجم الافتراضي «كبير» لمن لم يختر حجمًا من الترس
for p in glob.glob(S+'/*.html')+glob.glob(S+'/books/*.html'):
    x=open(p,encoding='utf-8',newline='').read();y=re.sub(r'<style id="khfzcss">.*?</style>','',x,flags=re.S);y=re.sub(r'<script id="khfzjs">.*?</script>','',y,flags=re.S)
    y=re.sub(r"localStorage\.getItem\('khadim-fz'\)\|\|1(?![.\d])","localStorage.getItem('khadim-fz')||1.12",y)
    if y!=x:open(p,'w',encoding='utf-8',newline='').write(y);print('fz',os.path.basename(p))
