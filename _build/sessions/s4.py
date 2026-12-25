# المجلس الرابع · آل عمران 113–152 (25 ديسمبر 2026). تشغيل مرة أو أكثر: python3 _build/sessions/s4.py . <ملف المصحف سطر لكل آية>  ثم sh _build/finish.sh .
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
('aih41','c','slip',113,(3,113,0,1,[]),[(3,113,0,F,[2,3,4,5,6])],(5,66,16,18,[]),None,1),
('aih42','c','slip',114,(3,114,0,3,[]),[(3,114,0,F,[4,5,6,7,8,9])],(9,71,5,13,[10,11,12,13]),None,1),
('aih43','d','stop',115,None,[(3,115,0,F,[5])],(3,119,19,F,[21]),None,1),
('aih44','c','slip',117,None,[(3,117,0,F,[0,1,2,3,4,5,6])],(2,261,0,8,[0,1]),None,1),
('ail16','l','ben',117,None,[(3,117,0,6,[0,1])],None,[('A',[(3,117,0,6,[0,1])]),('B',[(5,95,8,17,[13,14]),(11,89,0,16,[6,7])])],1),
('ail17','l','ben',117,None,[(3,117,17,F,[20,21,22])],None,[('A',[(3,117,17,F,[20,21,22])]),('B',[(16,33,15,F,[18,19,20,21])]),('C',[(7,177,0,F,[6,7,8])])],1),
('aih46','d','taj',124,None,[(3,124,0,F,[12])],None,[('A',[(3,124,0,F,[12])]),('B',[(12,59,9,F,[16]),(23,29,0,F,[7]),(36,28,0,F,[12])])],1),
('aih47','d','taj',128,None,[(3,128,0,F,[6,9])],None,None,1),
('aih48','c','slip',133,(3,133,0,4,[]),[(3,133,0,F,[5,6,7,8])],(3,136,0,F,[5,6,7,8,9]),None,1),
('ail18','l','ben',136,None,[(3,136,10,F,[12])],None,[('A',[(3,136,10,F,[12]),(29,58,12,F,[14]),(39,74,8,F,[13])])],1),
('aih49','c','slip',139,(3,138,0,F,[]),[(3,139,0,F,[0,1,2,3]),(3,140,0,7,[0,1,2])],(3,120,0,3,[0,1,2]),None,1),
('aih50','c','slip',142,(3,142,0,4,[]),[(3,142,0,F,[5,6,11,12])],None,[('A',[(2,214,0,11,[3,4,5,6,7]),(3,142,0,F,[3,4,5,6]),(9,16,0,19,[3,4,5,10,11])])],1),
('aih51','c','slip',145,(3,144,24,F,[]),[(3,145,0,F,[0,1,2,3,4,22,23])],(3,144,9,F,[10,11,12,24,25,26]),None,0),
('ail19','l','ben',146,None,[(3,146,0,6,[0]),(22,45,0,5,[0])],None,[('A',[(3,146,0,6,[0]),(12,105,0,5,[0]),(22,48,0,6,[0]),(29,60,0,5,[0]),(47,13,0,5,[0]),(65,8,0,7,[0])]),('B',[(22,45,0,5,[0])])],1),
('aih52','d','stop',146,None,[(3,146,0,6,[0])],None,None,1),
('ail20','l','ben',146,None,[(12,32,15,F,[16]),(96,15,0,F,[4])],None,None,1),
('aih53','c','slip',148,(3,148,0,6,[]),[(3,148,0,F,[4,7,8,9])],(3,146,14,F,[18,19,20]),None,1),
('aih54','d','stop',149,None,[(3,149,0,F,[3,4,7])],(3,100,0,F,[3,4,10]),None,1),
]
X=json.load(open(S+'/_build/sessions/s4.json',encoding='utf8'))
META={'index':dict(sess='المجلس الرابع · آل عمران 113–152',t='25 ديسمبر 2026 — أخطاء حفظ 8 · تجويد ووقف 5 · فوائد 6',g='المجموعة {}',rb='الجزء 4 · الحزب 7 · ربع ﴿{}﴾',r='آل عمران {}',loc='آل عمران {} · الجزء 4',ju='الجزء {}'),
'en':dict(sess="Session 4 · Al 'Imran 113–152",t="25 December 2026 — Memorization slips 8 · Tajweed & stopping 5 · Benefits 6",g='Set {}',rb='Juz 4 · Hizb 7 · Quarter ﴿{}﴾',r="Al 'Imran {}",loc="Al 'Imran {} · Juz 4",ju='Juz {}'),
'ur':dict(sess='مجلس 4 · آل عمران 113–152',t='25 دسمبر 2026 — حفظ کی لغزشیں 8 · تجوید اور وقف 5 · فوائد 6',g='سیٹ {}',rb='پارہ 4 · حزب 7 · ربع ﴿{}﴾',r='آل عمران {}',loc='آل عمران {} · پارہ 4',ju='پارہ {}')}
q1,q2=' '.join(W[3,113][1][:5]),' '.join(W[3,133][1][:5])
new=[x[0] for x in Q]
order=['aih41','aih42','aih43','aih44','ail16','ail17','ail11','aih46','aih47','aih48','ail18','aih49','aih50','aih51','ail19','aih52','ail20','aih53','aih54']
assert set(order)-{'ail11'}==set(new)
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
    walk(D);SU.setdefault(96,"Al-'Alaq" if f=='en' else 'العلق');RB[3,113]=M['rb'].format(q1);RB[3,133]=M['rb'].format(q2)
    def seg(z):
        s,y,i,j,hl=z;ju,w=W[s,y];j=len(w)-1 if j==F else j
        assert all(i<=k<=j for k in hl),z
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
                L={'aih46':('نزِلِينَ نزَلِينَ','ز'),'aih47':('عَذ','ب'),'aih52':('كَأَي','ن')}.get(i)
                if L and any(y in x for y in L[0].split()):
                    a_=x.rindex(L[1]);b_=a_+1
                    while b_<len(x) and (0x64b<=ord(x[b_])<=0x652 or x[b_]=='ۡ'):b_+=1
                    z.setdefault('c',[]).append([n,a_,b_])
        q['loc']=M['loc'].format(ay);q['sh']={'t':KT[k],'x':T(t['sh'])};q['set']=1;ai['q'].append(q)
    v=ai['v']
    def drop(k):
        for B in v[k]:B['g']=[g for g in B['g'] if not(set(g['ids'])&set(new))]
    for k in'cdhl':drop(k)
    v['h'][0]['g'].append({'ids':order,'n':M['sess'],'t':M['t']})
    v['l'][0]['g'].append({'ids':[x for x in order if x[:3]=='ail' and x!='ail11'],'n':M['sess'],'t':''})
    P={x[0]:x[3] for x in Q}
    for k in'cd':
        n=sum(len(B['g']) for B in v[k])
        for lo,hi,nm in((113,132,q1),(133,152,q2)):
            n+=1;v[k][-1]['g'].append({'ids':[i for i in order if i in P and lo<=P[i]<=hi and next(x[1] for x in Q if x[0]==i)==k],'n':M['g'].format(n),'t':M['rb'].format(nm).split(' · ')[-1],'r':M['r'].format(f'{lo}–{hi}')})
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
