# -*- coding: utf-8 -*-
"""زر المشاركة (طلب د. إسلام، 30 ديسمبر 2026): الكتب وصفحاتها، والأسئلة، والألعاب.
python3 _build/share/share_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)
يبني صفحات s/: لكل كتاب وصفحة وسؤال ولعبة صفحة صغيرة تحمل عنوان المعاينة وصورتها في واتساب، ثم تنقل إلى المكان نفسه في البرنامج.
صور المعاينة في s/img/ يولدها og.py (مرة عند إضافة كتاب أو لعبة). وأرقام الأبيات في verses.json مقروءة من صفحات المتون نفسها."""
import sys,re,json,os,hashlib,html,shutil
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));U='https://khadimquran.com/'
rd=lambda p:open(p,encoding='utf-8',newline='').read()
def wr(p,t):
    if not os.path.exists(p) or rd(p)!=t:open(p,'w',encoding='utf-8',newline='').write(t)
V='<!--shr--><script src="tools/share.js?v=%s"></script><!--/shr-->'%hashlib.md5(open(S+'/tools/share.js','rb').read()).hexdigest()[:8]
def inc(t):
    t=re.sub(r'<!--shr-->.*?<!--/shr-->','',t,flags=re.S);k=t.index('<script',t.index('<body'));return t[:k]+V+t[k:]
def once(t,a,b,p):
    if b in t:return t
    assert t.count(a)==1,(p,t.count(a),a[:80]);return t.replace(a,b)
VS=json.load(open(D+'/verses.json'));wr(S+'/books/verses.json',json.dumps(VS,separators=(',',':')))
SB='<button type="button" class="shrb" data-kh="%s" %saria-label="${(window.khShareT||{}).h}" title="${(window.khShareT||{}).h}">${window.khShareIcon||\'\'}</button>'
for f in('index','en','ur'):
    p=f'{S}/{f}.html';t=inc(rd(p))
    t=t.replace(SB%('q:${q.id}','')+"</div><div class=\"q\">","</div><div class=\"q\">")
    t=once(t,'<div class="frame card"><div class="in"><div class="tags">${q.loc','<div class="frame card"><div class="in">'+SB%('q:${q.id}','')+'<div class="tags">${q.loc',p)
    t=once(t,"n=R.list.length,cards=S.mode==='cards';","n=R.list.length,cards=S.mode==='cards'&&!R.ctx.sh;",p)
    t=once(t,"</div>`:''}${bkBtn(b)}</div>`","</div>`:''}${bkBtn(b)}${b.r||b.l?`"+(SB%("b:${b.u.replace(/^.*\\/|\\.\\w+$/g,'')}",'data-t="${b.t}" data-a="${b.a||\'\'}" data-c="${b.c||\'\'}" ')).replace('class="shrb"','class="shrb khw"').replace("''}</button>","''}<span>${(window.khShareT||{}).h}</span></button>")+"`:''}</div>`",p)
    a="// روابط من صفحة الكتاب: #lib"
    q="""/*shq0*/{const f=()=>{const m=location.hash.match(/^#q=([\\w-]+)$/);if(!m||!QI[m[1]])return;history.replaceState(null,'',location.pathname+location.search);window.khDeep=window.khSh=1;const q=QI[m[1]],T=window.khShareT||{},b=()=>{const g=window.khGate;window.khSh=0;window.khGate=null;quranHome();g&&g()};setTimeout(()=>{useSur(SURS[SURS[1]&&SURS[1].q.includes(q)?1:0]);start([q],{title:T.qt||'',back:b,next:b,nextLabel:T.qn,sh:1});const z=app.querySelector('.qbar');z&&z.remove();scrollTo(0,0)},80)};if(/^#q=/.test(location.hash))window.khDeep=window.khSh=1;addEventListener('hashchange',f);setTimeout(f,0)}/*shq1*/"""
    if '/*shq0*/' in t:t=re.sub(r'/\*shq0\*/.*?/\*shq1\*/',lambda m:q,t,flags=re.S)
    else:
        assert t.count(a)==1,(p,'lib');t=t.replace(a,q+'\n'+a)
    t=once(t,"d.innerHTML=ACL.map(([k,u,p])=>`<a class","d.innerHTML=ACL.map(([k,u,p])=>`<div class=\"acw\"><a class",p)
    t=once(t,"`<small>${HM.es}</small>`:''}</span></a>`).join('')","`<small>${HM.es}</small>`:''}</span></a>"+'<button type="button" class="shrb" data-kh="a:${k}" aria-label="${(window.khShareT||{}).h}: ${HM[k]}" title="${(window.khShareT||{}).h}">${window.khShareIcon||\'\'}</button>'+"</div>`).join('')",p)
    C='<style id="shc">.acw{position:relative;display:grid;min-width:0}.acl .acw a{padding-inline:46px}.acw .shrb.shrb{position:absolute;top:50%;inset-inline-end:5px;transform:translateY(-50%);width:42px;height:42px;background:#fffaf0f2}@media(max-width:480px){.acl .acw a{padding:9px 4px 54px}.acw .shrb.shrb{top:auto;bottom:7px;inset-inline-end:calc(50% - 21px);transform:none}}.frame.card>.in{position:relative}.frame.card>.in>.shrb{position:absolute;top:10px;inset-inline-end:10px;z-index:2}.frame.card>.in>.shrb+.tags{padding-inline-end:50px;min-height:44px}.shrb.shrb.khw{display:inline-flex!important;width:auto!important;gap:9px;padding:0 22px!important;border-radius:24px!important;font:700 17px/1 "SheikhText","Amiri",serif}</style>'
    t=re.sub(r'<style id="shc">.*?</style>','',t);k=t.index('</head>');t=t[:k]+C+t[k:]
    wr(p,t)
