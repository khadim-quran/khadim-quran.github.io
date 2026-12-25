import re,collections
from lt import R
from both import out,M
tx=[(r[0],r[1]) for r in R];V='\u064b-\u0650\u0652\u0656\u0657\u065e';SK='\u0652'
def uni(t): # حروف مع علاماتها
    return [m[0] for m in re.finditer(r'[\u0621-\u063a\u0641-\u064a\u06d2\u06ccٱ][^\u0621-\u063a\u0641-\u064a\u06d2\u06ccٱ]*',t)]
def codes(k):
    x=M.get(k)
    return set(''.join(re.findall(r'\{([a-z]+)',x[3]))) if x else set()
sho=lambda k:M[k][3] if k in M else dict(tx)[k]
T=dict(tx);sho=lambda k:M[k][3] if k in M else T[k]
D=collections.defaultdict(lambda:collections.OrderedDict())
def rep(n,k): D[n].setdefault((T[k],sho(k),out.get(k,['','','-'])[2]),[]).append(k)
K='\u0650';F='\u064e';DM='\u064f'
nxt=dict(zip([a for a,_ in tx],[a for a,_ in tx][1:]))
for k,t in tx:
    U=uni(t);c=codes(k);B=[u[0] for u in U]
    # راءات
    need=False
    for i,u in enumerate(U):
        if u[0]!='ر' or i==0: continue
        if not re.search('[\u064e\u064f\u064c\u0657\u064b\u065e]',u) and not (i+1<len(U) and U[i+1][0]=='ا' and re.search('[\u064b\u0657]',U[i+1])): continue
        p=U[i-1]
        a=K in p and not('\u06ea' in p)
        b=p[0] in 'يےۓ' and (SK in p or not re.search('[\u064e-\u0650]',p))
        d=SK in p and i>1 and K in U[i-2] and p[0] not in 'صطق'
        if a and i==1 and p[0] in 'بل' : a=False
        if a or b or d: need=True
    if need and 'r' not in c and 'w' not in c: rep('راء بالقاعدة وغير ملونة',k)
    if 'r' in c and not need: rep('راء ملونة وليست على القاعدة',k)
    need=False
    for i,u in enumerate(U):
        if u[0]=='ل' and F in u and i and U[i-1][0] in 'صطظ' and re.search('[\u064e\u0652]',U[i-1]): need=True
    if need and not c&set('lw'): rep('لام بالقاعدة وغير ملونة',k)
    if 'l' in c and not need: rep('لام ملونة وليست على القاعدة',k)
    # لين
    for i,u in enumerate(U[:-1]):
        if u[0] in 'ويےئ' and SK in u and i and F in U[i-1] and (U[i+1][0] in 'ءأإؤئ' or 'ٔ' in U[i+1] or 'ٔ' in u) and 'e' not in c and 'w' not in c: rep('لين',k)
    # بدل
    for i,u in enumerate(U[:-1]):
        h=u[0] in 'ءأإؤئ' or 'ٔ' in u or 'ٕ' in u
        n=U[i+1];b=False
        if h:
            if (F in u or 'َ' in u) and n[0]=='ا' and not re.search('[\u064b-\u0657\u0670]',n) : b=True
            if DM in u and n[0]=='و' and not re.search('[\u064b-\u0652]',n): b=True
            if K in u and n[0] in 'يےى' and not re.search('[\u064b-\u0652]',n): b=True
        if b and 'b' not in c: rep('بدل',k)
        if re.search('[ٔء][^\u0621-\u064a]*ٰ',u) and 'b' not in c: rep('بدل خنجرية',k)
    # صلة
    if re.search('مُۥٓ?$',re.sub('[\u06d6-\u06dc]','',t)) and 's' not in c: rep('صلة',k)
    n=nxt.get(k)
    # نقل
    if not re.search('^ا[^\u0621-\u064a]*[\u06ea\u06ec\u06df]',t) and re.match('^ا[\u064e\u064f\u0650\u0670]|^ا۟|^اٰ',t) and 'h' not in c and 'ۡ' not in t: rep('نقل',k)
    if re.search('لَا[\u0621-\u064a]|لُا|لِا',t) and re.match('[وبفكل]?[َِ]?ا',t) and 'h' not in c: rep('نقل لام التعريف',k)
for n,d in D.items():
    print('##',n,len(d),sum(map(len,d.values())))
    for q,ks in list(d.items())[:70]: print('  ',*q,'|',' '.join(ks[:3]),f'({len(ks)})' if len(ks)>3 else '')
