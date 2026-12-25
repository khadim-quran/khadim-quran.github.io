# خريطة الحبر: لكل حرف ملوّن، منحنيات رسمه على صفحة المجمع نفسها (الحرف وحركته ونقطه وحدها).
# python3 inkmap.py <مجلد الموقع> <رواية> ...   يكتب riwayat/ink-<رواية>.json
import json,re,sys,io
import numpy as np, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon
from scipy.optimize import linear_sum_assignment as LSA
from pg import load,bbox
AR=re.compile('[\u0621-\u064a\u0671]')
def words(D):
    """صفحات من أسطر من (مفتاح الكلمة، نصها) بنفس عدّ المصحف"""
    c={};o=[]
    for p in D['p']:
        P=[]
        for l in p:
            if l==0: continue
            if not isinstance(l,list): P.append(None);continue
            L=[]
            for k,t in l:
                pre=''
                for x in t.split(' '):
                    z=re.match('^(.*)\u00a0([٠-٩]+)$',x);w,m=(z[1],z[2]) if z else (x,'')
                    if re.fullmatch('[٠-٩]+',w): m,w=w,''
                    if w and not AR.search(w):
                        if L and w!='۞': L[-1][1]+='\u00a0'+w
                        else: pre=w+'\u00a0'
                        if m: L.append(['','',1])
                        continue
                    if w: c[k]=c.get(k,0)+1;L.append([f'{k}:{c[k]}',pre+w,1 if m else 0]);pre=''
                    elif m:
                        if L and not L[-1][2] and L[-1][0].rsplit(':',1)[0]==k: L[-1][2]=1
                        else: L.append(['','',1])
            P.append(L)
        o.append(P)
    return o
class Font:
    def __init__(s,path):
        f=TTFont(path);f.flavor=None;b=io.BytesIO();f.save(b);s.f=f;s.gs=f.getGlyphSet();s.o=f.getGlyphOrder();s.h=hb.Font(hb.Face(b.getvalue()));s.c={};s.w={};s.em=f['head'].unitsPerEm
    def g(s,i):
        if i in s.c: return s.c[i]
        p=DecomposingRecordingPen(s.gs);s.gs[s.o[i]].draw(p);C=[];cur=None;last=None
        for op,a in p.value:
            if op=='moveTo': cur=[a[0]];last=a[0]
            elif op=='lineTo': cur.append(a[0]);last=a[0]
            elif op=='curveTo':
                P=[last,*a]
                for t in(.25,.5,.75,1): cur.append(tuple((1-t)**3*P[0][j]+3*t*(1-t)**2*P[1][j]+3*t*t*(1-t)*P[2][j]+t**3*P[3][j] for j in(0,1)))
                last=a[-1]
            elif op=='qCurveTo':
                a=list(a);q=last
                for n in range(len(a)-1):
                    e=a[n+1] if n==len(a)-2 else ((a[n][0]+a[n+1][0])/2,(a[n][1]+a[n+1][1])/2)
                    for t in(.34,.67,1): cur.append(tuple((1-t)**2*q[j]+2*t*(1-t)*a[n][j]+t*t*e[j] for j in(0,1)))
                    q=e
                last=a[-1]
            elif op in('closePath','endPath') and cur and len(cur)>2: C.append(cur)
        s.c[i]=C;return C
    def comps(s,t):
        """أجزاء الكلمة المتصلة: (الصندوق، {بداية الحرف: (يسار، يمين)})"""
        if t in s.w: return s.w[t]
        b=hb.Buffer();b.add_str(t);b.guess_segment_properties();b.cluster_level=hb.BufferClusterLevel.MONOTONE_CHARACTERS;L_=[(m.start(),m.end()) for m in re.finditer('ل[\u064b-\u065f\u0670\u06d6-\u06ed]*[اأإآٱ]',t)];hb.shape(s.h,b,{k:[(0,len(t),0)]+[(p,q,1) for p,q in L_] for k in('liga','rlig','calt')})
        x=0;A=[];gi=-1
        s.al=getattr(s,'al',{});cs={g.cluster for g in b.glyph_infos};s.al[t]={q-1:p for p,q in L_ if q-1 not in cs}
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            gi+=1
            for c in s.g(i.codepoint):
                q=Polygon([(u+x+p.x_offset,v+p.y_offset) for u,v in c]).buffer(0)
                if q.is_empty: continue
                A.append((q,i.cluster,x,x+p.x_advance,gi))
            x+=p.x_advance
        n=len(A);r=list(range(n))
        def F(i):
            while r[i]!=i:i=r[i]
            return i
        for i in range(n):
            for j in range(i):
                if A[i][4]!=A[j][4] and (A[i][3]==A[i][2] or A[j][3]==A[j][2]): continue
                a,c=A[i][0],A[j][0];u,v=a.bounds,c.bounds
                if u[0]<=v[2] and v[0]<=u[2] and u[1]<=v[3] and v[1]<=u[3] and a.intersects(c): r[F(i)]=F(j)
        G={}
        for i in range(n): G.setdefault(F(i),[]).append(A[i])
        o=[]
        for L in G.values():
            B=[q[0].bounds for q in L];bx=(min(z[0] for z in B),min(z[1] for z in B),max(z[2] for z in B),max(z[3] for z in B));d={}
            for q,k,x0,x1,_ in L:
                a=d.get(k,(9e9,-9e9));d[k]=(min(a[0],x0),max(a[1],x1)) if x1>x0 else (min(a[0],q.bounds[0]),max(a[1],q.bounds[2]))
            o.append((bx,d))
        s.w[t]=o;return o
