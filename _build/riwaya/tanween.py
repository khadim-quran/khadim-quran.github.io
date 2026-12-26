"""علامتا التنوين معًا: لو الرمز على تنوين ولُوّنت علامة واحدة (أو ولا واحدة) تُضاف الناقصة. وسكون ياء «خير» لا يُلوَّن مع الراء.
fix(O, W, K, load, pieces): O ناتج inkmap (صفحات)، W كلمات الصفحات، K بيانات kh"""
import re,json
T='\u064b-\u064d\u0656\u0657\u065e'
def twin(a,b):
    a,b=a[0],b[0];w,h=a[2]-a[0],a[3]-a[1]
    if abs(b[2]-b[0]-w)>.35 or abs(b[3]-b[1]-h)>.35: return False
    dx,dy=abs(a[0]-b[0]),abs(a[1]-b[1])
    if w>h*1.3: return dx<1.3 and .9<dy<3 or dx<3.3 and .4<dy<1.7
    return 2.2<dx<4.6 and dy<.8 or dx<1.2 and 2.8<dy<5.6
def fix(O,WH,K,load,pieces,bbox,code='hrfe'):
    G={};done=[];left=[]
    K=json.loads(json.dumps(K,ensure_ascii=False).replace('{eء}{h','{hء'))
    for a,L in K.items():
        for x in L:
            k=f'{a}:{x[0]}'
            if k not in WH or not re.search(r'\{[a-z]+[^}]*['+T+']',x[3]): continue
            pi=WH[k][0];e=O[pi].get(k)
            if not e: continue
            if pi not in G: g=load(pi);G={pi:(g,pieces(g,pi))}
            g,P=G[pi];li,j=WH[k][1:3];X=g['x'][li];x0,x1=X[j]/10,X[j+1]/10;y=g['l'][li]-4;vx=g['v'][0]
            q=[q for q in e if q[0][-1] in code][-1]
            ids={z for c in q[1:] if c[0]!='o' for z in c[0]}
            S=[p for p in P if 2<p[0][2]-p[0][0]<7 and p[0][3]-p[0][1]<6 and x0-12<(p[0][0]+p[0][2])/2<x1+12 and abs((p[0][1]+p[0][3])/2-y)<20]
            pr=[(p,r) for n,p in enumerate(S) for r in S[n+1:] if twin(p,r)]
            if any(p[1][0] in ids and r[1][0] in ids for p,r in pr): z=None
            else:
                c=[z for z in pr if z[0][1][0] in ids or z[1][1][0] in ids]
                if not c:
                    SS=g['g'][1]+g['g'][2];B=[]
                    for c_ in q[1:]:
                        if c_[0]=='o': continue
                        b=[bbox(SS[i]) for i in c_[0]];l=min(t[0] for t in b);r=max(t[2] for t in b)
                        if len(c_)>1:
                            l=max(l,-1e9 if c_[1] is None else c_[1]/50);r=min(r,1e9 if c_[2] is None else c_[2]/50)
                        B.append((l-vx,r-vx))
                    m=max(B,key=lambda b:b[1]-b[0]);al='\u0627' in x[3][-4:];xe=m[0]+1.5 if al else (m[0]+m[1])/2
                    c=sorted(((abs((p[0][0]+p[0][2]+r[0][0]+r[0][2])/4-xe),n) for n,(p,r) in enumerate(pr)));c=[pr[c[0][1]]] if c and c[0][0]<8 else []
                z=c[0] if c else None
                if not z: left.append(k)
            if z:
                for p in z:
                    if p[1][0] not in ids: q.append([list(p[1])])
                done.append(k)
            if 'خَيْ{r' in x[3]:
                dm=[p for p in S if p[1][0] in {i for c in q[1:] if c[0]!='o' for i in c[0]}]
                if len(dm)>1:
                    l=min(p[0][0] for p in dm);bad={p[1][0] for p in dm if p[0][0]-l>5.2}
                    if bad: q[1:]=[c for c in q[1:] if c[0]=='o' or not set(c[0])&bad];done.append(k)
    return done,left
def dagger(O,WH,load,pieces):
    """المد على ألف خنجرية: الألف الصغيرة تاخد لون علامة المد اللي فوقها. ويحذف أي حكم فاضي من الرسم"""
    n=0;G={}
    for k,(pi,li,j,t) in WH.items():
        e=O[pi].get(k)
        if not e: continue
        for q in e:
            if q[0] in 'tn' and len(q)==2 and '\u0670\u0653' in t and q[1][0]!='o' and len(q[1])==1:
                if pi not in G: g=load(pi);G={pi:pieces(g,pi)}
                P=G[pi];s=next((p for p in P if set(p[1])&set(q[1][0])),None)
                if not s: continue
                c=(s[0][0]+s[0][2])/2;d=[p for p in P if p[0][2]-p[0][0]<3.4 and 4<p[0][3]-p[0][1]<10 and abs((p[0][0]+p[0][2])/2-c)<4 and -1.5<p[0][1]-s[0][1]<7]
                if len(d)==1: q.append([list(d[0][1])]);n+=1
        O[pi][k]=[q for q in e if len(q)>1]
        if not O[pi][k]: del O[pi][k]
    return n
def leen(O,WH,K,load,pieces):
    """«شيءٍ» مع النقل: جسم الهمزة بلون اللين، وعلامتا التنوين بلون النقل"""
    n=0;left=[]
    for a,L in K.items():
        for x in L:
            k=f'{a}:{x[0]}'
            if '{eء}{h' not in x[3] or k not in WH: continue
            pi=WH[k][0];e=O[pi].get(k) or [];q=next((q for q in e if q[0][-1]=='h'),None)
            if not q: left.append(k);continue
            ids={z for c in q[1:] if c[0]!='o' for z in c[0]};P=[p for p in pieces(load(pi),pi) if set(p[1])&ids]
            tw=[z for i,p in enumerate(P) for r in P[i+1:] if twin(p,r) for z in (*p[1],*r[1])];b=[p for p in P if not set(p[1])&set(tw)]
            if not tw or not b: left.append(k);continue
            q[1:]=[c for c in q[1:] if c[0]!='o' and set(c[0])&set(tw)];e.append(['e']+[[list(p[1])] for p in b]);n+=1
    return n,left