p=S+'/kids.html';t=inc(rd(p))
g=lambda k:'<button type="button" class="shrb" data-kh="g:'+k+'" aria-label="${(window.khShareT||{}).h}">${window.khShareIcon||\'\'}</button>'
def tile(t,a,z,k):
    i=t.index(a);j=t.index(z,i)+len(z);s=t[i:j]
    return t if 'ggw' in t[i-24:i] else t[:i]+'<div class="ggw">'+s+g(k)+'</div>'+t[j:]
t=tile(t,'<button class="t${[2,3,1,0,4,5,2][i]}" data-arc="${k}">','</button>','${k}')
t=tile(t,'<button class="t${i%6}" data-g="${k}">','</button>','x${k}')
t=once(t,"function home(){view='home';const k=kid();if(!k)return who();","function home(){view='home';const k=kid();if(!k)return who();if(KGO){const f=KGO;KGO=null;pSet();if(!hzHas(k)){K['k:'+me].hm='0';sv()}return go(...f)}",p)
t=once(t,"function home(){view='home';","let KGO=null;\nfunction home(){view='home';",p)
t=once(t,"else if(!kid())who();else{/*go1*/","else if((KGO=(m=>m&&(/^x/.test(m)?GT.includes(m[1])&&[play,m[1],0]:Z.ag[m]&&[arc,m]))(new URLSearchParams(location.search).get('gm')))&&(history.replaceState(null,'',location.pathname),1))home();else if(!kid())who();else{/*go1*/",p)
C='<style id="shc">.ggw{position:relative;display:grid;min-width:0}.gg .ggw>button:first-child{width:100%;height:100%}.gg .ggw>.shrb{position:absolute;top:7px;inset-inline-end:7px;width:40px;height:40px;min-height:0;padding:0;border:1.5px solid #d3b272;border-radius:50%;background:#fffaf0;display:grid;justify-content:center;box-shadow:0 2px 6px #0002}.shrb svg{width:21px;height:21px}</style>'
t=re.sub(r'<style id="shc">.*?</style>','',t);k=t.index('</head>');t=t[:k]+C+t[k:];wr(p,t)
p=S+'/book.html';wr(p,inc(rd(p)))
# ---- صفحات المعاينة
O=S+'/s';os.makedirs(O,exist_ok=True);E=lambda s:html.escape(s,quote=True);seen=set()
NM={'ar':'خادم القرآن الكريم','en':'Khadim al-Quran','ur':'خادم القرآن الکریم','fr':'Khadim al-Quran','id':'Khadim al-Quran'}
def page(n,t,d,img,to,lg='ar',js=None):
    t=t.replace('الْمَدِينَة','المدينة')  # عنوان المعاينة في واتساب يبقى بلا تشكيل
    seen.add(n+'.html');rtl=lg in('ar','ur');url=U+'s/'+n+'.html'
    wr(f'{O}/{n}.html',f'<!DOCTYPE html><html lang="{lg}" dir="{"rtl" if rtl else "ltr"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)} · {NM[lg]}</title><meta name="robots" content="noindex"><meta name="description" content="{E(d)}"><meta property="og:type" content="article"><meta property="og:site_name" content="{NM[lg]}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}s/img/{img}.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="../favicon-64.png"><script>location.replace({js or json.dumps("../"+to)})</script></head><body style="font:20px/1.8 system-ui;text-align:center;padding:40px;background:#fffaf0;color:#6b1a2c"><a href="../{E(to)}" style="color:inherit">{E(t)}</a></body></html>')
