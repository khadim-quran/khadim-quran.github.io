# -*- coding: utf-8 -*-
"""«المكتبة»: أقسام الكتب العشرة (طلب الشيخ، 25 و26 ديسمبر 2026)، وفي كل قسم المنظومات ثم المنثورات.
python3 _build/books/books_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)
كتاب جديد = عنصر في books.json: {"s":"tw","t":{"ar":"…","en":"…","ur":"…"},"d":{"ar":"…","en":"…","ur":"…"},"url":"books/x.pdf"}
«lesson»:true = الكتاب درس تفاعلي (صفحة في books/، مثل books/istifham.html يبنيها _build/books/istifham/build.py) يُفتح في نفس النافذة بزر «ابدأ الدرس».
s (بترتيب الشيخ، 31 ديسمبر): tj التجويد، mt المتواترة، sh الشاذة، nf العشر النافعية، th التحريرات، tw توجيه القراءات، wq الوقف والابتداء، rs رسم المصحف، db ضبط المصحف، fw الفواصل القرآنية، tr التراجم، tk تاريخ المصحف، tz تجزئة القرآن الكريم، al علاقة القراءات بغيرها من العلوم، dm دفع المطاعن عن القراءات، lg اللغة، tm ترجمات المعاني (بلا منظوم ومنثور). p: n منظوم، m منثور (لازم). "e" بيان الطبعة و"eb" المختصر على البطاقة (شارة خضراء)، و"nl" و"en" الاسم والطبعة بلغة الكتاب من غلافه، و"tr":true المؤلف مترجم. "mine":true = من إعداد الشيخ مصطفى، فيظهر في «كتب الشيخ مصطفى» وفي قسمه. القسم الفاضي يظهر «قريبًا» وحده.
مرجع PDF على جوجل درايف: "a" اسم المؤلف كاملًا (بالثلاث لغات)، و"drive" رقم الملف: يظهر زر «اقرأ الكتاب» وزر «حمّل الكتاب». الملف لازم يكون «أي شخص لديه الرابط». ملف PDF على الموقع نفسه ("url":"books/x.pdf"): الزرّان يظهران وحدهما. من غير url ولا drive: يظهر «قريبًا».
"c" صورة الغلاف من books/covers/ (اسم الملف من غير .webp، عرض 420): غلاف الكتاب على النت، ولو مفيش فأول صفحة من الملف؛ ومن غيرها يظهر غلاف ملوّن بلون القسم. "h" الاسم المختصر على الغلاف الملوّن، و"o" هدف الكتاب، و"w" عن المؤلف، و"dl":true رابط تحميل خارجي وحده.
قاعدة الشيخ: اسم الكتاب كاملًا واسم المؤلف كاملًا دائمًا."""
import sys,os,re,json
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));BK=json.load(open(D+'/books.json',encoding='utf-8'))
for _b in BK:
    _u=_b.get('url','')
    if _u.startswith('http'):print('تنبيه: رابط خارج الموقع في كتاب',_b.get('c') or _b['t']['ar'],'->',_u,'(القاعدة: التحميل من books/ أو جوجل درايف د. إسلام فقط)')
I=dict(mt='<path d="M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zM12 6v14"/>',
 sh='<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9.500 12h6M9.500 16h4"/>',
 tw='<circle cx="12" cy="12" r="9"/><path d="M15.500 8.500l-2 5-5 2 2-5z"/>',
 rs='<path d="M4 20l1.200-4.500L16.500 4.200a2 2 0 0 1 3 3L8.500 18.700z"/><path d="M14.500 6.300l3 3"/>',
 db='<path d="M4 17c2.500 2.500 13.500 2.500 16 0v-4"/><path d="M8 6l5-2M8 10l5-2"/><circle cx="17" cy="7" r="1.800"/>',
 fw='<circle cx="12" cy="12" r="5"/><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.600 5.600l2.900 2.900M15.500 15.500l2.900 2.900M18.400 5.600l-2.900 2.900M8.500 15.500l-2.900 2.900"/>',
 tr='<circle cx="12" cy="8" r="4"/><path d="M4 21c.6-5 3.700-7.500 8-7.500s7.400 2.500 8 7.500"/>',
 th='<path d="M6 3v7a4 4 0 0 0 4 4h8M6 10v11"/><path d="M15 11l3 3-3 3"/>',
 tj='<path d="M5 9.500v5h3.500L13 18V6L8.500 9.500z"/><path d="M16 9.500a4 4 0 0 1 0 5M18.500 7a7.500 7.500 0 0 1 0 10"/>',
 lg='<path d="M4 5h16v11H11l-4 4v-4H4z"/><path d="M8 9h8M8 12.500h5"/>',
 nf='<path d="M12 3v18M12 7l-6 4M12 7l6 4M12 13l-5 3M12 13l5 3"/>',
 wq='<rect x="7" y="5" width="3.500" height="14" rx="1"/><path d="M14 5l6 7-6 7z"/>',
 tk='<path d="M12 7v5l3 2"/><circle cx="12" cy="12" r="9"/>',
 tz='<circle cx="12" cy="12" r="9"/><path d="M12 3v18M3 12h18"/>',
 al='<circle cx="8" cy="8" r="3.500"/><circle cx="16" cy="16" r="3.500"/><path d="M10.500 10.500l3 3"/>',
 dm='<path d="M12 3l7 3v5.500c0 4.500-3 7.700-7 9.500-4-1.800-7-5-7-9.500V6z"/>',
 tm='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.800 2.600 4 5.600 4 9s-1.200 6.400-4 9c-2.800-2.600-4-5.600-4-9s1.200-6.400 4-9z"/>')
