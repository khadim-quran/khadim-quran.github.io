# -*- coding: utf-8 -*-
"""طبعات مصحف حفص (30 ديسمبر 2026): زر «الطبعة» بجانب زر الرواية، وشاشة «اختر مصحفك» مرة واحدة، والمصحف نفسه بكل أدواته.
النص والخط من مصحف المدينة كلمة كلمة، وما يتغير هو توزيعها على صفحات الطبعة وسطورها. لا صور من المطبوع إلا المصغّرة في القائمة.
lines.txt لكل طبعة: سطر لكل صفحة. S = إطار السورة (سطران)، b = البسملة، ورقم = عدد وحدات السطر (الكلمات وعلامات الآي).
المدينة 1405 (m05): خطها هي وتقسيمها هي، من QPC1 في zonetecde/mushaf-layout (بيانات Quran.com)؛ lines.txt كغيرها، وglyphs.txt مواضع ما كان رمزين ثم ثلاثة (فروق بالأساس 36)، والخطوط في mushaf/v1.
المدينة 1440 (m40): بدايات الصفحات ونهاياتها كالمدينة، وانتقلت كلمات بين السطور في 121 صفحة: لا يبدأ سطر برقم آية، وعنوان السورة لا ينفرد بآخر الصفحة بل يبدأ به أول التالية (19 موضعًا). استُخرج التوزيع من ملف المجمع الأصلي wasat39-1.pdf (في صفحته الأخيرة: «عام ١٤٤٠هـ»، وبصمته sha256 مطابقة لسجل موقع المجمع) بطريقتين مستقلتين، وروجع بالعين كل سطر اختلفتا فيه أو ضعفت مطابقته (نحو 550 سطرًا).
المدينة 1421 مخفية: لم يوجد ملف تثبت صفحته الأخيرة هذه السنة.
الشمرلي: 521 صفحة (المطبوع من 2 إلى 522). استُخرج من صور الطبعة (aymenroqia1987/shamerly-quran) بمطابقة كل سطر، وقوبلت صفحة نهاية كل آية ببيانات مستقلة (Mr-DDDAlKilanny/Shamarly): 6236 بلا فرق، وروجع بالعين 390 موضعًا هي الأضعف. check.js يفحص كل صفحة في المتصفح.
موضع القارئ يُحفظ دائمًا برقم مصحف المدينة، ورسم القلم لكل طبعة وحدها، والتظليل والأخطاء والملاحظات بالكلمة فتظهر في كل الطبعات.
طبعة جديدة: مجلد فيه lines.txt، ومصغّرة tools/ed/<id>.webp، وسطر في ED هنا، و"r":1 في LIST.
python3 _build/editions/ed_patch.py <site>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,re,json,os,hashlib
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(p,encoding='utf-8',newline='').read()
ED={'sh':('shamarly',1),'m05':('madinah1405',0),'m40':('madinah1440',0)}
data={k:{'o':o,'l':rd(f'{H}/{d}/lines.txt').strip().split('\n')} for k,(d,o) in ED.items()}
for k,(d,o) in ED.items():
    g=f'{H}/{d}/glyphs.txt'
    if os.path.exists(g):data[k]['g']=rd(g).strip().split('\n')
for k,v in data.items():assert sum(int(x) for l in v['l'] for x in l.split() if x.isdigit())==83665,k
js=rd(H+'/ed.js').strip()
def one(t,a,b,mark):
    if mark in t:return t
    assert t.count(a)==1,(t.count(a),a[:100]);return t.replace(a,b)
ui=json.dumps
for l in('','-en','-ur'):
    p=f'{S}/mushaf{l}.html';t=rd(p)
    t=re.sub(r'<script id="edd".*?</script>','',t,flags=re.S);t=re.sub(r'/\*ed0\*/.*?/\*ed1\*/\n','',t,flags=re.S);t=re.sub(r'<!--edu-->.*?<!--/edu-->','',t,flags=re.S)
    i=t.index('<script id="pf"');t=t[:i]+'<script id="edd" type="application/json">'+json.dumps(data,separators=(',',':'))+'</script>'+t[i:]
    a='return o})})]));\n';assert t.count(a)==1;t=t.replace(a,a+'/*ed0*/'+js+'/*ed1*/\n')
    t=one(t,"const fontP={};function font(p){return fontP[p]||(fontP[p]=","const fontP={};function font(p){return ED?Promise.all(ED.fonts(p).map(font0)):font0(p)}function font0(p){return fontP[p]||(fontP[p]=",'function font0(p)')
    t=one(t,"if(!document.fonts.check('20px P'+p)||!fontP[p])slot","if(ED||!document.fonts.check('20px P'+p)||!fontP[p])slot","if(ED||!document")
    t=one(t,"if(!PW[p]){const c=","if(ED)PW[p]=ED.em(p)-.12;else if(!PW[p]){const c=","if(ED)PW[p]=")
    t=one(t,"em=few?13.2:Math.max(PW[p]+.12,15.4)","em=ED?few?12.5:PW[p]+.12:few?13.2:Math.max(PW[p]+.12,15.4)","em=ED?")
    t=one(t,"${D.pages[p].map(l=>typeof l==='number'?`<div class=\"ln\">","${D.pages[p].map((l,j)=>typeof l==='number'?`<div${ED?ED.ln(p,j,em):' class=\"ln\"'}>","map((l,j)=>typeof l==='number'")
    t=one(t,"""'<div class="ln">'+l.map(w=>(w[0]?`<span class="wd" ""","""'<div'+(ED?ED.ln(p,j,em):' class="ln"')+'>'+l.map(w=>(w[0]?`<span class="wd"${ED?ED.ff(w):''} ""","""class="wd"${ED?""")
    t=one(t,"""(w[4]?`<span class="an" ""","""(w[4]?`<span class="an"${ED?ED.ff(w):''} ""","""class="an"${ED?""")
    t=one(t,"l==='b'?'<div class=\"ln bs\">\\ufb51\\ufb52\\ufb53</div>'","l==='b'?ED&&ED.id==='m05'?'<div class=\"ln bs\"><i style=\"font:normal 1em BS1;direction:ltr;unicode-bidi:bidi-override\">#\"!</i></div>':'<div class=\"ln bs\">\\ufb51\\ufb52\\ufb53</div>'","em BS1;direction")
    t=one(t,'<div class="lines${few?\' few\':\'\'}" style="font-family:P${p};','<div class="lines${few?\' few\':\'\'}" style="font-family:P${ED?ED.fonts(p)[0]:p};','P${ED?ED.fonts(p)[0]:p}')
    t=one(t,"px Sch\">${A0(p)}</div>","px Sch\">${A0(PL(p))}</div>",'A0(PL(p))')
    t=t.replace("${AR(cur)}","${AR(PL(cur))}").replace("+AR(p)+'</div>';\n try{await font","+AR(PL(p))+'</div>';\n try{await font").replace("'صفحة '+AR(p)","'صفحة '+AR(PL(p))").replace("'Page '+AR(p)","'Page '+AR(PL(p))").replace("'صفحہ '+AR(p)","'صفحہ '+AR(PL(p))")
    t=one(t,"const n=toN($('pg').value);","const n=PU(toN($('pg').value));","PU(toN(")
    t=t.replace("P${ED?ED.Q[ay+':'+i]:p};unicode","P${p};unicode");t=one(t,"P${p};unicode-bidi:isolate","P${O[i-1][5]||p};unicode-bidi:isolate","P${O[i-1][5]||p}")
    # خطوط 1405 من mushaf/v1، وبسملتها
    t=one(t,"async function pageFont(p){const u=FURL+'p'+String(p).padStart(3,'0')+'.woff2';","async function pageFont(p){const V1=typeof p==='string',u=V1?'mushaf/v1/p'+p.slice(1).padStart(3,'0')+'.woff2':FURL+'p'+String(p).padStart(3,'0')+'.woff2';","const V1=");t=one(t,"let b;if(FO){const g=","let b;if(FO&&!V1){const g=","if(FO&&!V1)")
    t=one(t,"${n2(TR[TR.c].p)}","${n2(PL(TR[TR.c].p))}","n2(PL(TR")
    t=one(t,"P=n=>n>=1&&n<=NP&&o.push({p:n,b:T.p+' '+n,","P=n=>(n=PU(n))>=1&&n<=NP&&o.push({p:n,b:T.p+' '+PL(n),","P=n=>(n=PU(n))")
    t=re.sub(r"T\.p\+' '\+(ap\[[^\]]*\])",r"T.p+' '+PL(\1)",t);t=t.replace("T.p+' '+p+' · '+T.j","T.p+' '+PL(p)+' · '+T.j")
    # رسم القلم لكل طبعة وحدها (saveInk يكتب المفتاح مباشرة)
    t=one(t,"localStorage.setItem('khadim-mushaf-ink',JSON.stringify(ink))","localStorage.setItem('khadim-mushaf-'+(ED?ED.id+'~':'')+'ink',JSON.stringify(ink))","(ED?ED.id+'~':'')+'ink'")
    v=lambda f:hashlib.md5(open(f'{S}/{f}','rb').read()).hexdigest()[:8]
    k=t.rindex('</body>');t=t[:k]+f'<!--edu--><link rel="stylesheet" href="tools/ed.css?v={v("tools/ed.css")}"><script src="tools/ed.js?v={v("tools/ed.js")}"></script><!--/edu-->'+t[k:]
    open(p,'w',encoding='utf-8',newline='').write(t);print('ed ok',l or 'ar')
