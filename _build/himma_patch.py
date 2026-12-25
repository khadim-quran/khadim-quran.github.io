# -*- coding: utf-8 -*-
"""كلمة الشيخ «ارفعوا هممكم» في بطاقة الترحيب وفي «من توجيهات فضيلة الشيخ»، بالعربي والإنجليزي والأردو.
يتشغّل على مجلد الموقع بعد أي بناء:  python3 himma_patch.py <مجلد الموقع>   (آمن لو اتكرر)"""
import sys,os,json,re
L={'ar':('ارفعوا هممكم','من',['يا أهل القرآن، ارفعوا هممكم، ولا ترضوا بالدون، ولا تجعلوا الفتور يسرق منكم شرف الطريق! فأنتم تتعلمون أشرف العلوم، وتتعلقون بأعظم كلام؛ فلا يليق بطالب القرآن أن تكون همته دون الغاية التي يسعى إليها.',
'اجعلوا غايتكم الإتقان، وشعاركم الصبر والمثابرة، ولا تستصغروا حفظًا، ولا تستثقلوا مراجعة، ولا تستكثروا تعبًا؛ فالمعالي لا تُنال بالأماني، وإنما تُنال بصدق النية، وطول النفس، ومجاهدة النفس.',
'لا يكفي أن تبدأوا بحماس، بل العبرة بمن يثبت حتى يبلغ، ويصبر حتى يتقن، ويجاهد حتى يتميز ويحسن.',
'كونوا أصحاب همم تناطح السحاب، وغايات لا تقف عند حدود البدايات.',
'واعلموا أن القرآن يستحق منكم أن تبذلوا له أعماركم، لا فضول أوقاتكم!',
'فمن علت همته علت منزلته، ومن صدق في طلبه بلّغه الله ما يرجو.',
'ولا تنسوا: قليلٌ بإتقان، خيرٌ من كثيرٍ بإخلال.']),
'en':('Raise your aspirations','of',['People of the Quran, raise your aspirations! Do not settle for less, and do not let slackness rob you of the honour of this path. You are learning the noblest of all knowledge and holding fast to the greatest of all speech, so it does not befit a student of the Quran to have an aspiration lower than the goal he seeks.',
'Let mastery be your goal, and patience and perseverance your motto. Never think any memorisation too small, any revision too heavy, or any effort too much. Great heights are not reached by wishing; they are reached by a sincere intention, long endurance and striving against one’s own self.',
'It is not enough to begin with enthusiasm. What counts is to stay firm until you arrive, to be patient until you master, and to strive until you excel.',
'Have aspirations that reach the clouds, and goals that do not stop where you began.',
'Know that the Quran deserves your whole life, not just your spare time!',
'Whoever raises his aspiration rises in rank, and whoever is sincere in his pursuit, Allah will bring him to what he hopes for.',
'And never forget: a little done with mastery is better than a lot done poorly.']),
'ur':('اپنی ہمتیں بلند کیجیے','از',['اے اہلِ قرآن! اپنی ہمتیں بلند کیجیے، کم تر پر راضی نہ ہوں، اور سستی کو یہ موقع نہ دیں کہ وہ آپ سے اس راہ کا شرف چھین لے۔ آپ سب سے اشرف علم سیکھ رہے ہیں اور سب سے عظیم کلام سے وابستہ ہیں؛ لہٰذا قرآن کے طالبِ علم کو زیب نہیں دیتا کہ اس کی ہمت اُس مقصد سے کم ہو جس کے لیے وہ کوشاں ہے۔',
'پختگی کو اپنا مقصد اور صبر و استقامت کو اپنا شعار بنائیے۔ نہ کسی حفظ کو معمولی سمجھیں، نہ دہرائی کو بوجھ جانیں، اور نہ کسی محنت کو زیادہ سمجھیں؛ کیونکہ بلندیاں تمناؤں سے نہیں ملتیں، بلکہ سچی نیت، مسلسل محنت اور نفس کے خلاف مجاہدے سے ملتی ہیں۔',
'صرف جوش سے آغاز کر دینا کافی نہیں؛ اصل اعتبار اُس کا ہے جو منزل پانے تک ثابت قدم رہے، پختگی آنے تک صبر کرے، اور امتیاز اور عمدگی حاصل ہونے تک کوشش کرتا رہے۔',
'ایسی ہمتوں والے بنیے جو بادلوں کو چھوئیں، اور ایسے مقاصد رکھیے جو ابتدا کی حدوں پر نہ رکیں۔',
'جان لیجیے کہ قرآن اس کا حق دار ہے کہ آپ اس کے لیے اپنی عمریں لگا دیں، نہ کہ صرف اپنا بچا ہوا وقت!',
'جس کی ہمت بلند ہوئی اُس کا مرتبہ بلند ہوا، اور جو اپنی طلب میں سچا ہوا اللہ اُسے اُس کی امید تک پہنچا دیتا ہے۔',
'اور یہ نہ بھولیے: پختگی کے ساتھ تھوڑا، خامی کے ساتھ بہت سے بہتر ہے۔'])}
def cards(g):
    r,of,X=L[g];n=len(X)-1
    num=lambda i:f'{r} ({n} میں سے {i})' if g=='ur' else f'{r} ({i} {of} {n})'
    return json.dumps([{'k':'s','x':x,'r':num(i+1) if i<n else r} for i,x in enumerate(X)],ensure_ascii=False)[1:-1]
for f in ('index','en','ur'):
    p=os.path.join(sys.argv[1],f+'.html');s=open(p,encoding='utf-8',newline='').read()
    k=[m.start() for m in re.finditer(r'cardsS:\[',s)];assert len(k)==3,k      # الترتيب في الملف: عربي، إنجليزي، أردو
    for g,i in reversed(list(zip(('ar','en','ur'),k))):
        j=i+len('cardsS:[')
        if s[j:j+600].count('"r": "'+L[g][0]): continue
        s=s[:j]+cards(g)+('' if s[j]==']' else ', ')+s[j:]
    # قائمة التوجيهات تتبع لغة الصفحة واتجاهها
    s=s.replace('`<ul lang="ar" dir="rtl">${g.a.map(li)','`<ul>${g.a.map(li)')
    open(p,'w',encoding='utf-8',newline='').write(s);print('ok',f)