L={'index.html':('ar',dict(all='كُلُّ الْكُتُب',trb='تَرْجَمَة',n='17 قِسْمًا',sec='كُلُّ الْأَقْسَام',mine='كُتُبُ الشَّيْخِ مُصْطَفَى',mined='كُتُبٌ مِنْ إِعْدَادِ الشَّيْخِ مُصْطَفَى فَتْحِي صَقْر، وَكُلُّ كِتَابٍ مِنْهَا فِي قِسْمِهِ أَيْضًا.',prep='إِعْدَاد',nz='كُتُبُ الْمَنْظُومَات',nzd='الْمَنْظُومَاتُ وَالْمُتُونُ الشِّعْرِيَّة',nt='كُتُبُ الْمَنْثُورَات',ntd='الْمُتُونُ النَّثْرِيَّةُ وَالشُّرُوحُ وَالْحَوَاشِي وَالْمُخْتَصَرَاتُ وَالْأَبْحَاث',soon='قَرِيبًا',open='اقْرَأِ الْكِتَاب',down='حَمِّلْ PDF',goal='هَدَفُ الْكِتَاب',auth='عَنِ الْمُؤَلِّف',by='الْمُؤَلِّف',close='إِغْلَاق',view='طَرِيقَةُ الْعَرْض',vs=dict(g='أَغْلِفَة',l='قَائِمَة',c='بِطَاقَات'),mq='اقْرَأْ فِي الْمُصْحَف',rv='تَحْتَ الْمُرَاجَعَة',mt='سَمِّعِ الْمَتْن',lesson='ابْدَأِ الدَّرْس',read='اقْرَأْ هُنَا',rw='الْقِرَاءَةُ هُنَا أَفْضَل: قَلَمٌ وَتَظْلِيلٌ وَعَلَامَاتٌ وَمُلَاحَظَاتٌ مَكْتُوبَةٌ وَصَوْتِيَّة، وَكُلُّ مَا تَكْتُبُهُ مَحْفُوظٌ عَلَى جِهَازِك.',nw='جَدِيد',c=['كِتَابٌ وَاحِد','كِتَابَان','%n كُتُب','%n كِتَابًا'],intro='كُلُّ كِتَابٍ يَنْزِلُ فِي قِسْمِهِ أَوَّلَ بِأَوَّلَ بِإِذْنِ الله.'),
 dict(tj=('التَّجْوِيد','أَحْكَامُ التِّلَاوَةِ وَمَخَارِجُ الْحُرُوفِ وَصِفَاتُهَا'),
 mt=('الْقِرَاءَاتُ الْمُتَوَاتِرَة','الْقِرَاءَاتُ الْعَشْرُ مِنَ الشَّاطِبِيَّةِ وَالدُّرَّةِ وَالطَّيِّبَة'),
 sh=('الْقِرَاءَاتُ الشَّاذَّة','مَا رُوِيَ خَارِجَ الْقِرَاءَاتِ الْعَشْرِ الْمُتَوَاتِرَة'),
 nf=('الْعَشْرُ النَّافِعِيَّة','الطُّرُقُ الْعَشْرُ عَنِ الْإِمَامِ نَافِعٍ مِنْ رِوَايَتَيْ قَالُونَ وَوَرْش'),
 th=('التَّحْرِيرَات','تَنْقِيحُ أَوْجُهِ الْقِرَاءَاتِ وَنِسْبَتُهَا إِلَى طُرُقِهَا'),
 tw=('تَوْجِيهُ الْقِرَاءَات','وَجْهُ كُلِّ قِرَاءَةٍ فِي اللُّغَةِ وَالْمَعْنَى'),
 wq=('الْوَقْفُ وَالِابْتِدَاء','أَيْنَ يَقِفُ الْقَارِئُ وَمِنْ أَيْنَ يَبْدَأ'),
 rs=('رَسْمُ الْمُصْحَف','كِتَابَةُ كَلِمَاتِ الْمُصْحَفِ بِالرَّسْمِ الْعُثْمَانِيّ'),
 db=('ضَبْطُ الْمُصْحَف','عَلَامَاتُ الْمُصْحَف: الْحَرَكَاتُ وَالسُّكُونُ وَالشَّدَّةُ وَالْمَدّ'),
 fw=('الْفَوَاصِلُ الْقُرْآنِيَّة','رُؤُوسُ الْآيِ وَعَدُّهَا'),
 tr=('التَّرَاجِم','سِيَرُ الْقُرَّاءِ وَالرُّوَاة'),
 tk=('تَارِيخُ الْمُصْحَف','جَمْعُ الْقُرْآنِ وَكِتَابَةُ الْمَصَاحِفِ عَبْرَ الْقُرُون'),
 tz=('تَجْزِئَةُ الْقُرْآنِ الْكَرِيم','الْأَجْزَاءُ وَالْأَحْزَابُ وَالْأَرْبَاعُ وَالْأَعْشَار'),
 al=('عَلَاقَةُ الْقِرَاءَاتِ بِغَيْرِهَا مِنَ الْعُلُوم','الْقِرَاءَاتُ وَالتَّفْسِيرُ وَالْفِقْهُ وَالْعَقِيدَةُ وَاللُّغَة'),
 dm=('دَفْعُ الْمَطَاعِنِ عَنِ الْقِرَاءَات','الرَّدُّ عَلَى الشُّبُهَاتِ الْمُثَارَةِ حَوْلَ الْقِرَاءَات'),
 lg=('اللُّغَة','النَّحْوُ وَالصَّرْفُ وَمَعَانِي الْكَلِمَات'),
 tm=('تَرْجَمَاتُ الْمَعَانِي','الْقُرْآنُ الْكَرِيمُ وَتَرْجَمَةُ مَعَانِيهِ بِلُغَاتٍ أُخْرَى')))
,'en.html':('en',dict(all='All books',trb='Translated by',n='17 sections',sec='All sections',mine='Sheikh Mustafa’s books',mined='Books prepared by Sheikh Mustafa Fathi Saqr. Each one is also in its own section.',prep='Prepared by',nz='Books in verse',nzd='Poems and rhymed texts',nt='Books in prose',ntd='Prose texts, commentaries, notes, summaries and studies',soon='Soon',open='Read the book',down='Download PDF',goal='Purpose of the book',auth='About the author',by='Author',close='Close',view='View',vs=dict(g='Covers',l='List',c='Cards'),mq='Read in the Mushaf',rv='Under review',mt='Recite this poem',lesson='Start the lesson',read='Read here',rw='Better to read here: pen, highlighter, marks, written notes and voice notes. Everything you write is saved on your device.',nw='New',c=['1 book','%n books','%n books','%n books'],intro='Each book will be added to its section as it is completed, in sha Allah.'),
 dict(tj=('Tajwid','The rules of recitation, and the articulation and qualities of the letters'),
 mt=('Mutawatir Qira’at','The ten Qira’at through al-Shatibiyyah, al-Durrah and al-Tayyibah'),
 sh=('Shadh Qira’at','Readings transmitted outside the ten mutawatir Qira’at'),
 nf=('The Ten Routes of Nafi‘','The ten routes from Imam Nafi‘ through Qalun and Warsh'),
 th=('Tahrirat','Verifying the ways of recitation and tracing each to its route'),
 tw=('Tawjih of the Qira’at','The basis of each reading in language and meaning'),
 wq=('Stopping and starting','Where the reciter stops and where he starts again'),
 rs=('Rasm of the Mushaf','How the words of the Mushaf are written in the Uthmani script'),
 db=('Dabt of the Mushaf','The signs of the Mushaf: vowels, sukun, shaddah and madd'),
 fw=('Quranic Fawasil','Verse endings and how they are counted'),
 tr=('Biographies','The lives of the reciters and transmitters'),
 tk=('History of the Mushaf','How the Quran was gathered and the Mushaf written over the centuries'),
 tz=('Divisions of the Quran','Juz’, hizb, quarters and tenths'),
 al=('The Qira’at and other sciences','The Qira’at with tafsir, fiqh, creed and language'),
 dm=('Answering objections to the Qira’at','Replies to doubts raised about the Qira’at'),
 lg=('Arabic language','Grammar, morphology and the meanings of words'),
 tm=('Translations of the meanings','The Noble Quran with its meanings in other languages')))
,'ur.html':('ur',dict(all='تمام کتابیں',trb='ترجمہ',n='17 حصے',sec='تمام حصے',mine='شیخ مصطفی کی کتابیں',mined='شیخ مصطفی فتحی صقر کی تیار کردہ کتابیں۔ ہر کتاب اپنے حصے میں بھی موجود ہے۔',prep='تیاری',nz='منظوم کتابیں',nzd='نظمیں اور شعری متون',nt='نثری کتابیں',ntd='نثری متون، شروح، حواشی، مختصرات اور تحقیقات',soon='جلد',open='کتاب پڑھیں',down='PDF ڈاؤن لوڈ',goal='کتاب کا مقصد',auth='مصنف کا تعارف',by='مصنف',close='بند کریں',view='ترتیب',vs=dict(g='سرورق',l='فہرست',c='کارڈ'),mq='مصحف میں پڑھیں',rv='زیرِ نظر ثانی',mt='متن زبانی سنائیں',lesson='سبق شروع کریں',read='یہاں پڑھیں',rw='یہاں پڑھنا بہتر ہے: قلم، نمایاں کرنا، نشانات، تحریری اور صوتی نوٹس، اور آپ کا لکھا سب آپ کے آلے پر محفوظ رہتا ہے۔',nw='نیا',c=['1 کتاب','%n کتابیں','%n کتابیں','%n کتابیں'],intro='ہر کتاب مکمل ہوتے ہی اپنے حصے میں شامل ہوگی، ان شاء اللہ۔'),
 dict(tj=('تجوید','تلاوت کے احکام، حروف کے مخارج اور صفات'),
 mt=('قراءاتِ متواترہ','شاطبیہ، درہ اور طیبہ کے طریق سے دس قراءات'),
 sh=('قراءاتِ شاذہ','دس متواتر قراءات کے علاوہ مروی قراءات'),
 nf=('العشر النافعیہ','امام نافع سے قالون اور ورش کی روایتوں کے دس طرق'),
 th=('تحریرات','قراءات کی وجوہ کی تنقیح اور طرق کی طرف نسبت'),
 tw=('توجیہِ قراءات','ہر قراءت کی لغوی اور معنوی وجہ'),
 wq=('وقف و ابتدا','قاری کہاں رکے اور کہاں سے شروع کرے'),
 rs=('رسمِ مصحف','رسمِ عثمانی میں مصحف کے کلمات کی کتابت'),
 db=('ضبطِ مصحف','مصحف کی علامات: حرکات، سکون، شد اور مد'),
 fw=('فواصلِ قرآنیہ','آیات کے اختتام اور ان کی گنتی'),
 tr=('تراجم','قراء اور راویوں کے حالات'),
 tk=('تاریخِ مصحف','قرآن کی جمع و تدوین اور مصاحف کی کتابت کی تاریخ'),
 tz=('تجزئۂ قرآن کریم','پارے، احزاب، ارباع اور اعشار'),
 al=('قراءات اور دیگر علوم','قراءات کا تفسیر، فقہ، عقیدہ اور لغت سے تعلق'),
 dm=('قراءات پر اعتراضات کا جواب','قراءات کے بارے میں شبہات کا رد'),
 lg=('زبان','نحو، صرف اور کلمات کے معانی'),
 tm=('تراجمِ معانی','قرآن کریم مع ترجمۂ معانی، دیگر زبانوں میں')))}
