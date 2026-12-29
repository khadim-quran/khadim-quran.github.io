# -*- coding: utf-8 -*-
"""طلبات 29 ديسمبر 2026: كلمة كلمة مع القارئ، والسحب، ومزامنة سجل الأخطاء. الشرح في _build/README.md (u29).
python3 _build/u29/u29_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh بعد باقي الأدوات وقبل adult_build)"""
import sys,re,hashlib,os
S=sys.argv[1];h=lambda f:hashlib.md5(open(f'{S}/{f}','rb').read()).hexdigest()[:8]
js=lambda f:f'<script src="{f}?v={h(f)}"></script>';css=lambda f:f'<link rel="stylesheet" href="{f}?v={h(f)}">'
LM={'index':'في المصحف','en':'In the Mushaf','ur':'مصحف میں'}
LB={'index':'المتشابهات','en':'Similar verses','ur':'متشابہات'}
def once(t,a,b,mark):
    if mark in t:return t
    assert t.count(a)==1,(a[:60],t.count(a));return t.replace(a,b)
def rd(p): return open(p,encoding='utf-8',newline='').read()
def wr(p,t): open(p,'w',encoding='utf-8',newline='').write(t)
for f in ['index','en','ur','kids','mushaf','mushaf-en','mushaf-ur','riwayat','riwayat-en','riwayat-ur']:
    p=f'{S}/{f}.html';t=rd(p);t=re.sub(r'<!--u29(\w)-->.*?<!--/u29\1-->','',t,flags=re.S)
    if ".concat('smch')" not in t:
        t,n=re.subn(r"(MK=xr\(\['hl','ul','mine','notes'[^\]]*\]\))",r"\1.concat('smch')",t);assert n==1,(f,'MK',n)
    if "k==='smch'" not in t:
        t,n=re.subn(r"k in r\.ms\?r\.ms\[k\]:k\.includes\('~'\)",r"\g<0>||k==='smch'",t);assert n==1,(f,'rm',n)
    head=js('tools/drag.js')
    MH=f.startswith('mushaf');RH=f.startswith('riwayat');IH=f in('index','en','ur')
    # البحث والمتشابهات والرجوع (tools/find.js)
    if MH or RH:
        t=once(t,"const find=q=>{","const find0=q=>{",'const find0=q=>{')
        t=once(t,"// المواضع التي تشترك مع الآية","const find=q=>{const r=window.khQ?khQ.find(q,IX):[];return r.length||!RV&&window.khQ?r:find0(q)};\n// المواضع التي تشترك مع الآية",'const find=q=>{const r=')
        t=once(t,"function jump(ay,p){const q=ov.querySelector('input').value;if(!sim)keep(q);shut_();if(ay)goA(ay);else{go(p,false);paint()}}",
          "function jump(ay,p){const q=ov.querySelector('input').value,z={q,sim,sc,mx,pg:cur,y:ov.querySelector('.qb').scrollTop};if(!sim)keep(q);shut_();if(ay)goA(ay);else{go(p,false);paint()}if((q||sim)&&window.khPill)khPill(BKS_,()=>{go(z.pg,false);paint();open(z.sim);if(!ov)return;sc=z.sc;mx=z.mx;ov.querySelector('input').value=z.q;draw();const b=ov.querySelector('.qb');setTimeout(()=>{b.scrollTop=z.y},60)})}\nconst BKS_=({ar:'الرجوع إلى البحث',en:'Back to the search',ur:'تلاش پر واپس',fr:'Retour à la recherche',id:'Kembali ke pencarian'})[document.documentElement.lang]||'↩';",'const BKS_=')
    if MH:
        head+='''<script>if(/[?&]ro=1/.test(location.search)){window.KRO=1;{const s=Storage.prototype.setItem;Storage.prototype.setItem=function(k){if(!/^khadim-mushaf-(page|trk|riw)$/.test(k))return s.apply(this,arguments)}};document.documentElement.classList.add('ro');const m=location.hash.match(/^#(\\d+:\\d+)/);if(m)document.write('<style>.wd[data-a="'+m[1]+'"],.an[data-a="'+m[1]+'"]{background:#e8c25a55!important}</style>')}</script>'''.replace('\\\\','\\')
    if IH:
        t=once(t,"openRub();addEventListener('hashchange',openRub)}\n}","openRub();addEventListener('hashchange',openRub)}\nwindow.khA={sIdx,SURS,useSur,section,start,home,navItems,shortQ,snip,qw,last:v=>LASTQ=v,search:f=>doSearch=f};\n}",'window.khA=')
        t=once(t,"(s.u?auB(s.u):'')}\nconst auB","(s.u?auB(s.u)+msB(s.u):'')}\nconst msB=u=>`<button class=\"mso\" data-u=\"${u}\" title=\"LMF\"></button>`;\nconst auB".replace('LMF',LM[f]),'const msB=')
        t=once(t,"+'<span>'+qw(t)+'</span>'+(s.u?'<a class=\"mslk\"","+'<span>'+qw(t)+'</span>'+(s.u?mtB(s.u)+'<a class=\"mslk\"",'mtB(s.u)+')
        t=once(t,"const msB=u=>","const mtB=u=>`<button class=\"mslk mtb\" data-u=\"${u}\">'+LB[f]+'</button>`;\nconst msB=u=>".replace("'+LB[f]+'",LB[f]),'const mtB=')
    k=t.index('</head>');t=t[:k]+'<!--u29h-->'+head+'<!--/u29h-->'+t[k:]
    if MH or RH or IH:
        k=t.rindex('</body>');t=t[:k]+'<!--u29f-->'+css('tools/find.css')+js('tools/find.js')+'<!--/u29f-->'+t[k:]
    if MH:
        k=t.rindex('</body>');t=t[:k]+'<!--u29b-->'+css('mushaf/wt.css')+js('mushaf/wt.js')+'<!--/u29b-->'+t[k:]
    wr(p,t);print('u29 ok',f)