BL=json.load(open(S+'/books/list.json'));NP=json.load(open(D+'/pages.json'))
sec='برنامج خادم القرآن الكريم · المكتبة'
for b,m in BL.items():
    h=m.get('h',m['t'])['ar'];t=m['t']['ar'];a=m.get('a',{}).get('ar','')
    sec='برنامج خادم القرآن الكريم · '+('المصحف' if m['s']=='ms' else 'المكتبة')
    page(b,t,(a+' · ' if a else '')+sec,'b-'+b,f'book.html?b={b}&s=1')
    for i in range(1,NP[b]+1):
        v=VS.get(b,{}).get(str(i));w=f'الأبيات {v[0]} إلى {v[1]}' if v else f'صفحة {i}'
        page(f'{b}-{i}',f'{h} · {w}',(f'صفحة {i} · ' if v else '')+(a+' · ' if a else '')+sec,'b-'+b,f'book.html?b={b}&p={i}&s=1')
sec='برنامج خادم القرآن الكريم · المكتبة'
page('istifham','باب الاستفهام المكرر','درس تفاعلي للشيخ مصطفى فتحي صقر · '+sec,'b-istifham','books/istifham.html')
d=json.loads(rd(S+'/index.html').split('<script id="data" type="application/json">')[1].split('</script>')[0])
cl=lambda s:re.sub(r'\s+',' ',re.sub(r'[⟦⟧]|<[^>]*>','',s)).strip()
for q in d['q']+d['ai']['q']:
    t=f"الآية {q['an']}، فما أول الآية {q['an']+1}؟" if q['sec']=='a' else cl(q['q'])
    page('q-'+q['id'],t,('سؤال من '+q['loc'].split(' · ')[0]+' · ' if q.get('loc') else '')+'أجب، واعرف الصواب وسببه · برنامج خادم القرآن الكريم · قسم الأسئلة','q-ar','index.html#q='+q['id'])