CSS='''html body .bknew{all:unset;display:inline-flex!important;align-items:center;gap:3px;width:auto!important;height:auto!important;margin:0 0 0 0;margin-inline-start:6px;padding:1px 9px 1px 7px!important;border-radius:20px!important;vertical-align:middle;font:700 13px/1.5 "SheikhText","Amiri",sans-serif!important;color:#4a3408!important;background:linear-gradient(180deg,#fff1c4,#e2c27a 55%,#c49a45)!important;border:1px solid #a8843c!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 2px 5px -2px rgba(90,60,10,.55)!important;white-space:nowrap;flex:none!important;position:static!important}
html body .bknew svg{all:unset;display:block!important;width:13px!important;height:13px!important;flex:none!important;fill:#fffbea!important;stroke:#8a6420!important;stroke-width:1.4!important;stroke-linejoin:round}
html body .hxb [data-k] .bknew{margin-inline-start:4px;font-size:11.5px!important;padding:0 7px 0 5px!important}html body .hxb .hrm .bknew{align-self:flex-start;margin:2px 0 0}
html body .top.bktop{display:flex!important;flex-wrap:nowrap!important;align-items:center;gap:8px}html body .top.bktop .home{display:none!important}html body .top.bktop h2{order:0!important;flex:1 1 auto!important;width:auto!important;min-width:0;margin:0!important;text-align:center!important}html body .top.bktop .pill{order:0!important;flex:none}
@media(max-width:480px){html:not([lang=ar]):not([lang=ur]) body .top.bktop{flex-wrap:wrap!important}html:not([lang=ar]):not([lang=ur]) body .top.bktop h2{order:9!important;flex:1 0 100%!important}}
.bksg{display:grid;grid-template-columns:1fr 1fr;gap:4px;margin:0 0 14px;padding:4px;border:1.5px solid var(--gold);border-radius:17px}.bksg button{min-height:46px;padding:4px 6px;border:0;border-radius:13px;background:none;color:var(--green);font:700 17.5px/1.4 "SheikhText","Amiri",serif;cursor:pointer}.bksg [aria-pressed=true]{background:linear-gradient(180deg,#823642,#5c222b);color:#fdf1d3}
.bktl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;margin:0 0 22px}.bktl button{display:flex;align-items:center;gap:7px;min-width:0;min-height:62px;padding:7px 8px;border:1.5px solid #d3b272;border-radius:16px;background:linear-gradient(170deg,#84343f,#561f29);color:#fff3dc;text-align:start;cursor:pointer;box-shadow:0 7px 12px -9px #000a}.bktl i{flex:none;display:grid;place-items:center;width:27px;height:34px;color:#f3cf7a}.bktl svg{width:26px;height:26px}.bktl span{min-width:0}.bktl b{display:block;font:700 clamp(15px,4.25vw,18px)/1.35 "SheikhText","Amiri",serif}.bktl small{display:block;font:700 14px/1.4 "SheikhText","Amiri",serif;color:#f0cd7c}
.bktl .no{background:color-mix(in srgb,var(--gold) 9%,var(--paper));border-style:dashed;color:var(--green);box-shadow:none}.bktl .no i{color:var(--gold)}.bktl .no small{color:var(--mute)}
.bksg button:focus-visible,.bktl button:focus-visible,.bkvs button:focus-visible{outline:3px solid var(--gold);outline-offset:1px}@media(min-width:760px){.bktl{grid-template-columns:repeat(5,minmax(0,1fr))}}
.bkh.sc{padding:12px 16px 0}.bkml{display:flex;flex-wrap:wrap;gap:8px;margin:0 12px 16px}.bkml span{flex:1 1 100%;font-size:16px}.bkml .btn{text-decoration:none!important;min-height:44px;flex:1 1 0;margin:0!important;min-width:0}.bkg{margin:0 0 24px}.bkg h3,.bkha h3{margin:0;font:700 23px/1.4 "SheikhText","Amiri",serif;color:var(--green)}.bkha h3{flex:1}.bkg>p{margin:0 0 12px;font-size:15.5px;line-height:1.6;color:var(--mute)}.bkg>.bkem{margin:0;padding:15px;border:1.5px dashed var(--gold);border-radius:15px;text-align:center;font-size:17px}
.bksc{display:inline-block;padding:1px 10px;border:1px solid color-mix(in srgb,var(--gold) 70%,transparent);border-radius:20px;font:700 13.5px/1.6 "SheikhText","Amiri",serif;color:var(--green)}.bkso{font:700 14px/1.6 "SheikhText","Amiri",serif;font-style:normal;color:var(--mute)}html body .bka.me small{display:inline!important;font:inherit}.bka.me{display:block!important}.bkb.so .bkv{opacity:.82}.bkrv{display:inline-block;align-self:center;width:fit-content;margin:4px auto;padding:1px 12px;border:1px solid #d9b765;border-radius:20px;background:#fbf0d3;color:#7a5310;font:700 14px/1.7 "SheikhText","Amiri",serif;font-style:normal}
.bkh{display:flex;align-items:center;gap:10px;margin:0 0 12px}.bkh p{flex:1;margin:0;font-size:15.5px;line-height:1.6;color:var(--mute)}.bkh.no .bkvs{display:none}.bkh.no p{text-align:center}
.bkvs{flex:none;display:flex;gap:2px;padding:3px;border:1px solid var(--gold);border-radius:13px}.bkvs button{display:grid;place-items:center;width:42px;height:42px;padding:0;border:0;border-radius:10px;background:none;color:var(--mute);cursor:pointer}.bkvs svg{width:20px;height:20px}.bkvs [aria-pressed=true]{background:#6a2a33;color:#fdf1d3}
.bke{display:flex;flex-direction:column;align-items:center;gap:6px;padding:26px 16px;border:1.5px dashed var(--gold);border-radius:16px;text-align:center}.bke svg{width:46px;height:46px;color:var(--gold)}.bke b{font:700 21px/1.4 "SheikhText","Amiri",serif;color:var(--green)}.bke p{margin:0;font-size:16px;line-height:1.7;color:var(--mute)}
.bkl{display:grid;gap:12px}.bkl[data-v=g]{grid-template-columns:repeat(2,minmax(0,1fr))}@media(min-width:760px){.bkl[data-v=g]{grid-template-columns:repeat(4,minmax(0,1fr))}}
.bkb{display:flex;flex-direction:column;align-items:center;gap:12px;width:100%;box-sizing:border-box;padding:14px;border:1.5px solid var(--gold);border-radius:16px;background:var(--paper);color:inherit;font:inherit;text-align:center;box-shadow:var(--sh)}button.bkb{cursor:pointer}
.bkx{display:flex;flex-direction:column;align-items:center;gap:7px;width:100%;min-width:0}.bkx>b{font:700 21px/1.45 "SheikhText","Amiri",serif;color:var(--green)}.bkx p{margin:0;font-size:16px;line-height:1.75;color:var(--mute)}
.bkv{flex:none;display:grid;place-items:center;width:104px;aspect-ratio:3/4;padding:9px;box-sizing:border-box;border-radius:9px;background:var(--c,#6a2a33);box-shadow:inset 0 0 0 4px var(--c,#6a2a33),inset 0 0 0 5px #d9b566,0 5px 10px -4px rgba(0,0,0,.5);color:#f3d999;font:700 18px/1.5 "SheikhText","Amiri",serif;text-align:center;overflow:hidden}
.bkl[data-v=l] .bkb{flex-direction:row;padding:10px 12px;text-align:start}.bkl[data-v=l] .bkx,.bkl[data-v=l] .bka{align-items:flex-start}.bkl[data-v=l] .bkx{gap:2px}.bkl[data-v=l] .bkv{width:42px;padding:0;box-shadow:inset 0 0 0 2px var(--c,#6a2a33),inset 0 0 0 3px #d9b566}.bkl[data-v=l] .bkv span{display:none}.bkl[data-v=l] .bkx>b{font-size:18px}.bkl[data-v=l] .bka{font-size:15px}.bkl:not([data-v=c]) .bka small{display:none}.bkl[data-v=g] .bkx>b{font-size:17px}.bkl[data-v=g] .bka{font-size:14.5px}
.bkd{position:relative;display:flex;flex-direction:column;align-items:center;gap:14px;width:min(420px,92vw);max-height:86vh;overflow:auto;box-sizing:border-box;padding:22px 18px;border:1.5px solid var(--gold);border-radius:18px;background:var(--paper);text-align:center}.bkcl{position:absolute;top:10px;inset-inline-end:10px}
.bkv[data-h="1"]{--c:#4a3a63}.bkv[data-h="2"]{--c:#1f4f5e}.bkv[data-h="3"]{--c:#6b4a1c}.bkv[data-h="4"]{--c:#2d5a3d}.bkv[data-h="5"]{--c:#7a4320}.bkv[data-h="6"]{--c:#34466e}.bkv[data-h="7"]{--c:#23594f}.bkv[data-h="8"]{--c:#7a2f55}.bkv[data-h="9"]{--c:#3a5a24}.bkl[data-v=g] .bkv:not(.im){width:100%;max-width:190px;aspect-ratio:5/7;font-size:22px;padding:16px}
.bkv.im,.bkl[data-v=l] .bkv.im{width:150px;aspect-ratio:5/7;padding:0;background:none;box-shadow:none;border-radius:0;overflow:visible;display:flex;align-items:flex-end;justify-content:center}.bkl[data-v=l] .bkv.im{width:64px}.bkv.im{position:relative}.bkv.im img{position:absolute;bottom:0;left:50%;translate:-50% 0;display:block;width:auto;height:auto;max-width:100%;max-height:100%;border-radius:3px 6px 6px 3px;box-shadow:0 0 0 1px rgba(60,40,10,.18),0 10px 16px -7px rgba(40,25,5,.6),0 2px 4px rgba(40,25,5,.25)}
.bkl[data-v=g]{gap:22px 14px}.bkl[data-v=g] .bkb{padding:0;border:0;background:none;box-shadow:none;border-radius:8px;gap:10px;justify-content:flex-start}.bkl[data-v=g] .bkv.im{width:100%;max-width:190px}.bkl[data-v=g] .bkx{gap:2px}.bkl[data-v=g] .bkb:active img{transform:scale(.97)}.bkb:focus-visible{outline:3px solid var(--gold);outline-offset:4px}
html:not([lang=ar]):not([lang=ur]) .bkv{font-size:12px;line-height:1.4;padding:8px}
.bkn{width:100%;padding-top:10px;border-top:1px solid color-mix(in srgb,var(--gold) 45%,transparent);text-align:start}.bkn h4{margin:0 0 3px;font:700 17px/1.5 "SheikhText","Amiri",serif;color:var(--green)}.bkr .btn svg{width:22px;height:22px;flex:none}.bkr .btn{display:inline-flex;align-items:center;justify-content:center;gap:7px}.bkr .btn{flex:1 1 auto!important;max-width:none!important;white-space:nowrap}
.bkr .bkrw{flex:1 0 100%;margin:0;padding:9px 12px;border-radius:13px;background:color-mix(in srgb,var(--gold) 15%,var(--paper));color:var(--ink);font-size:16px;line-height:1.65}
.bks{font:700 16px/1.4 "SheikhText","Amiri",serif;color:var(--gold);border:1px solid var(--gold);border-radius:20px;padding:4px 22px}
.bka{display:flex;flex-direction:column;align-items:center;gap:4px;font:700 18px/1.5 "SheikhText","Amiri",serif;color:#6a2a33}.bkedl{display:block;font:13px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--mute,#6f6a60);margin-top:2px}:root:is([data-theme=dark],[data-theme=green]) .bka{color:var(--gold2,#e9cf8f)}.bkr{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;width:100%;margin-top:6px}.bkr .btn{flex:1 1 110px;padding-inline:8px;text-decoration:none;max-width:240px;margin:0}
.bknl{display:block;font:600 16px/1.5 "Noto Sans Devanagari","Kohinoor Devanagari",Mangal,system-ui,sans-serif;color:var(--ink)}
.bkeb,.bked{display:inline-flex;align-items:center;gap:6px;border-radius:14px;background:#1d5a3c;color:#fdf1d3;font:700 14px/1.45 "SheikhText","Amiri",system-ui,serif}.bkeb{padding:3px 11px 3px 9px}.bkeb svg{flex:none;width:16px;height:16px;color:#f0cd7c}.bked{box-sizing:border-box;width:100%;padding:10px 13px;gap:10px;font-size:17px;line-height:1.6;text-align:start}.bked svg{flex:none;width:30px;height:30px;color:#f0cd7c}.bked bdi{display:block;font:600 14.5px/1.5 "Noto Sans Devanagari","Kohinoor Devanagari",Mangal,system-ui,sans-serif}
html body .hxb [data-k] .bkcn{display:inline-grid;place-items:center;min-width:20px;height:20px;margin-inline-start:6px;padding:0 5px;border-radius:10px;background:#fdf1d3;color:#6a2a33;font:700 12.5px/1 system-ui,sans-serif;font-style:normal;vertical-align:middle;box-shadow:inset 0 0 0 1px #c49a45}'''
pf=lambda b:b.get('pdf') or b.get('url','')  # درس تفاعلي ومعه ملف الكتاب: "pdf" في books.json
hosted=lambda b:pf(b).startswith('books/') and pf(b).endswith('.pdf')
def js(lg,u,sec):
    q=lambda s:json.dumps(s,ensure_ascii=False)
    A=','.join('{k:%s,t:%s,d:%s,i:%s}'%(q(k),q(v[0]),q(v[1]),q(I[k])) for k,v in sec.items())
    B=','.join('{s:%s,t:%s,d:%s,u:%s,l:%d,n:%s,a:%s,g:%s,h:%s,o:%s,w:%s,c:%s,p:%s,m:%d,r:%s,e:%s,eb:%s,nl:%s,en:%s,tr:%d,q:%s,ed:%s}'%(q(b['s']),q(b['t'][lg]),q(b.get('d',{}).get(lg,'')),q(b.get('url') or ('https://drive.google.com/file/d/%s/view'%b['drive'] if b.get('drive') else '')),1 if b.get('lesson') else 0,q(b.get('new','')),q(b.get('a',{}).get(lg,'')),q('https://drive.google.com/uc?export=download&id='+b['drive'] if b.get('drive') else pf(b) if pf(b).endswith('.pdf') or b.get('dl') else ''),q(b.get('h',{}).get(lg,'')),q(b.get('o',{}).get(lg,'')),q(b.get('w',{}).get(lg,'')),q('books/covers/'+b['c']+'.webp' if b.get('c') else ''),q(b['p']),1 if b.get('mine') else 0,q('book.html?b='+pf(b)[6:-4] if hosted(b) else ''),q(b.get('e',{}).get(lg,'')),q(b.get('eb',{}).get(lg,'')),q(b.get('nl','')),q(b.get('en','')),1 if b.get('tr') else 0,q(({'ar':'mushaf.html','en':'mushaf-en.html','ur':'mushaf-ur.html'}[lg]+'?tr='+b['q']) if b.get('q') else ''),q(b.get('ed',{}).get(lg,''))) for b in BK)
    return '''/*books0*/const BKU={trb:%s,sec:%s,mine:%s,mined:%s,prep:%s,nz:%s,nzd:%s,nt:%s,ntd:%s,all:%s,n:%s,soon:%s,open:%s,down:%s,goal:%s,auth:%s,by:%s,close:%s,view:%s,vs:%s,ml:%s,mq:%s,rv:%s,mt:%s,lesson:%s,read:%s,rw:%s,nw:%s,c:%s,intro:%s};const bkCnt=n=>BKU.c[n===1?0:n===2?1:n<=10?2:3].replace('%%n',AR(n));const BKS=[%s],BKL=[%s];
// طريقة عرض الكتب يختارها الطالب وتتحفظ على جهازه: g مربعات، l قائمة، c بطاقات كبيرة بالتعريف
const BKVK='khadim-books-view',BKVI={g:'<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',l:'<path d="M4 6h16M4 12h16M4 18h16"/>',c:'<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/>'};
// روابط من صفحة الكتاب: #lib أو #lib=قسم يفتح المكتبة، و#test يفتح «اختبر نفسك»
{const f=()=>{const m=location.hash.match(/^#(lib|test)(?:=(\w+))?$/);if(!m)return;history.replaceState(null,'',location.pathname+location.search);window.khDeep=1;setTimeout(()=>m[1]==='lib'?booksSec(m[2]||'all'):quranHome(),60)};if(/^#(lib|test)/.test(location.hash))window.khDeep=1;addEventListener('hashchange',f);setTimeout(f,0)}
let bkV='g';try{const v=localStorage.getItem(BKVK);if(BKVI[v])bkV=v}catch(e){}
const bkCov=b=>b.c?`<span class="bkv im" aria-hidden="true"><img src="${b.c}" alt="" decoding="async"></span>`:`<span class="bkv" data-h="${BKS.findIndex(s=>s.k===b.s)}" aria-hidden="true"><span>${b.h||b.t}</span></span>`,bkBy=b=>b.a?`<span class="bka${b.m?' me':''}">${/^(لل|by |par |karya )/i.test(b.a)?'':`<small>${b.m?BKU.prep:b.tr?BKU.trb:BKU.by}</small> `}${b.a}</span>`:'',
bkMt=b=>{const m=/(durrah|shatibiyyah|tayyibah|tuhfa|jazariyyah)\.webp/.exec(b.c||'');return m?`<a class="btn" href="matn.html?m=${m[1]}">${BKU.mt}</a><small class="bkrv">${BKU.rv}</small>`:''},bkOk=b=>b.u||bkMt(b),bkBtn=b=>`<div class="bkr">${b.q?`<a class="btn" href="${b.q}">${BKU.mq}</a>`:''}${bkMt(b)}${!b.u&&bkMt(b)?'':!b.u?`<small class="bks">${BKU.soon}</small>`:b.l?`<a class="btn" href="${b.u}" data-bku="${b.u}">${BKU.lesson}</a>${b.r?`<a class="btn alt" href="${b.r}" data-bku="${b.u}">${BKU.read}</a><a class="btn alt" href="${b.g}" download data-bku="${b.u}">${BKU.down}</a>`:''}`:b.r?`<p class="bkrw">${BKU.rw}</p><a class="btn" href="${b.r}" data-bku="${b.u}">${BKU.read}</a><a class="btn alt" href="${b.g}" download data-bku="${b.u}">${BKU.down}</a>`:`${b.u===b.g&&!b.u.endsWith('.pdf')?'':`<a class="btn" href="${b.u}" data-bku="${b.u}" target="_blank" rel="noopener">${BKU.open}</a>`}${b.g?`<a class="btn alt" href="${b.g}" download data-bku="${b.u}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M12 11v6M9.500 14.500L12 17l2.500-2.500"/></svg>${BKU.down}</a>`:''}`}</div>`;
// المكتبة (طلب الشيخ، 26 ديسمبر): الأقسام العشرة ظاهرة كلها في صفحة واحدة بلا سحب جانبي، وتحتها أغلفة الكتب. والقسم فيه المنظومات ثم المنثورات. و«كتب الشيخ» اختيار فوق، والكتاب نفسه في قسمه
const bkSl='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5.500c0 4.500-3 7.700-7 9.500-4-1.800-7-5-7-9.500V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/></svg>',bkNl=b=>b.nl?`<bdi class="bknl" lang="ne" dir="ltr">${b.nl}</bdi>`:'',bkEn=b=>b.ed?`<span class="bkedl">${b.ed}</span>`:'',bkEd=b=>b.e?`<div class="bked">${bkSl}<span>${b.e}${b.en?`<bdi lang="ne" dir="ltr">${b.en}</bdi>`:''}</span></div>`:'';
const booksHome=()=>booksSec('all');
function booksSec(k,keep){const S=BKS.find(s=>s.k===k);if(!S&&k!=='me')k='all';
 const ic=p=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`,of=k=>k==='all'?BKL:k==='me'?BKL.filter(b=>b.m):BKL.filter(b=>b.s===k),sn=b=>(BKS.find(s=>s.k===b.s)||{}).t||'';
 const N=BKN(),L=of(k),where=b=>S?'':`<small class="bksc">${sn(b)}</small>`,
 full=b=>`${bkCov(b)}<div class="bkx"><b>${b.t}</b>${bkNl(b)}<small class="bksc">${sn(b)}${b.s==='tm'?'':` · ${b.p==='n'?BKU.nz:BKU.nt}`}</small>${bkEd(b)}${bkBy(b)}${bkEn(b)}<p>${b.d}</p>${b.o?`<div class="bkn"><h4>${BKU.goal}</h4><p>${b.o}</p></div>`:''}${b.w?`<div class="bkn"><h4>${BKU.auth}</h4><p>${b.w}</p></div>`:''}${bkBtn(b)}</div>`,
 card=b=>bkV==='c'?`<article class="bkb">${full(b)}</article>`:`<button class="bkb${bkOk(b)?'':' so'}" data-bi="${BKL.indexOf(b)}" data-bu="${b.u}">${bkCov(b)}<span class="bkx">${where(b)}<b>${b.t}</b>${b.eb?bkNl(b)+`<span class="bkeb">${bkSl}${b.eb}</span>`:bkBy(b)}${bkEn(b)}${N.includes(b)?bkBadge(0):''}${bkOk(b)?bkMt(b)?`<em class="bkrv">${BKU.rv}</em>`:'':`<em class="bkso">${BKU.soon}</em>`}</span></button>`,
 list=A=>`<div class="bkl" data-s="${k}" data-v="${bkV}">${[...A.filter(bkOk),...A.filter(b=>!bkOk(b))].map(card).join('')}</div>`,
 vs=`<div class="bkvs" role="group" aria-label="${BKU.view}">${Object.keys(BKVI).map(v=>`<button data-bv="${v}" aria-label="${BKU.vs[v]}" title="${BKU.vs[v]}" aria-pressed="${v===bkV}">${ic(BKVI[v])}</button>`).join('')}</div>`,
 grp=(t,d,A)=>`<section class="bkg"><h3>${t}</h3><p>${d}</p>${A.length?list(A):`<p class="bkem">${BKU.soon}</p>`}</section>`;
 const seg=`<div class="bksg" role="group">${[['all',BKU.sec],['me',BKU.mine]].map(([q,t])=>`<button data-bs="${q}" aria-pressed="${q===k}">${t}</button>`).join('')}</div>`;
 const body=S?`<div class="bkh sc"><p>${S.d}</p>${L.length?vs:''}</div>${k==='tm'?`<div class="bkml"><span>${BKU.mq}</span>${BKU.ml.map(l=>`<a class="btn" lang="${l[0]}" href="${l[2]}">${l[1]}</a>`).join('')}</div>`+list(L):grp(BKU.nz,BKU.nzd,L.filter(b=>b.p==='n'))+grp(BKU.nt,BKU.ntd,L.filter(b=>b.p!=='n'))}`
  :k==='me'?`${seg}<div class="bkh"><p>${BKU.mined}</p>${vs}</div>${list(L)}`
  :`${seg}<nav class="bktl" aria-label="${BKU.sec}">${BKS.map(s=>{const c=of(s.k).filter(bkOk).length;return `<button data-bs="${s.k}"${c?'':' class="no"'}><i>${ic(s.i)}</i><span><b>${s.t}</b><small>${c?bkCnt(c):BKU.soon}</small></span></button>`}).join('')}</nav><div class="bkh bkha"><h3>${BKU.all}</h3>${vs}</div>${list(L)}`;
 const y=scrollY;app.innerHTML=`<div class="top bktop"><button class="ib" id="bk" aria-label="${TX.back}">${TX.arrow}</button><h2>${S?S.t:TX.books}</h2></div>`+frame(body);
 document.getElementById('bk').onclick=S?()=>booksSec('all'):home;app.querySelectorAll('[data-bs]').forEach(e=>e.onclick=()=>booksSec(e.dataset.bs));
 app.querySelectorAll('[data-bv]').forEach(e=>e.onclick=()=>{bkV=e.dataset.bv;try{localStorage.setItem(BKVK,bkV)}catch(x){}booksSec(k,1)});
 app.querySelectorAll('[data-bi]').forEach(e=>e.onclick=()=>{const b=BKL[+e.dataset.bi],d=document.createElement('div');d.className='dlg';d.innerHTML=`<div class="bkd" role="dialog" aria-modal="true"><button class="ib bkcl" aria-label="${BKU.close}">✕</button>${full(b)}</div>`;document.body.appendChild(d);const q=()=>{d.remove();const n=e.querySelector('.bknew');if(n&&!BKN().includes(b))n.remove();e.focus({preventScroll:true})};d.onclick=x=>{if(x.target===d||x.target.closest('.bkcl'))q()};d.onkeydown=x=>{if(x.key==='Escape')q()};d.querySelector('.bkcl').focus()});
 scrollTo(0,keep?y:0)}
// علامة «جديد» (نجمة دهبية + العدد): الكتاب اللي فيه "new" في books.json، لمدة 60 يومًا، لحد ما الطالب يفتحه (يتحفظ على جهازه)
const BKSEEN='khadim-books-seen',bkSeen=()=>{try{return JSON.parse(localStorage.getItem(BKSEEN)||'[]')}catch(e){return []}};
function BKN(){const s=bkSeen(),t=Date.now();return BKL.filter(b=>b.n&&t-Date.parse(b.n)<5184e6&&!s.includes(b.u))}
const bkBadge=n=>`<span class="bknew"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.8 5.9 6.5.8-4.8 4.5 1.2 6.4L12 17.1l-5.7 3.1 1.2-6.4-4.8-4.5 6.5-.8z"/></svg>${BKU.nw}${n?' '+AR(n):''}</span>`;
function bkMark(){const N=BKN(),by={};N.forEach(b=>by[b.s]=(by[b.s]||0)+1);
 document.querySelectorAll('.bknew').forEach(e=>{if(!N.length)e.remove()});if(!N.length)return;
 const add=(el,n,where)=>{if(!el)return;const has=where==='afterend'?(el.nextElementSibling&&el.nextElementSibling.classList.contains('bknew')):!!el.querySelector(':scope>.bknew');if(!has)el.insertAdjacentHTML(where||'beforeend',bkBadge(n))};
 document.querySelectorAll('.hxb .hrm b').forEach(e=>add(e,N.length,'afterend'));
 document.querySelectorAll('.secs [data-main=b] h3').forEach(e=>add(e,N.length,'afterend'));
 document.querySelectorAll('.hxb [data-k]').forEach(e=>{if(by[e.dataset.k])add(e,by[e.dataset.k])});}
function bkCount(){document.querySelectorAll('.hxb [data-k]').forEach(e=>{const c=BKL.filter(b=>bkOk(b)&&b.s===e.dataset.k).length;if(!c||e.querySelector(':scope>.bkcn'))return;e.insertAdjacentHTML('beforeend',`<em class="bkcn" title="${bkCnt(c)}">${AR(c)}</em>`)})}
new MutationObserver(()=>{bkMark();bkCount()}).observe(document.body,{childList:true,subtree:true});addEventListener('pageshow',bkMark);
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('[data-bku]');if(!a)return;try{const s=bkSeen();if(!s.includes(a.dataset.bku)){s.push(a.dataset.bku);localStorage.setItem(BKSEEN,JSON.stringify(s))}}catch(x){}});
// من فروع البطاقة في الرئيسية: يفتح صفحة الكتب على القسم نفسه
window.khBooks={L:BKS,go:k=>booksSec(k||'all')};window.khSurs=i=>{if(i===undefined)return SURS;useSur(SURS[i]);surHome()};/*books1*/
'''%(*[q(u[z]) for z in('trb','sec','mine','mined','prep','nz','nzd','nt','ntd')],q(u['all']),q(u['n']),q(u['soon']),q(u['open']),q(u['down']),q(u['goal']),q(u['auth']),q(u['by']),q(u['close']),q(u['view']),q(u['vs']),q([[l['id'],l['name'],{'ar':'mushaf.html','en':'mushaf-en.html','ur':'mushaf-ur.html'}[lg]+'?tr='+l['id']] for l in json.load(open(S+'/_build/tr/langs.json',encoding='utf-8'))]),q(u['mq']),q(u['rv']),q(u['mt']),q(u['lesson']),q(u['read']),q(u['rw']),q(u['nw']),q(u['c']),q(u['intro']),A,B)
for f,(lg,u,sec) in L.items():
    p=S+'/'+f;x=open(p,encoding='utf-8',newline='').read()
    def r(a,b):
        global x
        if b in x: return
        assert x.count(a)==1,(f,x.count(a),a);x=x.replace(a,b)
    x=re.sub(r'/\*books0\*/.*?/\*books1\*/\n','',x,flags=re.S);x=re.sub('<style id="bkcss">.*?</style>','',x,flags=re.S)
    k=x.index('function quranHome(){');x=x[:k]+js(lg,u,sec)+x[k:]
    k=x.index('</head>');x=x[:k]+'<style id="bkcss">'+CSS+'</style>'+x[k:]
    r('soon(TX.n[1],TX.books,TX.booksd)','`<button class="sec mt" data-main="b"><span class="med">${TX.n[1]}</span><span><h3>${TX.books}</h3><p>${TX.booksd}</p></span><span class="cnt">${BKU.n}</span></button>`')
    r("if(b.dataset.main==='q')quranHome()});","if(b.dataset.main==='q')quranHome();if(b.dataset.main==='b')booksHome()});")
    if '...BKS.map(s=>({t:s.t' not in x:r('{t:TX.books,d:TX.soon,go:null}','{t:TX.books,d:TX.booksd,go:booksHome},...BKS.map(s=>({t:s.t,d:TX.books,go:booksHome}))')
    x=re.sub(r"...BKS\.map\(s=>\(\{t:s\.t,d:TX\.books,go:booksHome\}\)\)","...BKS.map(s=>({t:s.t,d:TX.books,go:()=>booksSec(s.k)})),...BKL.map(b=>({t:b.t,d:TX.books+' · '+b.a,go:()=>booksSec(b.s)}))",x)
    x,nn=re.subn(r"(name:'[^\n]{0,4000}?[,{]books:')[^']*'",lambda m:m[1]+{'ar':'الْمَكْتَبَة','en':'Library','ur':'کتب خانہ'}[lg]+"'",x,count=1);assert nn==1,('books name',f)
    open(p,'w',encoding='utf-8',newline='').write(x);print('books ok',f)

