# المجلس الخامس · آل عمران 153–200، ختام السورة (29 ديسمبر 2026). تشغيل مرة أو أكثر: python3 _build/sessions/s5.py . <ملف المصحف سطر لكل آية>  ثم sh _build/finish.sh .
# [س:آ:من-إلى] = كلمات من الآية بأرقامها من ملف المصحف، فلا تُكتب آية باليد
import json,re,sys
S,QF=sys.argv[1],sys.argv[2]
W={}
RUB=[]
for l in open(QF,encoding='utf8'):
    p=l.rstrip('\n').split('|')
    if len(p)==5 and p[0].isdigit():
        s,a=int(p[1]),int(p[3]);w=p[4].split()
        if w[0].startswith('۞') or (s,a)==(1,1):RUB.append((s,a))
        w[0]=w[0].lstrip('۞');W[s,a]=(int(p[0]),w)
R=re.compile(r'\[(\d+):(\d+):(\d+)-(\d+)\]')
def words(m):
    s,a,i,j=map(int,m.groups());w=W[s,a][1];assert j<len(w),m[0];return ' '.join(w[i:j+1])
def cl(x):return re.sub(r'[ۖۗۘۚۛ]$','',x)
def T(x):return R.sub(lambda m:'﴿'+words(m)+'﴾',x)
def O(x):return words(R.fullmatch(x)) if R.fullmatch(x) else T(x)
# معرّف، قسم، نوع، الآية، [المقطع السابق]، المراجعة [(س,آ,من,إلى,[تظليل])]، المقارنة، مجموعات
F=-1
Q=[
('ail21','l','ben',153,None,[(3,153,0,F,[13])],None,[('A',[(3,153,10,17,[13]),(22,5,46,54,[49]),(33,50,50,56,[53]),(57,23,0,F,[0])]),('B',[(16,70,4,15,[10,11]),(33,37,30,39,[31,32]),(59,7,14,22,[16,17])])],1),
('ail22','l','ben',153,None,[(3,153,0,9,[3])],None,[('A',[(3,153,0,5,[3]),(3,78,0,8,[3]),(2,251,0,8,[4])]),('B',[(2,28,0,F,[9]),(3,20,8,17,[12]),(3,21,0,8,[6])])],1),
('ail23','l','ben',154,None,[(3,154,0,F,[]),(48,29,0,F,[])],None,None,1),
('ail24','l','ben',155,None,[(3,155,0,F,[17,18,19,20])],None,[('A',[(3,155,13,F,[17,18,19,20])]),('B',[(2,225,0,F,[11,12,13]),(5,101,11,F,[22,23,24])]),('C',[(2,235,34,F,[43,44,45,46])])],1),
('ail25','l','ben',160,None,[(3,160,0,F,[14,15,16,17])],None,[('A',[(14,12,0,F,[-1])]),('B',[(3,122,0,F,[-1]),(3,160,6,F,[-1]),(5,11,15,F,[-1]),(9,51,0,F,[-1]),(14,11,12,F,[-1]),(58,10,0,F,[-1]),(64,13,0,F,[-1])])],1),
('aih55','c','slip',164,(3,163,0,F,[]),[(3,164,0,F,[0,1,2])],(3,152,0,6,[0,1]),None,1),
('aih56','c','slip',168,(3,167,17,F,[]),[(3,168,0,F,[1,2,3])],(3,183,0,13,[1,2,3,4]),None,0),
('ail26','l','ben',174,None,[(3,174,0,F,[12,13,14])],None,[('A',[(3,174,8,F,[12,13,14])]),('B',[(2,105,16,F,[22,23,24]),(3,74,0,F,[-3,-2,-1]),(8,29,11,F,[-3,-2,-1]),(57,21,20,F,[-3,-2,-1]),(57,29,10,F,[-3,-2,-1]),(62,4,0,F,[-3,-2,-1])])],1),
('aih57','c','slip',176,(3,176,0,5,[]),[(3,176,0,F,[0,6,7,8,9,10])],(5,41,0,15,[0,1,2,8,9,10,11,12]),None,1),
('aih58','c','slip',179,(3,179,14,26,[]),[(3,179,14,F,[27,28,29])],(3,73,21,F,[29,30,31]),None,1),
('ail27','l','ben',179,None,[(3,179,20,F,[29])],None,[('A',[(3,179,20,F,[29]),(4,171,12,33,[27])]),('B',[(7,158,13,F,[21]),(64,8,0,F,[2])])],1),
('aih59','c','slip',180,(3,180,16,25,[]),[(3,180,0,F,[26,27,28,29])],(3,189,0,F,[4,5,6,7,8]),None,1),
('aih60','c','slip',183,(3,182,0,F,[]),[(3,183,0,F,[1,2,3,4,8])],None,[('A',[(3,168,0,7,[1,2]),(3,173,0,F,[1,2,3]),(3,183,0,13,[1,2,3,4])])],1),
('aih61','c','slip',184,(3,184,0,7,[]),[(3,184,0,F,[8,9,10,11])],(35,25,0,F,[9,10,11,12]),None,0),
('aih62','c','slip',186,(3,186,4,15,[]),[(3,186,0,F,[16,17,18])],(3,30,9,F,[20,21,22]),None,1),
('ail28','l','ben',186,None,[(3,186,11,F,[21,22,23])],None,[('A',[(42,43,0,F,[0,5,6,7])]),('B',[(3,186,16,F,[21,22,23]),(31,17,0,F,[14,15,16])])],1),
('aih63','d','taj',188,None,[(3,188,0,F,[5,6])],None,None,1),
('aih64','c','slip',195,(3,195,0,2,[]),[(3,195,0,15,[3,4,5,6,7])],None,[('A',[(3,195,0,15,[3,4,5]),(8,9,0,F,[5,6]),(12,34,0,F,[3,4,5])])],1),
('aih65','c','slip',198,(3,198,0,15,[]),[(3,198,0,F,[16,17,18,19,20])],(3,15,5,F,[21,22,23]),None,1),
]
X=json.load(open(S+'/_build/sessions/s5.json',encoding='utf8'))
META={'index':dict(sess='المجلس الخامس · آل عمران 153–200',t='ختام السورة — أخطاء حفظ 10 · تجويد 1 · فوائد 8',g='المجموعة {}',rb='الجزء 4 · الحزب {} · ربع ﴿{}﴾',r='آل عمران {}',loc='آل عمران {} · الجزء 4',ju='الجزء {}'),
'en':dict(sess="Session 5 · Al 'Imran 153–200",t="End of the surah — Memorization slips 10 · Tajweed 1 · Benefits 8",g='Set {}',rb='Juz 4 · Hizb {} · Quarter ﴿{}﴾',r="Al 'Imran {}",loc="Al 'Imran {} · Juz 4",ju='Juz {}'),
'ur':dict(sess='مجلس 5 · آل عمران 153–200',t='ختمِ سورت — حفظ کی لغزشیں 10 · تجوید 1 · فوائد 8',g='سیٹ {}',rb='پارہ 4 · حزب {} · ربع ﴿{}﴾',r='آل عمران {}',loc='آل عمران {} · پارہ 4',ju='پارہ {}')}
q1,q2,q3=(' '.join(W[3,x][1][:4]) for x in(153,171,186))
new=[x[0] for x in Q]
order=new[:]
def rubof(s,a):
    r=None
    for z in RUB:
        if z<=(s,a):r=z
    return r