QG={'en':('A question for you from the Quran','Answer it, and see what is right and why · Khadim al-Quran · Questions'),'ur':('آپ کے لیے قرآن سے ایک سوال','جواب دیں، اور درست جواب اور اس کی وجہ جانیں · خادم القرآن الکریم · سوالات'),'fr':('Une question sur le Coran pour vous','Répondez, puis découvrez la bonne réponse et pourquoi · Khadim al-Quran · Questions'),'id':('Satu soal Al-Quran untukmu','Jawab, lalu lihat jawaban yang benar beserta alasannya · Khadim al-Quran · Soal')}
for l,(t,x) in QG.items():page('q-'+l,t,x,'q-'+l,l+'.html',l,"'../"+l+".html#q='+((location.search.match(/i=([\\w-]+)/)||[])[1]||'')")
# روابط اللغات (tools/lang.js): المعاينة بالعربي وبلغة أهله، والفتح على اللغة. من لم يختر لغة من قبل تُحفظ له، ومن اختار غيرها يراها هذه المرة ولا يتغير اختياره
LK=json.loads(re.sub(r"'",'"',re.search(r'const L=(\{.*?\});',rd(S+'/tools/lang.js'))[1].replace('’','\u2019')).replace('ar:','"ar":',1).replace('en:[','"en":[').replace('fr:[','"fr":[').replace('id:[','"id":[').replace('ur:[','"ur":[').replace('ne:[','"ne":['))
for l,(a,n,x) in LK.items():
    to='index.html' if l=='ar' else l+'.html'
    page('l-'+l,'خادم القرآن الكريم بالعربية' if l=='ar' else a+' · '+n,x if l=='ar' else x+' · خادم القرآن الكريم','l-'+l,to,'ar',"(()=>{try{const K='khadim-lang',v=localStorage.getItem(K);v?v!=='"+l+"'&&sessionStorage.setItem('khadim-lang-go',Date.now()):localStorage.setItem(K,'"+l+"')}catch(e){}return'../"+to+"'})()")
GM=json.load(open(D+'/games.json'));GD={'ar':'صاحبك يدعوك إلى اللعب · برنامج خادم القرآن الكريم · ألعاب القرآن','en':'Your friend invites you to play · Khadim al-Quran · Quran games','ur':'آپ کا دوست آپ کو کھیلنے کی دعوت دیتا ہے · خادم القرآن الکریم · قرآنی کھیل','fr':'Votre ami vous invite à jouer · Khadim al-Quran · Jeux du Coran','id':'Temanmu mengajakmu bermain · Khadim al-Quran · Permainan Al-Quran'}
for l,L in GM.items():
    for k,(n,x) in L.items():page('g-'+k+('' if l=='ar' else '-'+l),n,GD[l],f'g-{k}-{l}',f'kids.html?lg={l}&gm='+k,l)
# أزرار الأكاديمية: النصوص من tools/share.js والروابط من ACL في الرئيسية. الصفحة تنقل فورًا، وفيها زر لمن لم ينتقل
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/meet');from meet_patch import MT      # أندرويد: يفتح تطبيق Meet مباشرة
AC=json.loads(re.search(r'^const AC=(\{.*\}),ac=',rd(S+'/tools/share.js'),re.M)[1]);AL=dict(re.findall(r"\['(wa|tg|mt|em)','([^']+)'",rd(S+'/index.html').split('const ACL=')[1][:3000]));assert len(AL)==4
for l,x in AC.items():
    for k,u in AL.items():
        n=f'ac-{k}'+('' if l=='ar' else '-'+l);page(n,x[k][0],x[k][1]+' · '+x['k'],n if os.path.exists(f'{O}/img/{n}.jpg') else f'ac-{k}','',l,f'({MT})({json.dumps(u)}).replace(/S\\.browser_fallback_url=[^;]*;/,"")' if k=='mt' else json.dumps(u))
        q=f'{O}/{n}.html';h=rd(q);i=h.index('<body');wr(q,h[:i]+f'<body style="margin:0;min-height:100vh;display:grid;place-content:center;justify-items:center;gap:14px;padding:24px;box-sizing:border-box;background:#fffaf0;color:#6b1a2c;font:20px/1.7 system-ui;text-align:center"><img src="../seal-m.webp" width="110" height="110" alt=""><b style="font-size:26px">{E(x[k][0])}</b><span>{E(x[k][1])}</span><a{' id="go"' if k=="mt" else ""} href="{E(u)}" style="background:#6b1a2c;color:#fdf1d3;text-decoration:none;font-weight:700;border-radius:30px;padding:12px 40px">{E(x["go"])}</a><a href="../{"index" if l=="ar" else l}.html" style="color:inherit">{NM[l]}</a>'+(f'<script>go.href=({MT})(go.href)</script>' if k=='mt' else '')+'</body></html>')