# قائمة الكتب التي يفتحها القارئ (book.html): الاسم بالخمس لغات والقسم، ونِسب الصفحات من pages.json (python3 _build/books/pages.py بعد إضافة ملف)
AD=json.load(open(D+'/../i18n/adult.json',encoding='utf-8'));AD=AD.get('t',AD);PG=json.load(open(D+'/pages.json'))
def five(o): e=o.get('en','');f=AD.get(e) or [e,e];return dict(ar=o['ar'],en=e,ur=o['ur'],fr=f[0],id=f[1])
LS={}
for b in BK:
    if not hosted(b): continue
    assert os.path.exists(S+'/'+pf(b)),pf(b);i=pf(b)[6:-4];LS[i]={'s':b['s'],'t':five(b['t']),'h':five(b.get('h') or b['t']),**({'a':five(b['a'])} if b.get('a') else {}),**({'e':five(b['e']),'en':b.get('en',''),'nl':b.get('nl',''),'tr':1} if b.get('e') else {}),**({'r':PG[i]} if len(set(PG.get(i,[])))>1 else {})}
# طبعات المصحف المصوّرة: يفتحها القارئ من قائمة «الطبعة» (tools/ed.js) لا من المكتبة. رقم صفحة الملف هو رقم صفحة المصحف، والأغلفة في آخره
for y,n in(('1421',{'ar':'مصحف المدينة النبوية، إصدار 1421 (طُبع عام 1429هـ)','en':'Madinah Mushaf, 1421 edition (printed 1429 AH)','ur':'مصحفِ مدینہ، 1421 کا اجرا (طباعت 1429ھ)','fr':'Mushaf de Médine, édition 1421 (imprimé en 1429 H)','id':'Mushaf Madinah, edisi 1421 (dicetak 1429 H)'}),('1440',{'ar':'مصحف المدينة النبوية، طبعة 1440','en':'Madinah Mushaf, 1440 edition','ur':'مصحفِ مدینہ، 1440 کی طباعت','fr':'Mushaf de Médine, édition 1440','id':'Mushaf Madinah, edisi 1440'})):
    i='mushaf-'+y;assert os.path.getsize(S+f'/books/{i}.pdf')<26214400,i   # حدّ الملف الواحد في Cloudflare Pages
    LS[i]={'s':'ms','t':n,'h':{'ar':'الْمَدِينَة ','en':'Madinah ','ur':'مدینہ ','fr':'Médine ','id':'Madinah '},**({'r':PG[i]} if len(set(PG[i]))>1 else {})};LS[i]['h']={k:v+y for k,v in LS[i]['h'].items()}
open(S+'/books/list.json','w',encoding='utf-8').write(json.dumps(LS,ensure_ascii=False,separators=(',',':')))