def pieces(w,pi):
    """منحنيات الصفحة: الأجزاء (الصندوق، أرقام المنحنيات) بعد ضم الفراغات الداخلية إلى أصحابها"""
    S=w['g'][1]+w['g'][2];vx,vy=w['v'];B=[(lambda b:(b[0]-vx,b[1]-vy,b[2]-vx,b[3]-vy))(bbox(s)) for s in S];o=[];ar=[(b[2]-b[0])*(b[3]-b[1]) for b in B]
    P=[Polygon((lambda z:z if len(z)>3 else (z*4)[:4])([p for c in s if len(c)>1 for p in c[1]])) for s in S]
    par=[-1]*len(S)
    for i,b in enumerate(B):
        for j in range(max(0,i-6),min(len(S),i+7)):
            c=B[j]
            if j!=i and ar[j]>ar[i] and c[0]-.05<=b[0] and c[1]-.05<=b[1] and c[2]+.05>=b[2] and c[3]+.05>=b[3]:
                z=P[i].buffer(0);q=(z if not z.is_empty else P[i].centroid).representative_point()
                if (P[j] if P[j].is_valid else P[j].buffer(0)).contains(q): par[i]=j;break
    K={}
    for i in range(len(S)):
        r=i
        while par[r]>=0 and par[r]!=i:r=par[r]
        K.setdefault(r,[]).append(i)
    return [(B[r],sorted(v)) for r,v in K.items()]
def segs(mk):
    """من النص المعلّم: (النص، [(الرمز، البداية، النهاية)])"""
    t='';o=[];i=0
    for m in re.finditer(r'\{([a-z]+)([^}]*)\}|([^{}]+)',mk):
        if m[3]: t+=m[3]
        else: o.append((m[1],len(t),len(t)+len(m[2])));t+=m[2]
    return t,o
