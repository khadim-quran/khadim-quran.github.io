# -*- coding: utf-8 -*-
"""بطاقة الترحيب: زر «شارك البطاقة» (صورة)، ومن غير عدّ (1 من 6)، وختم الشيخ واضح في المقاسات الصغيرة.
python3 _build/card/card_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,os,re,shutil,hashlib
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));[shutil.copy(D+'/'+j,S+'/tools/'+j) for j in('card.js','cards.js')]
V=hashlib.md5(open(D+'/card.js','rb').read()+open(D+'/cards.js','rb').read()).hexdigest()[:8];TAG=f'<!--card0--><script defer src="tools/card.js?v={V}"></script><script defer src="tools/cards.js?v={V}"></script><!--card1-->'
LB=(('ar','مكتبة البطاقات','موقعك يبقى على جهازك وحده، ولا يُرسل إلى أحد.','مكتبة البطاقات: كل بطاقات الترحيب والأدعية والأحاديث في مكان واحد. اختر بالموضوع أو العنوان، ثم الشكل، ثم «شارك البطاقة».'),
('en','Card library','Your location stays on your device and is not sent to anyone.','Card library: all the welcome cards in one place. Choose by topic or title, then the style, then tap Share this card.'),
('ur','کارڈز کی لائبریری','آپ کا مقام صرف آپ کے آلے پر رہتا ہے۔','کارڈز کی لائبریری: خوش آمدید کے تمام کارڈز ایک جگہ۔ موضوع یا عنوان سے منتخب کریں، پھر انداز، پھر «کارڈ شیئر کریں»۔'))
for f in ('index.html','en.html','ur.html'):
    p=S+'/'+f;x=open(p,encoding='utf-8',newline='').read()
    def r(a,b):
        global x
        if b in x: return
        assert x.count(a)==1,(f,x.count(a),a);x=x.replace(a,b)
    r("function cdHTML(c){const tt=","function cdHTML(c){window._cd=c;const tt=")
    r('<div class="cdr">${esc(c.r)}</div>',r"<div class=\"cdr\">${esc(c.r.replace(/\s*\(\s*\d+\D+\d+\s*\)\s*$/,''))}</div>".replace('\\"','"'))
    r('<img src="seal.webp" alt="" width="64" height="64">','<img src="seal-m.webp" alt="" width="104" height="104">')
    r('<img src="seal.webp" alt="" width="34" height="34">','<img src="seal-s.webp" alt="" width="46" height="46">')
    r('''`<img src="${sl.getAttribute('src')}" alt="" width="40" height="40">`''','`<img src="seal-s.webp" alt="" width="46" height="46">`')
    r("ov.querySelector('.cdbody').innerHTML=cdHTML(n)};","ov.querySelector('.cdbody').innerHTML=cdHTML(n);window.khCard&&khCard(ov)};")
    r("setTimeout(()=>ov.querySelector('.cdc')?.focus(),50)}","window.khCard&&khCard(ov);setTimeout(()=>ov.querySelector('.cdc')?.focus({preventScroll:true}),50)}")
    r('html body .tjd>summary img{width:34px;height:34px;','html body .tjd>summary img{width:46px;height:46px;')
    # مكتبة البطاقات (30 ديسمبر 2026): أيقونة في أدوات المسلم، ومدخل في البحث، وسطر في الدليل، ورابط ‎#card=
    for l,t,a,b in LB:
        if f"cl:'{t}'" not in x:
            m=re.search(l+r":\{one:",x);assert m,(f,l);x=x[:m.end()-4]+f"cl:'{t}',"+x[m.end()-4:]
        if b not in x:
            assert x.count(a)==1,(f,l,x.count(a));x=x.replace(a,b+"','"+a)
    # رابط بطاقة: يفتح بلغة البطاقة المرسلة، لا بلغة جهاز من يفتحه (رقم البطاقة من نصها، فلا يوجد في لغة أخرى)
    r("try{const K='khadim-lang',P=","try{if(/^#card=/.test(location.hash))return;const K='khadim-lang',P=")
    r("function cdList(){return (","window.khCT=()=>T;function cdList(){return (")
    r("const TLI={z:","const TLI={c:sv('<rect x=\"7\" y=\"3.500\" width=\"13\" height=\"15\" rx=\"2.500\"/><path d=\"M4 7.500v11A2.500 2.500 0 0 0 6.500 21H16M10.500 8.500h6M10.500 12.500h4\"/>'),z:")
    r("['s',HM.s],...(me===","['s',HM.s],['c',HM.cl],...(me===")
    r("if(b)tlLoad().then(z=>z[b.dataset.tl]())","if(b)b.dataset.tl==='c'?window.khCards&&khCards():tlLoad().then(z=>z[b.dataset.tl]())")
    r("(me==='ar'?' f4':'')","(me==='ar'?' f5':' f4')")
    # HM داخل دالة الرئيسية فلا يراه البحث: يُعرض باسم khHM، والبحث يقرأ منه
    x=x.replace("const HM={ar:{","const HM=window.khHM={ar:{",1).replace("L.push({t:HM.cl,d:HM.tl,go:()=>khCards()});","")
    r("return L.map(o=>Object.assign(o,{x:SN(o.t)}))}","if(window.khHM)L.push({t:khHM.cl,d:khHM.tl,go:()=>khCards()});return L.map(o=>Object.assign(o,{x:SN(o.t)}))}")
    r("setTimeout(()=>{if(/import=/.test(location.hash)||window.khDeep)return;showCard(false)},700);","if(/^#card(s$|=)/.test(location.hash))window.khDeep=window.khSh=1;\nsetTimeout(()=>{if(/import=/.test(location.hash)||window.khDeep)return;showCard(false)},700);")
    CS='<style id="clcss">.htl.f4>div{grid-template-columns:repeat(4,1fr)}.htl.f5>div{display:flex;flex-wrap:wrap;justify-content:center}.htl.f5 button{flex:0 0 31%}@media(min-width:560px){.htl.f5 button{flex-basis:18%}}</style>'
    x=re.sub(r'<style id="clcss">.*?</style>','',x);x=x.replace('</head>',CS+'</head>',1)
    x=re.sub('<!--card0-->.*?<!--card1-->','',x,flags=re.S);k=x.rindex('</body>');x=x[:k]+TAG+x[k:]
    open(p,'w',encoding='utf-8',newline='').write(x);print('card ok',f)
p=S+'/sw.js';x=open(p,encoding='utf-8',newline='').read()
if 'seal-m.webp' not in x: open(p,'w',encoding='utf-8',newline='').write(x.replace("'seal.webp',","'seal.webp','seal-m.webp','seal-s.webp','tools/card.js',",1))

x=open(p,encoding='utf-8',newline='').read()
if "'tools/cards.js'" not in x: open(p,'w',encoding='utf-8',newline='').write(x.replace("'tools/card.js',","'tools/card.js','tools/cards.js',",1))
import json
p=D+'/../i18n/adult.json';d=json.load(open(p,encoding='utf-8'));n=dict(d)
n[LB[1][1]]=['Bibliothèque de cartes','Perpustakaan kartu'];n[LB[1][3]]=['Bibliothèque de cartes : toutes les cartes d’accueil au même endroit. Choisissez par thème ou par titre, puis le style, puis touchez « Partager cette carte ».','Perpustakaan kartu: semua kartu sambutan di satu tempat. Pilih menurut tema atau judul, lalu gayanya, lalu ketuk Bagikan kartu ini.']
if n!=d:json.dump(n,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