for f,M in META.items():
    p=f'{S}/{f}.html';h=open(p,encoding='utf8').read()
    a=h.index('<script id="data" type="application/json">')+len('<script id="data" type="application/json">');b=h.index('</script>',a)
    D=json.loads(h[a:b]);ai=D['ai'];ai['q']=[x for x in ai['q'] if x['id'] not in new]
    I={x['id']:x for x in ai['q']}
    SU={};RB={}
    def walk(o):
        if isinstance(o,dict):
            if 'u' in o and 'ref' in o:
                s,y=divmod(o['u'],1000);SU.setdefault(s,o['ref'].rsplit(' ',1)[0])
                if o.get('rb') and '﴿' in o['rb']:RB.setdefault(rubof(s,y),o['rb'])
            for v in o.values():walk(v)
        elif isinstance(o,list):
            for v in o:walk(v)
    walk(D);[SU.setdefault(a,b if f=='en' else c) for a,b,c in((14,'Ibrahim','إبراهيم'),(31,'Luqman','لقمان'),(35,'Fatir','فاطر'),(42,'Ash-Shura','الشورى'),(48,'Al-Fath','الفتح'),(57,'Al-Hadid','الحديد'),(58,'Al-Mujadilah','المجادلة'),(59,'Al-Hashr','الحشر'),(62,"Al-Jumu'ah",'الجمعة'),(64,'At-Taghabun','التغابن'))];RB[3,153]=M['rb'].format(7,q1);RB[3,171]=M['rb'].format(8,q2);RB[3,186]=M['rb'].format(8,q3)
    def seg(z):
        s,y,i,j,hl=z;ju,w=W[s,y];j=len(w)-1 if j==F else j
        hl=[k+len(w) if k<0 else k for k in hl];assert all(i<=k<=j for k in hl),z
        rb=RB[rubof(s,y)] if s in(2,3) else M['ju'].format(ju)
        return {'w':w[i:j+1],'h':[k-i for k in hl],'ref':f'{SU[s]} {y}','full_start':i==0,'full_end':j==len(w)-1,'rb':rb,'u':s*1000+y}
    LG={'index':'ar','en':'en','ur':'ur'}[f]
    KD={'slip':I['aih19'],'stop':I['aih32'],'ben':I['ail14']}
    KT={'slip':I['aih19']['sh']['t'],'stop':I['aih40']['sh']['t'],'taj':I['aih40']['sh']['t'],'ben':I['ail14']['sh']['t']}
    tajkd={'index':'تنبيه تجويد','en':'Tajweed correction','ur':'تجوید کی تصحیح'}[f]
    for i,sec,k,ay,stem,rev,cmp_,al,hot in Q:
        t=X[i][LG];q={'id':i,'sec':sec}
        q['hot']=hot  # 0 = لم ينبّه عليها الشيخ، فلا تظهر عليها العلامة
        q['mj']=1;q['kd']=tajkd if k=='taj' else KD[k]['kd'];q['q']=T(t['q']);q['o']=[O(z) for z in t['o']];q['c']=0;q['n']=T(t['n'])
        if stem:q['stem']=seg(stem)
        q['rev']=[seg(z) for z in rev]
        if cmp_:q['cmp']=seg(cmp_)
        if al:q['all']=[{'t':T(t['all'][n]),'s':[seg(z) for z in ss]} for n,(_,ss) in enumerate(al)]
        for z in q['rev']+[y for g in q.get('all',[]) for y in g['s']]:
            for n,x in enumerate(z['w']):
                L={'aih63':('أَتَواْ وَّيُحِبُّونَ','و')}.get(i)
                if L and any(y in x for y in L[0].split()):
                    a_=(x.index if i=='aih63' else x.rindex)(L[1]);b_=a_+1
                    while b_<len(x) and (0x64b<=ord(x[b_])<=0x652 or x[b_]=='ۡ'):b_+=1
                    z.setdefault('c',[]).append([n,a_,b_])
        q['loc']=M['loc'].format(ay);q['sh']={'t':KT[k],'x':T(t['sh'])};q['set']=1;ai['q'].append(q)
    v=ai['v']
    def drop(k):
        for B in v[k]:B['g']=[g for g in B['g'] if not(set(g['ids'])&set(new))]
    for k in'cdhl':drop(k)
    v['h'][0]['g'].append({'ids':order,'n':M['sess'],'t':M['t']})
    v['l'][0]['g'].append({'ids':[x for x in order if x[:3]=='ail' ],'n':M['sess'],'t':''})
    P={x[0]:x[3] for x in Q}
    for k in'cd':
        n=sum(len(B['g']) for B in v[k])
        for lo,hi,nm in((153,170,q1),(171,185,q2),(186,200,q3)):
            if not any(lo<=x[3]<=hi and x[1]==k for x in Q):continue
            n+=1;v[k][-1]['g'].append({'ids':[i for i in order if i in P and lo<=P[i]<=hi and next(x[1] for x in Q if x[0]==i)==k],'n':M['g'].format(n),'t':M['rb'].format(0,nm).split(' · ')[-1],'r':M['r'].format(f'{lo}–{hi}')})
    h=h[:a]+json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+h[b:]
    open(p,'w',encoding='utf8').write(h);print(f,len(ai['q']))
# الفرنسية والإندونيسية: مفتاحها النص الإنجليزي وفيه {1} مكان كل آية
qp=S+'/_build/i18n/questions.json';J=json.load(open(qp,encoding='utf8'))
def num(en,x):
    A=re.compile(R.pattern+'|﴿[^﴾]*﴾');L=[m[0] for m in A.finditer(en)];use={}
    def g(m):
        c=[n for n,z in enumerate(L) if z==m[0]];assert c,(m[0],en);n=use.get(m[0],0);use[m[0]]=n+1;return'{%d}'%(c[min(n,len(c)-1)]+1)
    return A.sub(g,x)
for i,t in X.items():
    pr=[(t['en'][k],t['fr'][k],t['id'][k]) for k in('q','n','sh')]+list(zip(*(t[l].get('all',[]) for l in('en','fr','id'))))+[z for z in zip(t['en']['o'],t['fr']['o'],t['id']['o']) if not R.fullmatch(z[0])]
    for e,r,d in pr:J[num(e,e)]=[num(e,r),num(e,d)]
json.dump(J,open(qp,'w',encoding='utf8'),ensure_ascii=False,indent=0);print('questions',len(J))