def run(S,r,extra=lambda *a:[]):
    R=f'{S}/riwayat/';D=json.load(open(R+r+'.json'));K=json.load(open(R+f'kh-{r}.json'));M={}
    for a in K:
        for x in K[a]: M[f'{a}:{x[0]}']=x
    F=Font(R+r+'.woff2');out=[];st=dict(seg=0,bad=0,far=0);W=words(D)
    flat=[[w for l in p if l for w in l if w[0]] for p in W];nx={}
    fl=[w for p in flat for w in p]
    for a,b in zip(fl,fl[1:]): nx[a[0]]=b[1]
    for pi,P in enumerate(W):
        w=load(r,pi+1,R[:-1]);pc=pieces(w,pi);O={};ln=w['l'];tp=w.get('t')
        def Y(b):
            y=(b[1]+b[3])/2
            return y
        rows=[[] for _ in P]
        for b,ids in pc:
            y=Y(b);sh=tp[1] if tp and y<tp[0] else 0;i=min(range(len(P)),key=lambda i:abs((ln[i]-4)-(y+sh)));rows[i].append((b,ids))
        sc=[]
        for li,L in enumerate(P):
            if not L: continue
            j=0
            for key,tt,m in L:
                if key:
                    x0,x1=w['x'][li][j]/10,w['x'][li][j+1]/10;j+=2
                    if len(sc)<60 and len(tt)>8:
                        E=F.comps(tt);sc.append((x1-x0)/(max(e[0][2] for e in E)-min(e[0][0] for e in E)))
                if m: j+=2
        S_=float(np.percentile(sc,35)) if sc else None
        for li,L in enumerate(P):
            if not L: continue
            X=w['x'][li];j=0
            for key,t,m in L:
                if key:
                    x0,x1=X[j]/10,X[j+1]/10;j+=2
                    sg=(segs(M[key][3])[1] if key in M else [])
                    if key in M and segs(M[key][3])[0]!=re.sub('^۞\u00a0','',t).split('\u00a0')[0] and segs(M[key][3])[0]!=t: st.setdefault('txt',[]).append((key,t,M[key][3]))
                    sg=sg+extra(key,t,nx.get(key,''),sg)
                    if sg:
                        off=t.find(segs(M[key][3])[0]) if key in M else 0
                        PC=[q for q in rows[li] if x0-.4<=(q[0][0]+q[0][2])/2<=x1+.4];E=F.comps(t)
                        if PC and E: O[key]=match(merge(sg,off,F.al.get(t,{})),0,t,PC,E,st,key,S_,(w,ids_pts))
                if m: j+=2
        for v in O.values():
            for _,R_,_c in v:
                for c in R_:
                    if len(c)>1 and c[0]!='o': c[1]=None if c[1] is None else c[1]+round(w['v'][0]*50);c[2]=None if c[2] is None else c[2]+round(w['v'][0]*50)
        out.append(O)
    return out,st
def merge(sg,off,al):
    # اللام ألف رسم واحد: الرمزان يجتمعان
    o=[]
    for c,a,b in sg:
        a+=off;b+=off;z=[al.get(i,i) for i in range(a,b)];a,b=min(z),max(z)+1
        if o and o[-1][1]<=a<o[-1][2] and any(a<=v<b for v in al.values()): o[-1]=(''.join(dict.fromkeys(c+o[-1][0])),min(a,o[-1][1]),max(b,o[-1][2]))
        else: o.append((c,a,b))
    return o
def ids_pts(w,ids):
    S=w['g'][1]+w['g'][2];return [p for i in ids for c in S[i] if len(c)>1 for p in c[1]]
def cutmap(bx,d,p,s,t):
    # المدّ الزائد في الرسم المطبوع يكون في الكاف أو النون الأخيرة، وإلا وُزّع على الكلمة
    f=(p[2]-p[0])/(bx[2]-bx[0]);ex=(p[2]-p[0])-(bx[2]-bx[0])*s;ks=sorted(d,key=lambda k:d[k][0]);w=[k for k in ks if t[k]=='ك'] or ([ks[0]] if t[ks[0]] in 'نبتف' else [])
    if ex<2 or not w: return lambda x:p[0]+(x-bx[0])*f
    a,b=max(bx[0],d[w[0]][0]),min(bx[2],d[w[0]][1])
    return lambda x:p[0]+(x-bx[0])*s+ex*min(1,max(0,(x-a)/(b-a)))