# بطاقات الرئيسية الكبيرة (طلب د. إسلام 31 ديسمبر): رابط لكل قسم يفتح عليه على طول، ومعاينته في واتساب بشكل القسم (صورها من og_sec.js)
CS={'ar':{'rw':('مصاحف الروايات','خمس روايات بأدوات المصحف كلها: شعبة وورش وقالون والدوري والسوسي','index.html#rw'),'mt':('المتون','الشاطبية والدرة والطيبة والتحفة والجزرية، بالتسميع ومعاني الكلمات','matn.html'),'lb':('المكتبة','كتب القراءات والتجويد وعلوم القرآن، تقرؤها داخل البرنامج','index.html#lib'),'kd':('العب وتحدَّ','ألعاب وتحديات للحفظ، وقصص الأنبياء، وتعليم الخط، للصغار والكبار','kids.html')},
 'en':{'rw':('Mushafs of the riwayat','Five riwayat with every mushaf tool: Shu‘bah, Warsh, Qalun, al-Duri and al-Susi','en.html#rw'),'mt':('The mutun','al-Shatibiyyah, al-Durrah, Tayyibat al-Nashr, Tuhfat al-Atfal and al-Jazariyyah, with voice recitation and word meanings','matn.html'),'lb':('The library','Books on the qira’at, tajwid and Quranic sciences, read inside the app','en.html#lib'),'kd':('Play & compete','Memory games and challenges, stories of the prophets and handwriting, for young and old','kids.html?lg=en')},
 'ur':{'rw':('روایات کے مصاحف','پانچ روایات، مصحف کی تمام سہولتوں کے ساتھ: شعبہ، ورش، قالون، دوری اور سوسی','ur.html#rw'),'mt':('متون','شاطبیہ، درہ، طیبہ، تحفۃ الاطفال اور جزریہ، آواز سے سنانے اور الفاظ کے معانی کے ساتھ','matn.html'),'lb':('کتب خانہ','قراءات، تجوید اور علومِ قرآن کی کتابیں، ایپ کے اندر پڑھیں','ur.html#lib'),'kd':('کھیل اور مقابلہ','حفظ کے کھیل اور چیلنج، انبیاء کے قصے اور خطاطی، چھوٹوں اور بڑوں کے لیے','kids.html?lg=ur')}}
for l,L in CS.items():
    for k,(t,d,to) in L.items():
        n=f'c-{k}'+('' if l=='ar' else '-'+l);page(n,t,d+' · '+NM[l],n if os.path.exists(f'{O}/img/{n}.jpg') else 'b-istifham',to,l)
for f in os.listdir(O):
    if f.endswith('.html') and f not in seen:os.remove(O+'/'+f)
# ملفات التذكير اليومي بالورد لتقويم آيفون: ملف لكل نصف ساعة ولغة، والوقت محلي حيث كان صاحبه (wird.js)
RT={'ar':'وردك من المراجعة','en':'Your daily revision','ur':'آپ کی روزانہ دہرائی','fr':'Votre révision du jour','id':'Murajaah harianmu'}
for l,x in RT.items():
    for i in range(48):
        k=f'{i//2:02d}{30*(i%2):02d}';f=f'{O}/rem-{l}-{k}.ics';b='\r\n'.join(['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Khadim al-Quran//Wird//AR','CALSCALE:GREGORIAN','METHOD:PUBLISH','BEGIN:VEVENT',f'UID:wird@khadim-quran.github.io','DTSTAMP:20261230T000000Z',f'DTSTART:20261230T{k}00','DURATION:PT15M','RRULE:FREQ=DAILY',f'SUMMARY:{x}',f'URL:{U}kids.html?go=wird',f'DESCRIPTION:{U}kids.html?go=wird','TRANSP:TRANSPARENT','BEGIN:VALARM','ACTION:DISPLAY',f'DESCRIPTION:{x}','TRIGGER:PT0M','END:VALARM','END:VEVENT','END:VCALENDAR',''])
        if not os.path.exists(f) or open(f,'rb').read()!=b.encode():open(f,'wb').write(b.encode())
print('share ok',len(seen))
