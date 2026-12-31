# -*- coding: utf-8 -*-
"""طلبات 29 ديسمبر 2026: كلمة كلمة مع القارئ، والسحب، ومزامنة سجل الأخطاء. الشرح في _build/README.md (u29).
python3 _build/u29/u29_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh بعد باقي الأدوات وقبل adult_build)"""
import sys,re,hashlib,os
S=sys.argv[1];h=lambda f:hashlib.md5(open(f'{S}/{f}','rb').read()).hexdigest()[:8]
js=lambda f:f'<script src="{f}?v={h(f)}"></script>';css=lambda f:f'<link rel="stylesheet" href="{f}?v={h(f)}">'
LM={'index':'فِي الْمُصْحَف','en':'In the Mushaf','ur':'مصحف میں'}
LB={'index':'الْمُتَشَابِهَات','en':'Similar verses','ur':'متشابہات'}
GD=[('ثم «أين وردت؟»، فتظهر المواضع التي تتفق معها في ثلاث كلمات متتالية أو أكثر.','ثُمَّ «الْمُتَشَابِهَات» (وَفِي الرِّوَايَاتِ «أَيْنَ وَرَدَت؟»)، فَتَظْهَرَ الْمَوَاضِعُ الْمُتَّفِقَةُ مَعَهَا فِي اللَّفْظ، وَمَا يَرْتَبِطُ بِهَا مِنَ الْأَسْئِلَةِ وَاللَّطَائِف. وَزِرُّ «رُجُوع» يُعِيدُكَ إِلَى مَكَانِك.'),
 ('then tap “Similar”.','then tap “Similar verses” (“Similar” in the other narrations). “Back” returns you to your place.'),
 ('تصغر لوحة القلم وحدها بعد 10 ثوانٍ','يَصْغُرُ شَرِيطُ الْقَلَمِ وَحْدَهُ بَعْدَ 6 ثَوَانٍ'),('The pen panel shrinks by itself after 10 seconds','The pen bar shrinks by itself after 6 seconds'),('قلم کا پینل 10 سیکنڈ بعد خود چھوٹا ہو جائے گا','قلم کی پٹی 6 سیکنڈ بعد خود چھوٹی ہو جائے گی')]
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
    for a,b in GD:t=t.replace(a,b)
    head=js('tools/drag.js')
    MH=f.startswith('mushaf');RH=f.startswith('riwayat');IH=f in('index','en','ur')
    # البحث والمتشابهات والرجوع (tools/find.js)
    if MH or RH:
        # التكبير بإصبعين على الآيفون: لمسة الإصبع فيه عريضة، فكانت تُحسب راحة يد. لا تُحسب إلا لمن استعمل قلمًا، وبعرض أكبر على أجهزة أبل
        # درجة التظليل: #rrggbb = الدرجة القديمة (40%)، و#rrggbbaa = درجة مختارة، وتخفّ في الورق الليلي ليبقى النص مقروءًا
        t=t.replace("${hl[k]}66,${hl[k]}66)","${HLC(hl[k])},${HLC(hl[k])})");assert '${HLC(hl[k])}' in t,(f,'HLC')
        t=once(t,"function bgOf(k){","const HLC=c=>c.length<8?c+'66':c.slice(0,7)+Math.round(parseInt(c.slice(7),16)*(document.documentElement.dataset.p==='night'?.6:1)).toString(16).padStart(2,'0');\nfunction bgOf(k){",'const HLC=')
        t=once(t,"big_=e=>Math.max(e.width||0,e.height||0)>45","IOS_=/iP(hone|ad|od)/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1,big_=e=>!!LS.g('pens',0)&&Math.max(e.width||0,e.height||0)>(IOS_?100:45)",'IOS_=/iP(hone')
        t=once(t,"for(const t of['gesturestart','gesturechange'])book.addEventListener(t,e=>e.preventDefault());","{let gz=0;for(const t of['gesturestart','gesturechange','gestureend'])book.addEventListener(t,e=>{e.preventDefault();if(t==='gesturestart')gz=pz||near()?0:z;else if(t==='gestureend')gz=0;else if(gz&&!pz)zAt(gz*e.scale,e.clientX,e.clientY)},{passive:false})}",'let gz=0')
        t=once(t,"const find=q=>{","const find0=q=>{",'const find0=q=>{')
        t=once(t,"// المواضع التي تشترك مع الآية","const find=q=>{const r=window.khQ?khQ.find(q,IX):[];return r.length||!RV&&window.khQ?r:find0(q)};\n// المواضع التي تشترك مع الآية",'const find=q=>{const r=')
        t=once(t,"function jump(ay,p){const q=ov.querySelector('input').value;if(!sim)keep(q);shut_();if(ay)goA(ay);else{go(p,false);paint()}}",
          "function jump(ay,p){const q=ov.querySelector('input').value,z={q,sim,sc,mx,pg:cur,y:ov.querySelector('.qb').scrollTop};if(!sim)keep(q);shut_();if(ay)goA(ay);else{go(p,false);paint()}if((q||sim)&&window.khPill)khPill(BKS_,()=>{go(z.pg,false);paint();open(z.sim);if(!ov)return;sc=z.sc;mx=z.mx;ov.querySelector('input').value=z.q;draw();const b=ov.querySelector('.qb');setTimeout(()=>{b.scrollTop=z.y},60)})}\nconst BKS_=({ar:'الرُّجُوعُ إِلَى الْبَحْث',en:'Back to the search',ur:'تلاش پر واپس',fr:'Retour à la recherche',id:'Kembali ke pencarian'})[document.documentElement.lang]||'↩';",'const BKS_=')
    if MH:
        head+='''<script>if(/[?&]ro=1/.test(location.search)){window.KRO=1;{const s=Storage.prototype.setItem;Storage.prototype.setItem=function(k){if(!/^khadim-mushaf-(page|trk|riw)$/.test(k))return s.apply(this,arguments)}};document.documentElement.classList.add('ro');const m=location.hash.match(/^#(\\d+:\\d+)/);if(m)document.write('<style>.wd[data-a="'+m[1]+'"],.an[data-a="'+m[1]+'"]{background:#e8c25a55!important}</style>')}</script>'''.replace('\\\\','\\')
    if IH:
        t=once(t,"openRub();addEventListener('hashchange',openRub)}\n}","openRub();addEventListener('hashchange',openRub)}\nwindow.khA={sIdx,SURS,useSur,section,start,home,navItems,shortQ,snip,qw,last:v=>LASTQ=v,search:f=>doSearch=f};\n}",'window.khA=')
        t=once(t,"(s.u?auB(s.u):'')}\nconst auB","(s.u?auB(s.u)+msB(s.u):'')}\nconst msB=u=>`<button class=\"mso\" data-u=\"${u}\" title=\"LMF\"></button>`;\nconst auB".replace('LMF',LM[f]),'const msB=')
        t=once(t,"+'<span>'+qw(t)+'</span>'+(s.u?'<a class=\"mslk\"","+'<span>'+qw(t)+'</span>'+(s.u?mtB(s.u)+'<a class=\"mslk\"",'mtB(s.u)+')
        t=once(t,"const msB=u=>","const mtB=u=>`<button class=\"mslk mtb\" data-u=\"${u}\">'+LB[f]+'</button>`;\nconst msB=u=>".replace("'+LB[f]+'",LB[f]),'const mtB=')
    k=t.index('</head>');t=t[:k]+'<!--u29h-->'+head+'<!--/u29h-->'+t[k:]
    if MH or RH or IH:
        k=t.rindex('</body>');t=t[:k]+'<!--u29f-->'+css('tools/find.css')+js('tools/find.js')+(css('tools/penbar.css')+(js('tools/penbar.js') if MH else '') if not IH else js('tools/head3.js'))+'<!--/u29f-->'+t[k:]
    if RH: # نصوص مصاحف الروايات تُشغَّل بعد تحميل ملف الرواية، بالترتيب
        a='(async()=>{const bk=document.getElementById("book")';k=t.rindex('<script',0,t.index(a));t=t[:k]+'<!--u29p--><script type="text/plain" class="rwx">'+rd(f'{S}/tools/penbar.js')+'</script><!--/u29p-->'+t[k:]
    if MH:
        k=t.rindex('</body>');t=t[:k]+'<!--u29b-->'+css('mushaf/wt.css')+js('mushaf/wt.js')+'<!--/u29b-->'+t[k:]
    if f=='kids':
        # الاستماع للآية في أسئلة الألعاب، ويعمل على الهواتف: عنصر الصوت يُفتح مع أول لمسة، والرسالة تطلب الضغط بدل «يحتاج إلى الإنترنت»
        t=once(t,"setTimeout(()=>el.isConnected&&ok(miss),q.nt?4200:1500)","hzGo(q,el,()=>el.isConnected&&ok(miss))",'hzGo(q,el,()=>')
        t=once(t,"const pl=()=>say(q.u).catch(()=>{const p=el.querySelector('p.ph');if(p)p.textContent=T.net})","const pl=()=>say(q.u).catch(e=>{const p=el.querySelector('p.ph');if(p)p.textContent=e&&e.name==='NotAllowedError'?HZL.p:T.net;if(e&&e.name==='NotAllowedError')el.querySelector('#ls').classList.add('hzpu')})","e.name==='NotAllowedError'?HZL.p")
        t=re.sub(r'/\*hzl0\*/.*?/\*hzl1\*/\n?','',t,flags=re.S)
        a='function ask(q,ok){const d=document.createElement';assert t.count(a)==1;t=t.replace(a,'/*hzl0*/'+rd(f'{S}/_build/u29/hzl.js').strip()+'/*hzl1*/\n'+a)
    wr(p,t);print('u29 ok',f)

# فى الكتب: الشريط القصير نفسه، والسحب
for f,r in(('book.html',''),('books/istifham.html','../'),('books/fawaid-sample.html','../')):
    p=f'{S}/{f}'
    if not os.path.exists(p):continue
    t=rd(p);t=re.sub(r'<!--u29k-->.*?<!--/u29k-->','',t,flags=re.S);t=re.sub(r'(tools/ink\.(?:js|css))(\?v=\w+)?"',lambda m:f'{m[1]}?v={h(m[1])}"',t)
    a=f'<script src="{r}tools/ink.js?v=';assert t.count(a)==1,(f,t.count(a));t=t.replace(a,'<!--u29k-->'+f'<link rel="stylesheet" href="{r}tools/penbar.css?v={h("tools/penbar.css")}"><script src="{r}tools/drag.js?v={h("tools/drag.js")}"></script>'+'<!--/u29k-->'+a);wr(p,t);print('u29 ok',f)