def match(sg,off,t,PC,E,st,key,S=None,G=None):
    ex0=min(e[0][0] for e in E);ex1=max(e[0][2] for e in E);px0=min(p[0][0] for p in PC);px1=max(p[0][2] for p in PC);sx=(px1-px0)/(ex1-ex0);s=S or sx
    P=np.array([p[0] for p in PC]);Q=np.array([e[0] for e in E],float);Q=np.stack([Q[:,0],-Q[:,3],Q[:,2],-Q[:,1]],1)
    cx=(Q[:,0]+Q[:,2])/2;hw=(Q[:,2]-Q[:,0])*s;hh=(Q[:,3]-Q[:,1])*s;cy=(Q[:,1]+Q[:,3])/2*s;pcx=(P[:,0]+P[:,2])/2;pcy=(P[:,1]+P[:,3])/2;pw=P[:,2]-P[:,0];ph=P[:,3]-P[:,1]
    X=px0+(cx-ex0)*sx;best=None
    # الحركات الصغيرة تُعرف بشكلها، وأجسام الحروف قد تُمدّ فلا يُعتدّ كثيرًا بعرضها
    sm=np.maximum(hw,hh);ps=np.maximum(pw,ph);u=S*1000 if S else 6;ts=9*(S/.0089 if S else 1)
    lg=lambda a,b:np.abs(np.log((a[:,None]+.4)/(b[None]+.4)))
    sz=np.where((sm[:,None]<ts)&(ps[None]<ts),4*lg(hw,pw)+4*lg(hh,ph),.15*np.abs(hw[:,None]-pw[None])+.4*np.abs(hh[:,None]-ph[None])+3*((sm[:,None]<ts)!=(ps[None]<ts)))
    # الإزاحة الرأسية: كل احتمال من الأجزاء الكبيرة
    bg=np.argsort(-hw*hh)[:3];pb=np.argsort(-pw*ph)[:3];DY=sorted({round(float(pcy[q]-cy[e]),1) for e in bg for q in pb})
    for dy,X0 in [(d_,x_) for d_ in DY for x_ in ([X,px0+(cx-ex0)*s,px1-(ex1-cx)*s] if abs(sx/s-1)>.06 else [X])]:
        x=X0
        for it in range(4):
            C=np.minimum(12,(1 if it else .7)*np.abs(x[:,None]-pcx[None])+.9*np.abs(cy[:,None]+dy-pcy[None])+sz)
            I,J=LSA(C);v=C[I,J].sum()+3*abs(len(E)-len(PC))
            if best is None or v<best[0]: best=(v,I,J,C)
            g=[(cx[a],pcx[b]) for a,b in zip(I,J) if C[a,b]<7]
            if len(g)<2: break
            g.sort();u=np.array(g);xs=[];ys=[]
            for a,b in g:
                if xs and (a-xs[-1])*s<.8: continue
                xs.append(a);ys.append(b)
            if len(xs)<2: break
            x=np.interp(cx,xs,ys);lo=cx<xs[0];hi=cx>xs[-1];x[lo]=ys[0]+(cx[lo]-xs[0])*s;x[hi]=ys[-1]+(cx[hi]-xs[-1])*s
    v,I,J,C=best;res=[]
    kp=[(i,q) for i,q in zip(I,J) if not((sm[i]<ts and ps[q]<ts and sz[i,q]>3.6) or (sm[i]<ts*.6)!=(ps[q]<ts*.6) and sz[i,q]>5)];I=np.array([a for a,b in kp],int);J=np.array([b for a,b in kp],int)
    if len(I): st.setdefault('avg',[]).append((key,round(float(np.mean([C[a,b] for a,b in kp])),1),len(E)-len(I)))
    # جسم مطبوع واحد يقابل جسمين في الخط: يُضمّان
    un=[i for i in range(len(E)) if i not in I and sm[i]>=ts*.6];E=list(E)
    for i in un:
        g=sorted((cx[a],pcx[b]) for a,b in zip(I,J));xi=np.interp(cx[i],[z[0] for z in g],[z[1] for z in g])
        for a,b in zip(I,J):
            if pw[b]*ph[b]>20 and pw[b]>hw[a]*1.35 and P[b][0]-1<=xi<=P[b][2]+1:
                A,B=E[a],E[i];E[a]=((min(A[0][0],B[0][0]),min(A[0][1],B[0][1]),max(A[0][2],B[0][2]),max(A[0][3],B[0][3])),{**A[1],**B[1]});break
    for code,a,b in sg:
        a+=off;b+=off;R=[];cost=0
        for i,q in zip(I,J):
            bx,d=E[i];p,ids=PC[q];cl=[k for k in d if a<=k<b]
            if not cl: continue
            cost=max(cost,C[i,q])
            if len(cl)==len(d): R.append([ids]);continue
            l=min(d[k][0] for k in cl);h=max(d[k][1] for k in cl);ot=[d[k] for k in d if k not in cl]
            g=cutmap(bx,d,p,s,t)
            L=None if not any(z[0]<l-1 for z in ot) else round(g(l)*50);H=None if not any(z[1]>h+1 for z in ot) else round(g(h)*50)
            R.append([ids,L,H])
        if code=='j':
            # نقطة التقليل تحت الحرف نفسه
            k0=a;w,fn=G
            for i,q in zip(I,J):
                bx,d=E[i];p,ids=PC[q]
                if k0 in d:
                    f=(p[2]-p[0])/(bx[2]-bx[0]);vx=w['v'][0];l=(p[0]+(d[k0][0]-bx[0])*f+vx)*50;h=(p[0]+(d[k0][1]-bx[0])*f+vx)*50;ps=[y for x,y in fn(w,ids) if l-20<=x<=h+20]
                    R.append(['o',round((l+h)/2),round(max(ps)+150)]);break
        if 'i' in code and re.search('[\u06ea\u06ed\u065c]',t[a:b]):
            # نقطة الإمالة والتقليل دائرة تحت الحرف
            w,_=G;SS=w['g'][1]+w['g'][2];k1=[(d[k][0]+d[k][1])/2 for bx,d in E for k in d if a<=k<b and bx[2]-bx[0]>300]
            c0=[q for q in range(len(PC)) if .2*ts<pw[q]<.75*ts and .8<pw[q]/max(ph[q],.1)<1.25 and sum(z[0]=='C' for z in SS[PC[q][1][0]])>=3 and pcy[q]>np.median(pcy)]
            if c0 and k1 and len(I):
                gg=sorted((cx[i],pcx[q]) for i,q in zip(I,J));xe=np.interp(k1[0],[z[0] for z in gg],[z[1] for z in gg]);q=min(c0,key=lambda q:abs(pcx[q]-xe))
                if abs(pcx[q]-xe)<ts*1.6 and not any(PC[q][1]==c[0] for c in R): R.append([PC[q][1]])
        if code in('t','n'):
            # المد: حرف المد وعلامة المد وحدهما. وعلامة المد تُعرف بشكلها
            w,_=G;SS=w['g'][1]+w['g'][2];dim=lambda q:(P[q][2]-P[q][0],P[q][3]-P[q][1])
            big={i for q in range(len(PC)) for i in PC[q][1] if ps[q]>=ts*.55 or dim(q)[1]>1.8*dim(q)[0]}
            R=[c for c in R if c[0][0] in big]
            md=[q for q in range(len(PC)) if .3*ts<dim(q)[0]<1.1*ts and dim(q)[0]>1.5*dim(q)[1] and sum(c[0]=='C' for c in SS[PC[q][1][0]])>=9 and not any(c[0]=='L' for c in SS[PC[q][1][0]]) and len(PC[q][1])==1 and pcy[q]<np.median(pcy)]
            k1=[(d[k][0]+d[k][1])/2 for bx,d in E for k in d if a<=k<b]
            if md and k1:
                gg=sorted((cx[i],pcx[q]) for i,q in zip(I,J));xe=np.interp(k1[0],[z[0] for z in gg],[z[1] for z in gg]);q=min(md,key=lambda q:abs(pcx[q]-xe))
                if abs(pcx[q]-xe)<ts*1.6: R.append([PC[q][1]])
        st['seg']+=1
        if not R: st['bad']+=1;st.setdefault('badk',[]).append((key,code,t[a:b]))
        elif cost>6: st['far']+=1;st.setdefault('fark',[]).append((key,code,round(float(cost),1)))
        res.append([code,R,round(float(cost),1)])
    return res
