import sys,json,collections,re;sys.path.insert(0,'/home/claude/btn/_build/riwaya')
import viz,inkmap as I
from pg import load
viz.setup();O=json.load(open('new-warsh.json'));K=json.load(open(viz.S+'kh-warsh.json'))
MK={f'{a}:{x[0]}':x[3] for a in K for x in K[a]}
G={};S=collections.defaultdict(lambda:collections.defaultdict(list))
for pi,p in enumerate(O):
    if not p: continue
    g=load('warsh',pi+1,viz.S[:-1]);SS=g['g'][1]+g['g'][2];BB={}
    def bb(z):
        if z not in BB: BB[z]=I.bbox(SS[z])
        return BB[z]
    for k,e in p.items():
        mk=re.sub('[\u06d6-\u06dc]','',MK.get(k) or viz.WH[k][3])
        c=collections.Counter(q[0] for q in e)
        # علامات الأسماء: عدد القطع الصغيرة ونوعها، ووجود جسم لكل حكم
        sg=[]
        for q in sorted(e,key=lambda q:q[0]):
            r=[]
            for s in q[1:]:
                if s[0]=='o': r.append('o');continue
                b=[bb(z) for z in s[0]];w=max(x[2] for x in b)-min(x[0] for x in b);h=max(x[3] for x in b)-min(x[1] for x in b)
                if w<8.6 and h<7.2: r.append(f'{"f" if w>1.4*h else "m"}')
                else: r.append('B')
            sg.append((q[0],tuple(sorted(r))))
        S[mk][tuple(sg)].append(k)
bad=[]
for mk,v in S.items():
    n=sum(map(len,v.values()))
    if len(v)>1 and n>=3:
        top=max(v.values(),key=len)
        for s,ks in v.items():
            if ks is not top and len(ks)<=max(1,.25*len(top)): bad+= [(k,mk,s,max(v,key=lambda z:len(v[z]))) for k in ks]
print(len(bad),'of',sum(len(k) for v in S.values() for k in v.values()))
R=collections.Counter()
for k,mk,s,t in bad:
    d=tuple(sorted(set(s)^set(t)));R[d]+=1
for d,n in R.most_common(25): print(n,d)
json.dump([b[0] for b in bad],open('cons.json','w'))
