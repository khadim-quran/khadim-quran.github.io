import sys,json,re,collections;sys.path.insert(0,'/home/claude/btn/_build/riwaya')
import viz,inkmap as I
from pg import load
from shapely.geometry import MultiPoint,Polygon
viz.setup();O=json.load(open('new-warsh.json'));MK={f'{a}:{x[0]}':x[3] for a,L in json.load(open(viz.S+'kh-warsh.json')).items() for x in L}
def sol(s):
    pt=[];p0=None
    for q_ in s:
        if len(q_)<2 or not q_[1]: continue
        c,P=q_[0],q_[1]
        if c=='M' and pt: break
        if c in'ML': pt+=P;p0=P[-1]
        elif c=='C':
            a,b,d=P
            for i in range(1,7):
                t=i/6;u=1-t;pt.append(tuple(u**3*p0[j]+3*u*u*t*a[j]+3*u*t*t*b[j]+t**3*d[j] for j in(0,1)))
            p0=d
    if len(pt)<4: return 1
    return Polygon(pt).buffer(0).area/max(1,MultiPoint(pt).convex_hull.area)
bad=[];fa=[]
for pi,p in enumerate(O):
    if not p: continue
    g=load('warsh',pi+1,viz.S[:-1]);SS=g['g'][1]+g['g'][2]
    for k,e in p.items():
        for q in e:
            z_=[z for s in q[1:] if s[0]!='o' for z in s[0]]
            def kind(z):
                b=I.bbox(SS[z]);w,h=b[2]-b[0],b[3]-b[1]
                if not(4<w<11 and h<6 and w>1.3*h): return None
                return 'F' if sol(SS[z])>.86 else 'M'
            t=[kind(z) for z in z_]
            if q[0] in 'tn':
                if 'M' not in t: bad.append((k,q[0],viz.WH[k][3]))
                elif 'F' in t: fa.append((k,q[0],viz.WH[k][3]))
print(len(bad),bad);print('with fatha',len(fa),fa)
json.dump([b[0] for b in bad]+[b[0] for b in fa],open('md.json','w'))
