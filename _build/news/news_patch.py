# -*- coding: utf-8 -*-
"""إشعار كل كتاب جديد (أو متن جديد في صفحة المتون) تلقائيًا من _build/books/books.json («new»: تاريخ النزول):
1) يدخل الجرس (الإشعارات) ويزوّد رقمه 30 يومًا،
2) وشريط «كتاب جديد» فوق في الرئيسية لحد ما الطالب يفتحه أو يفتح الكتاب.
يشتغل بعد live_patch و books_patch (آمن لو اتكرر): python3 news_patch.py <site>"""
import sys,os,re,json,datetime
S=sys.argv[1];D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BK=json.load(open(D+'/books/books.json',encoding='utf-8'))
SEC={'ar':dict(mt='الْقِرَاءَاتُ الْمُتَوَاتِرَة',sh='الْقِرَاءَاتُ الشَّاذَّة',tw='التَّوْجِيه',rs='الرَّسْم',db='الضَّبْط',fw='الْفَوَاصِل',tr='التَّرَاجِم',th='التَّحْرِيرَات',tj='التَّجْوِيد',lg='اللُّغَة',tm='تَرْجَمَاتُ الْمَعَانِي'),
 'en':dict(mt='Mutawatir Qira’at',sh='Shadh Qira’at',tw='Tawjih',rs='Rasm',db='Dabt',fw='Fawasil',tr='Biographies',th='Tahrirat',tj='Tajwid',lg='Arabic language',tm='Translations of the meanings'),
 'ur':dict(mt='قراءاتِ متواترہ',sh='قراءاتِ شاذہ',tw='توجیہ',rs='رسم',db='ضَبْط',fw='فواصل',tr='تراجم',th='تحریرات',tj='تجوید',lg='زبان',tm='تراجمِ معانی')}
TX={'ar':(lambda s,t,l:f'«{t}»: '+('درس تفاعلي جديد في' if l else 'كتاب جديد في')+f' «{s}». '+('اضغط لتبدأ.' if l else 'اضغط لتفتحه.')),
 'en':(lambda s,t,l:f'{t}: '+('a new interactive lesson in' if l else 'a new book in')+f' “{s}”. '+('Tap to start.' if l else 'Tap to open it.')),
 'ur':(lambda s,t,l:f'{t}، {s} میں '+('نیا تعاملی سبق۔ شروع کرنے کے لیے دبائیں۔' if l else 'نئی کتاب۔ کھولنے کے لیے دبائیں۔'))}
# أقسام الشيخ الجديدة (31 ديسمبر)
SEC['ar'].update(nf='الْعَشْرُ النَّافِعِيَّة',wq='الْوَقْفُ وَالِابْتِدَاء',tk='تَارِيخُ الْمُصْحَف',tz='تَجْزِئَةُ الْقُرْآنِ الْكَرِيم',al='عَلَاقَةُ الْقِرَاءَاتِ بِغَيْرِهَا مِنَ الْعُلُوم',dm='دَفْعُ الْمَطَاعِنِ عَنِ الْقِرَاءَات',tw='تَوْجِيهُ الْقِرَاءَات',rs='رَسْمُ الْمُصْحَف',db='ضَبْطُ الْمُصْحَف',fw='الْفَوَاصِلُ الْقُرْآنِيَّة')
SEC['en'].update(nf='The Ten Routes of Nafi‘',wq='Stopping and starting',tk='History of the Mushaf',tz='Divisions of the Quran',al='The Qira’at and other sciences',dm='Answering objections to the Qira’at')
SEC['ur'].update(nf='العشر النافعیہ',wq='وقف و ابتدا',tk='تاریخِ مصحف',tz='تجزئۂ قرآن کریم',al='قراءات اور دیگر علوم',dm='قراءات پر اعتراضات کا جواب')
LBL={'ar':'كِتَابٌ جَدِيد','en':'New book','ur':'نئی کتاب'}
# المتون التي تُفتح في matn.html، ونص الإعلان الخاص بالكتاب في «nt» (ar en ur fr id) إن وُجد
MT=('durrah','shatibiyyah','tayyibah','tuhfa','jazariyyah')
def items():
    out=[]
    for b in sorted(BK,key=lambda b:b.get('new') or '',reverse=True):   # الأحدث أولًا: هو الذي يظهر في الشريط
        if not b.get('new'):continue
        d=datetime.date.fromisoformat(b['new']);u=(d+datetime.timedelta(days=30)).isoformat()
        U=b.get('url') or ('https://drive.google.com/file/d/%s/view'%b['drive'] if b.get('drive') else '')
        if not U and b.get('c') in MT:U='matn.html?m='+b['c']   # متن جديد في صفحة المتون
        if not U:continue
        it={'id':'bk:'+U,'u':u,'go':'book.html?b='+U[6:-4] if U.startswith('books/') and U.endswith('.pdf') else U,'bn':1,'bk':U}
        for lg in ('ar','en','ur'):it[lg]=b['nt'][lg] if b.get('nt') else TX[lg](SEC[lg][b['s']],b['t'][lg],b.get('lesson'))
        out.append(it)
    return out
