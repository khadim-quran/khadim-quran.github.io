import sys,json,re;sys.path.insert(0,'/home/claude/btn/_build/riwaya')
import viz,inkmap as I
from pg import load
viz.setup();O=json.load(open('new-warsh.json'));K=json.load(open(viz.S+'kh-warsh.json'));MK={f'{a}:{x[0]}':x[3] for a in K for x in K[a]}
ow={};A=[];Y=[]
for pi,p in enumerate(O):
    if not p: continue
    g=load('warsh',pi+1,viz.S[:-1]);SS=g['g'][1]+g['g'][2]
    use={}
    for k,e in p.items():
        for q in e:
            B=[]
            for s in q[1:]:
                if s[0]=='o': continue
                b=[I.bbox(SS[z]) for z in s[0]];b=[min(x[0] for x in b),min(x[1] for x in b),max(x[2] for x in b),max(x[3] for x in b)];B.append((b,s[0]))
                if len(s)==1 and q[0] not in 'tn':
                    for z in s[0]: use.setdefault(z,set()).add(k)
            m=max(B,key=lambda b:(b[0][3]-b[0][1])*(b[0][2]-b[0][0]))[0] if B else None
            for b,i in B:
                dy=max(m[1]-b[3],b[1]-m[3])
                if dy>6.5: Y.append((k,q[0],i,round(dy,1)))
            if q[0]=='h' and re.match(r'\{h(ا[َُِ]|ا۟)\}',MK.get(k,'')) and len(B)>1 and q is e[0]: A.append((k,MK[k],q[1:]))
    for z,ks in use.items():
        if len(ks)>1: ow[z,pi]=ks
print('alif+extra',len(A),A);print('dy',len(Y),Y);print('shared',len(ow),ow)
