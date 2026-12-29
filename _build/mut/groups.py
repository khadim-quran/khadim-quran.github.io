# -*- coding: utf-8 -*-
"""تجميعات المتشابهات: كل مجموعة تُستخرج من نص المصحف نفسه بقاعدة، فلا يُكتب موضع ولا لفظ باليد.
لإضافة مجموعة: عنصر في G: (الاسم، العنوان بالخمس لغات، [(نمط الموضع في النص المجرد، عدد الكلمات المعروضة من أول النمط)]).
ولاستيراد كتاب متشابهات: ملف _build/mut/<اسم>.json بالشكل {"src":{"ar":..},"g":[{"t":{"ar":..},"p":[{"a":["2:61"],"l":"..."}]}]}، ويُراجَع كل موضع على النص عند البناء.
python3 _build/mut/groups.py <مجلد الموقع> --list   لعرض المواضع"""
import json,re,sys,os,unicodedata,glob
S=sys.argv[1];TX=json.load(open(S+'/kids/text.json',encoding='utf-8'))
def N(x):
    x=unicodedata.normalize('NFC',x).replace('\u0640','').replace('\u06e6','').replace('\u06e7','ي').replace('\u06e8','ن');x=re.sub('\u0648\u0670','ا',x);x=re.sub('\u0649\u0670','ى',x).replace('\u0670','')
    x=re.sub('[\u064b-\u065f\u06d6-\u06ed]','',x);x=re.sub('[أإآٱ]','ا',x).replace('ى','ي').replace('ءا','ا');return re.sub('اا+','ا',re.sub('[^\u0621-\u064a]','',x))
V=[]
for s,Y in enumerate(TX,1):
    for a,t in enumerate(Y,1):
        w=[x for x in t.replace('۞','').split() if re.search('[\u0621-\u064a\u0671]',x)];V.append((s,a,w,[N(x) for x in w]))
def find(rx,n):
    """كل موضع يبدأ فيه النمط عند أول كلمة"""
    o=[];r=re.compile(rx)
    for s,a,w,k in V:
        j=' '.join(k)+' '
        for m in r.finditer(j):
            if m.start() and j[m.start()-1]!=' ':continue
            i=j[:m.start()].count(' ');o.append((f'{s}:{a}',i,n,re.sub('[\u06d6-\u06dc\u06de\u06e9]','',' '.join(w[i:i+n]))))
    return o
T=lambda *a:dict(zip(('ar','en','ur','fr','id'),a))
def by(L,f=None):
    d={}
    for ay,i,n,l in L:d.setdefault(f(l,ay) if f else l,[]).append([ay,i,n])
    return d
G=[]
def add(i,t,L,f=None,order=None):
    d=by(L,f);P=[{'l':k,'a':v} for k,v in d.items()]
    if order:P.sort(key=lambda p:order(p))
    G.append({'i':i,'t':t,'n':len(L),'p':P})
add('qatl',T('قتل النبيين والأنبياء ﴿بِغَيۡرِ حَقّٖ﴾ و﴿بِغَيۡرِ ٱلۡحَقِّ﴾','Killing the prophets: the wordings','انبیاء کا قتل: الفاظ کا فرق','Le meurtre des prophètes : les formulations','Pembunuhan para nabi: perbedaan lafaz'),find('(النبيين|الانبياء) بغير (الحق|حق) ',3))
add('habitat',T('حبوط الأعمال: ﴿حَبِطَتۡ أَعۡمَٰلُهُمۡ﴾','Deeds made worthless','اعمال کا ضائع ہونا','Les œuvres rendues vaines','Amal yang terhapus'),find('(اولئك الذين حبطت |اولئك حبطت |فاولئك حبطت |الذين اقسموا بالله جهد ايمنهم انهم لمعكم حبطت |فحبطت |حبطت )اعملهم ',3))
add('ulaika1',T('﴿أُوْلَـٰٓئِكَ ٱلَّذِينَ﴾ وما بعدها','“Those are the ones who…” and what follows','اُولٰئک الذین اور اس کے بعد','« Ceux-là sont ceux qui… » et la suite','“Mereka itulah yang…” dan lanjutannya'),find('(ا|فا|وا)ولئك الذين ',4))
add('ulaika2',T('﴿أُوْلَـٰٓئِكَ لَهُمۡ﴾ وما بعدها','“For those there is…” and what follows','اُولٰئک لہم اور اس کے بعد','« À ceux-là… » et la suite','“Bagi mereka…” dan lanjutannya'),find('(ا|فا|وا)ولئك لهم ',4))
add('ahl',T('نداء ﴿يَـٰٓأَهۡلَ ٱلۡكِتَٰبِ﴾','“O People of the Book”','یا اہل الکتاب','« Ô gens du Livre »','“Wahai Ahli Kitab”'),find('قل ياهل الكتب ',5)+[x for x in find('ياهل الكتب ',4) if (x[0]) not in {y[0] for y in find('قل ياهل الكتب ',5)}])
add('sirat',T('لفظ ﴿ٱلصِّرَٰط﴾ وصوره في القرآن','The word “ṣirāṭ” and its forms','لفظ صراط اور اس کی صورتیں','Le mot « ṣirāṭ » et ses formes','Kata “ṣirāṭ” dan bentuk-bentuknya'),find('(ال|و)?صرط\\S* ',1),lambda l,a:l,lambda p:-len(p['a']))
IDX={(f'{s}:{a}'):(w,k) for s,a,w,k in V}
for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/*.json')):
    b=json.load(open(f,encoding='utf-8'))
    for g in b['g']:
        for p in g['p']:
            for x in p['a']:assert x in IDX,(f,x)
        G.append({**g,'src':b['src'],'n':sum(len(p['a']) for p in g['p'])})
if '--list' in sys.argv:
    for g in G:
        print('\n##',g['t']['ar'],g['n'])
        for p in g['p']:print('  ',p['l'],len(p['a']),[x[0] for x in p['a']])