# إعلان ثابت لمدة شهر: كل المتون (طلب د. إسلام 31 ديسمبر) — يظهر فوق حتى بعد فتحه، لحد 1 فبراير 2027 أو لما الطالب يخفيه
PIN={'id':'mutun-all','u':'2027-02-01','go':'matn.html','bn':1,'pin':1,'bk':'matn.html','lb':{'ar':'الْمُتُونُ الْخَمْسَةُ فِي التَّجْوِيدِ وَالْقِرَاءَات','en':'All the mutun','ur':'تمام متون'},
 'ar':'جَدِيد: الْمُتُونُ الْخَمْسَةُ كَامِلَةً بِالتَّسْمِيعِ وَالْأَدَوَاتِ وَمَعَانِي الْكَلِمَات: تُحْفَةُ الْأَطْفَال، وَالْمُقَدِّمَةُ الْجَزَرِيَّة، وَالشَّاطِبِيَّة، وَالدُّرَّة، وَطَيِّبَةُ النَّشْر.',
 'en':'New: all five mutun with voice recitation, tools and word meanings: Tuhfat al-Atfal, al-Muqaddimah al-Jazariyyah, al-Shatibiyyah, al-Durrah and Tayyibat al-Nashr.',
 'ur':'نیا: پانچوں متون مکمل، آواز سے سنانے، سہولتوں اور الفاظ کے معانی کے ساتھ: تحفۃ الاطفال، مقدمہ جزریہ، شاطبیہ، درہ اور طیبہ۔'}
I=json.dumps([PIN]+items(),ensure_ascii=False)[1:-1]
# شريط «كتاب جديد» فوق: بعد أخبار الأكاديمية (لو فيه خبر للأكاديمية لم يُقرأ يظهر هو أولًا)
BAN='''/*bkb0*/{const _ab=acBanner,BL=%s,ST='<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" style="vertical-align:-2px;margin-inline-end:4px"><path fill="#f6d98f" d="M12 2.6l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17l-5.7 3.1 1.2-6.4L2.8 9.3l6.4-.8z"/></svg>';acBanner=function(){_ab();const oa=app.querySelector('.acban:not(.acbk)');if(oa&&LG!=='ar')oa.remove();let sn=[];try{sn=JSON.parse(localStorage.getItem('khadim-books-seen')||'[]')}catch(e){}const h=ntG('khadim-nt-hid'),now=new Date(),n=NEWS.find(n=>n.bn&&new Date(n.u)>now&&!h.includes(n.id)&&(n.pin||!ntSeen(n.id)&&!sn.includes(n.bk)));if(!n||oa&&LG==='ar'&&!n.pin)return;app.querySelectorAll('.acbk').forEach(e=>e.remove());const b=document.createElement('button');b.type='button';b.className='acban acbk';b.innerHTML=`<b>${ST}${n.lb?n.lb[LG]||n.lb.en:BL[LG]||BL.en}</b><span>${esc(n[LG]||n.en)}</span>`;b.onclick=()=>{ntRead(n.id);location.href=n.go};const bar=oa&&oa.isConnected?oa:app.querySelector('.hbar');(bar||app.firstChild).insertAdjacentElement(bar?'afterend':'beforebegin',b)}}/*bkb1*/
'''%json.dumps(LBL,ensure_ascii=False)
# خبر الأكاديمية يأتي من الجدول بالعربية فقط، فشريطه في الصفحة العربية وحدها. وشريط «كتاب جديد» (acbk) مترجم فلا يُخفى
CSS='<style id="khbkban">html:not([lang=ar]) #app .acban:not(.acbk){display:none!important}#app .acban.acbk b{background:linear-gradient(180deg,#7c3340,#5c222c);color:#fdf1d3}#app .acban.acbk{border-color:#c49a45;background:linear-gradient(180deg,color-mix(in srgb,#f3dfa8 40%,var(--card,#fffdf7)),var(--card,#fffdf7))}</style>'
for f in ('index.html','en.html','ur.html'):
    p=S+'/'+f;x=open(p,encoding='utf-8',newline='').read()
    x=re.sub(r'/\*bkn\*/.*?/\*bkn1\*/','',x,flags=re.S);x=re.sub(r'/\*bkb0\*/.*?/\*bkb1\*/\n?','',x,flags=re.S);x=re.sub(r'<style id="khbkban">.*?</style>','',x,flags=re.S)
    assert x.count('const NEWS=[')==1 and x.count('function ntGo(i){')==1,f
    if I:x=x.replace('const NEWS=[','const NEWS=[/*bkn*/'+I+',/*bkn1*/',1)
    x=x.replace('function ntGo(i){',BAN+'function ntGo(i){',1)
    x=x.replace('</head>',CSS+'</head>',1)
    open(p,'w',encoding='utf-8',newline='').write(x);print('news',f)
# العبارات الإنجليزية تترجم للفرنسية والإندونيسية في adult.json
A=D+'/i18n/adult.json';ad=json.load(open(A,encoding='utf-8'))
FR=dict(mt='Qira’at mutawatir',sh='Qira’at shadh',tw='Tawjih',rs='Rasm',db='Dabt',fw='Fawasil',tr='Biographies',th='Tahrirat',tj='Tajwid',lg='Langue arabe',tm='Traductions du sens')
ID=dict(mt='Qiraat mutawatir',sh='Qiraat syadz',tw='Tawjih',rs='Rasm',db='Dabt',fw='Fawasil',tr='Biografi',th='Tahrirat',tj='Tajwid',lg='Bahasa Arab',tm='Terjemahan makna')
FR.update(nf='Les dix voies de Nafi‘',wq='L’arrêt et la reprise',tk='Histoire du Mushaf',tz='Divisions du Coran',al='Les qira’at et les autres sciences',dm='Réponses aux objections sur les qira’at')
ID.update(nf='Sepuluh jalur Nafi‘',wq='Waqaf dan ibtida',tk='Sejarah mushaf',tz='Pembagian Al-Quran',al='Qiraat dan ilmu lain',dm='Menjawab tuduhan terhadap qiraat')
ch=0
for b in BK:
    if not b.get('new'):continue
    if b.get('nt'):
        if ad.get(b['nt']['en'])!=[b['nt']['fr'],b['nt']['id']]:ad[b['nt']['en']]=[b['nt']['fr'],b['nt']['id']];ch=1
        continue
    en=TX['en'](SEC['en'][b['s']],b['t']['en'],b.get('lesson'))
    tf=ad.get(b['t']['en'],[b['t']['en']]*2)
    fr=f'{tf[0]} : '+('nouvelle leçon interactive dans' if b.get('lesson') else 'nouveau livre dans')+f' « {FR[b["s"]]} ». '+('Touchez pour commencer.' if b.get('lesson') else 'Touchez pour l’ouvrir.')
    idt=f'{tf[1]}: '+('pelajaran interaktif baru di' if b.get('lesson') else 'buku baru di')+f' “{ID[b["s"]]}”. '+('Ketuk untuk mulai.' if b.get('lesson') else 'Ketuk untuk membukanya.')
    if ad.get(en)!=[fr,idt]:ad[en]=[fr,idt];ch=1
if ad.get('New book')!=['Nouveau livre','Buku baru']:ad['New book']=['Nouveau livre','Buku baru'];ch=1
if ch:json.dump(ad,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=0);print('adult.json updated')
