# خريطة الحبر: لكل حرف ملوّن، منحنيات رسمه على صفحة المجمع نفسها (الحرف وحركته ونقطه وحدها).
# python3 inkmap.py <مجلد الموقع> <رواية> ...   يكتب riwayat/ink-<رواية>.json
import json,re,sys,io
import numpy as np, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon
from scipy.optimize import linear_sum_assignment as LSA
from pg import load,bbox
DBG=False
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
OV=json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/ink_fix.json'))
def run(S,r,extra=lambda *a:[]):
    R=f'{S}/riwayat/';D=json.load(open(R+r+'.json'));K=json.loads(open(R+f'kh-{r}.json',encoding='utf-8').read().replace('{eء}{h','{hء'));M={}  # همزة اللين مع تنوين النقل: تُفصل بعدها في tanween.leen
    for a in K:
        for x in K[a]: M[f'{a}:{x[0]}']=x
    F=Font(R+r+'.woff2');out=[];st=dict(seg=0,bad=0,far=0);W=words(D)
    flat=[[w for l in p if l for w in l if w[0]] for p in W];nx={}
    fl=[w for p in flat for w in p]
    for a,b in zip(fl,fl[1:]): nx[a[0]]=b[1]
    for pi,P in enumerate(W):
        w=load(r,pi+1,R[:-1]);pc=pieces(w,pi);O={};bxall={};ln=w['l'];tp=w.get('t')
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
            # الواو والياء الصغيرتان بعد هاء الضمير وميم الجمع قد تقعان على حد الكلمة: تُضمّان إلى كلمتهما وحدها
            own={};jj=0
            for key,t,m in L:
                if key:
                    if re.search('[\u06e5\u06e6]\u0653?[\u06d6-\u06dc]*(\u00a0|$)',t):
                        x0=X[jj]/10
                        for b,ids in rows[li]:
                            cx_=(b[0]+b[2])/2;q=(b[2]-b[0],b[3]-b[1]);y0=w['l'][li]
                            if x0-4.6<=cx_<=x0+3 and 3.2<max(q)<7 and b[1]-y0>-9 and b[3]-y0<6.2 and not (q[0]>1.5*q[1] and b[1]-y0>.6): own[ids[0]]=key
                    jj+=2
                if m: jj+=2
            bxs=linebox(L,X,[q for q in rows[li] if q[1][0] not in own],F,S_,w['l'][li],st) if S_ else {}
            for key,t,m in L:
                if key:
                    x0,x1=X[j]/10,X[j+1]/10;j+=2
                    if key in bxs: x0,x1=bxs[key]
                    bxall[key]=(x0,x1)
                    sg=(segs(M[key][3])[1] if key in M else [])
                    if key in M and segs(M[key][3])[0]!=re.sub('^۞\u00a0','',t).split('\u00a0')[0] and segs(M[key][3])[0]!=t: st.setdefault('txt',[]).append((key,t,M[key][3]))
                    off=max(0,t.find(segs(M[key][3])[0])) if key in M else 0;sg=[(c,a+off,b+off) for c,a,b in sg]
                    sg=sg+extra(key,t,nx.get(key,''),sg)
                    if sg:
                        PC=[q for q in rows[li] if (own[q[1][0]]==key if q[1][0] in own else x0-.4<=(q[0][0]+q[0][2])/2<=x1+.4)];E=F.comps(t)
                        if PC and E:
                            sq=merge(sg,0,F.al.get(t,{}));go=lambda PC,s_:match(sq,0,t,PC,E,s_,key,S_,(w,ids_pts),w['l'][li])
                            s0={'seg':0,'bad':0,'far':0};rs=go(PC,s0)
                            if s0['bad'] or s0['far']:
                                # حد الكلمة في بيانات الصفحة منزاح أحيانًا بحرف: نجرب الحدود القريبة، ولا نأخذ إلا الأقرب شكلًا بفارق واضح
                                AL=sorted([q for q in rows[li] if x0-22<=(q[0][0]+q[0][2])/2<=x1+22 and own.get(q[1][0],key)==key],key=lambda q:q[0][0]+q[0][2]);ct=lambda q:(q[0][0]+q[0][2])/2
                                BL=sorted({round(ct(q),1)-.05 for q in AL if abs(ct(q)-x0)<22})+[x0-.4];BR=sorted({round(ct(q),1)+.05 for q in AL if abs(ct(q)-x1)<22})+[x1+.4];best=(s0['v']+4*s0['bad']-(.2 if s0['bad'] else 3.5),None)
                                near=lambda L,x,n=9:sorted(L,key=lambda z:abs(z-x))[:n]
                                for bl in near(BL,x0-.4):
                                    for br in near(BR,x1+.4):
                                        if br-bl<.5*(x1-x0) : continue
                                        P2=[q for q in AL if bl<=ct(q)<=br or own.get(q[1][0])==key]
                                        if len(P2)<.6*len(PC): continue
                                        s2={'seg':0,'bad':0,'far':0};r2=go(P2,s2);v2=s2['v']+.05*(abs(bl-x0)+abs(br-x1))+4*s2['bad']
                                        if v2<best[0]: best=(v2,(r2,s2))
                                if best[1]: rs,s0=best[1];st['shift']=st.get('shift',0)+1;st.setdefault('shiftk',[]).append(key)
                            # كل حرف ملوّن لازم يكون فيه جسم الحرف نفسه لا حركته وحدها: وإلا جُرّبت الحدود القريبة بترتيب الحروف
                            if not whole(sq,t,rs,w,y0=w['l'][li]):
                                AL=sorted([q for q in rows[li] if x0-24<=(q[0][0]+q[0][2])/2<=x1+24 and own.get(q[1][0],key)==key],key=lambda q:q[0][0]+q[0][2]);ct=lambda q:(q[0][0]+q[0][2])/2;best=None
                                BL=[x0-.4]+[round(ct(q),1)-.05 for q in AL if abs(ct(q)-x0)<24];BR=[x1+.4]+[round(ct(q),1)+.05 for q in AL if abs(ct(q)-x1)<24]
                                for bl in BL:
                                    for br in BR:
                                        if br-bl<.4*(x1-x0): continue
                                        P2=[q for q in AL if bl<=ct(q)<=br or own.get(q[1][0])==key]
                                        if len(P2)<.5*len(PC): continue
                                        s2={'seg':0,'bad':0,'far':0,'force':1};r2=go(P2,s2)
                                        if 'fb' not in s2 or s2['bad'] or not whole(sq,t,r2,w,y0=w['l'][li]): continue
                                        v2=s2['fb']+.08*(abs(bl-x0)+abs(br-x1))
                                        if best is None or v2<best[0]: best=(v2,r2,s2)
                                if best: rs,s0=best[1:];st.setdefault('lastk',[]).append((key,round(best[0],1)))
                                else: st.setdefault('partk',[]).append(key)
                            for z,v in s0.items():
                                if z in('v','fb','force'): continue
                                if isinstance(v,list): st.setdefault(z,[]).extend(v)
                                else: st[z]=st.get(z,0)+v
                            O[key]=rs
                if m: j+=2
        # الألف أول الكلمة: هي آخر جسم على اليمين دائمًا
        for li,L in enumerate(P):
            for z in L or []:
                if z[0] and z[0] in O and re.match('[اأإآ]',z[1]) and O[z[0]] and z[0] in M and re.match(r'\{[a-z]+[اأإآ][\u064b-\u065f\u06d6-\u06ed]*\}',M[z[0]][3]):
                    q=O[z[0]][0];x0,x1=bxall.get(z[0],(0,0));al=[(b[2],b,ids) for b,ids in rows[li] if b[3]-b[1]>9 and b[2]-b[0]<9 and x0-.4<=(b[0]+b[2])/2<=x1+.4 and b[3]-w['l'][li]>-5]
                    got=[bbox((w['g'][1]+w['g'][2])[y[0][0]])[2]-w['v'][0] for y in q[1] if y[0]!='o']
                    if al and got and max(al)[0]-max(got)>4: q[1]=[[max(al)[2]]];st.setdefault('alk',[]).append(z[0])
        # علامة المد التي مالت خارج حد الكلمة: أقرب علامة مد (بشكل منحناها) لم يأخذها مد آخر
        SS=w['g'][1]+w['g'][2];sig=lambda ids:len(ids)==1 and (lambda b,l,c:c>=7 and l<3 and 4.2<b[2]-b[0]<9 and b[2]-b[0]>1.5*(b[3]-b[1]))(bbox(SS[ids[0]]),sum(z[0]=='L' for z in SS[ids[0]]),sum(z[0]=='C' for z in SS[ids[0]]))
        strong=lambda ids:sig(ids) and sum(z[0]=='C' for z in SS[ids[0]])>=9;used={z[0][0] for v in O.values() for q in v for z in q[1] if z[0]!='o' and len(z[0])==1 and strong(z[0])}
        for li,L in enumerate(P):
            j=0
            for z in L or []:
                if z[0]:
                    x0,x1=w['x'][li][j]/10,w['x'][li][j+1]/10;j+=2;key,tt=z[0],z[1]
                    for q in O.get(key,[]):
                        if q[0] not in('t','n') or any(y[0]!='o' and len(y[0])==1 and strong(y[0]) for y in q[1]): continue
                        Bd=[(max(bbox(SS[i])[0] for i in y[0][:1]),y) for y in q[1] if y[0]!='o'];lam=re.search('لَ\u0670\u0653',tt)
                        if not Bd: continue
                        y0=w['l'][li];cs=[]
                        if lam:
                            E=F.comps(tt);e0=min(e[0][0] for e in E);e1=max(e[0][2] for e in E);k_=lam.start();c_=[d[k_] for b,d in E if k_ in d];xe=x0+((c_[0][0]+c_[0][1])/2-e0)/(e1-e0)*(x1-x0) if c_ else (x0+x1)/2;lim=16
                        else:
                            y=Bd[0][1];bb=[bbox(SS[i]) for i in y[0]];l=min(b[0] for b in bb)-w['v'][0];h=max(b[2] for b in bb)-w['v'][0]
                            if len(y)>1: l=max(l,-1e9 if y[1] is None else y[1]/50-w['v'][0]);h=min(h,1e9 if y[2] is None else y[2]/50-w['v'][0])
                            ya=bool(re.search('[ىے]\u0670?\u0653[\u06d6-\u06dc]*(\u00a0|$)',tt));xe=l if h-l>9 and not ya else (l+h)/2;lim=15 if ya else 9
                        for b,ids in rows[li]:
                            if strong(ids) and ids[0] not in used and b[1]-y0<-7: cs.append((abs((b[0]+b[2])/2-xe),ids))
                        if cs and min(cs)[0]<lim:
                            ids=min(cs)[1];used.add(ids[0]);q[1]=[[ids]] if lam else q[1]+[[ids]];st.setdefault('mdk',[]).append(key)
                        else: st.setdefault('nomd',[]).append(key)
                if z[2]: j+=2
        # مواضع قليلة حُددت بالعين على صفحة المجمع: {الموضع: {ترتيب الرمز: أرقام الأجزاء}}، و«+» زيادة على الموجود، و«-» حذف منه
        gp={i[0]:i for _,i in pc}
        for k,v in (OV.items() if r=='warsh' else []):
            if k in O:
                for n_,V in v.items():
                    if n_[0]=='+':
                        q=[q for q in O[k] if q[0]==n_[1:]][0];q[1]=q[1]+[[gp[z]] for z in V if [gp[z]] not in q[1]];continue
                    if n_[0]=='-':
                        for q in O[k]:
                            if q[0]==n_[1:]: q[1]=[c for c in q[1] if c[0]=='o' or not {z for z in (c[0][1] if isinstance(c[0],tuple) else c[0])}&set(V)]
                        continue
                    O[k][int(n_)][1]=[[gp[z]] if isinstance(z,int) else [gp[z[0]],z[1],z[2]] for z in V]
        for v in O.values():
            for _,R_,_c in v:
                for c in R_:
                    if len(c)>1 and c[0]!='o': c[1]=None if c[1] is None else c[1]+round(w['v'][0]*50);c[2]=None if c[2] is None else c[2]+round(w['v'][0]*50)
        out.append(O)
    return out,st
def linebox(L,X,row,F,S,y0,st):
    """حدود الكلمات في السطر من ترتيب أجسام الحروف فيه كله: يُرجع الحد المصحح للكلمة التي ينزاح حدها فقط"""
    ts=9*S/.0089;A=[];j=0;W=[]
    for key,t,m in L:
        if key:
            x0,x1=X[j]/10,X[j+1]/10;j+=2;E=F.comps(t);W.append((key,x0,x1))
            if E:
                e0=min(e[0][0] for e in E);e1=max(e[0][2] for e in E);f=(x1-x0)/(e1-e0);o=[]
                for b,d in E:
                    b=(b[0],-b[3],b[2],-b[1]);h=(b[3]-b[1])*S;wd=(b[2]-b[0])*S
                    if max(h,wd)<ts*.42 or not(b[3]*S>-.6 or h>ts) or h<.25*ts or max(h,wd)<.75*ts and b[1]*S>.3 or not any('\u0621'<=t[k]<='\u064a' or t[k] in '\u06d2\u06d3' for k in d): continue
                    o.append((x0+(b[2]-e0)*f,x0+(b[0]-e0)*f,wd,h,len(W)-1))
                A+=sorted(o,key=lambda z:-z[0])
        if m: j+=2
    B=[]
    for b,ids in row:
        wd=b[2]-b[0];h=b[3]-b[1];T=b[1]-y0;D=b[3]-y0
        if max(h,wd)<ts*.42 or not(D>-.6 or h>ts*1.05) or h<.25*ts or max(h,wd)<.75*ts and T>.3: continue
        B.append((b[2],b[0],wd,h,ids[0]))
    B.sort(key=lambda z:-z[0]);n,m=len(A),len(B)
    if not n or not m: return {}
    def pc(a,b):
        wa=sum(z[2] for z in a) if len(a)>1 else a[0][2];ha=max(z[3] for z in a);wb=b[0][0]-b[-1][1] if len(b)>1 else b[0][2];hb_=max(z[3] for z in b)
        xa=(a[0][0]+a[-1][1])/2;xb=(b[0][0]+b[-1][1])/2;return min(9,(.05*(wb-wa) if wb>wa else .3*(wa-wb)))+min(9,.45*abs(ha-hb_))+min(8,.13*abs(xa-xb))
    D=[[1e9]*(m+1) for _ in range(n+1)];Z={};D[0][0]=0
    for i in range(n+1):
        for q in range(m+1):
            if not i and not q: continue
            c=[]
            if i: c.append((D[i-1][q]+7,1,0))
            if q: c.append((D[i][q-1]+7,0,1))
            if i and q: c.append((D[i-1][q-1]+pc(A[i-1:i],B[q-1:q]),1,1))
            if i>1 and q and A[i-1][4]==A[i-2][4]: c.append((D[i-2][q-1]+pc(A[i-2:i],B[q-1:q])+2.5,2,1))
            if i and q>1: c.append((D[i-1][q-2]+pc(A[i-1:i],B[q-2:q])+4,1,2))
            D[i][q],u,v=min(c);Z[i,q]=(u,v)
    own={};mis=set();i,q=n,m
    while i or q:
        u,v=Z[i,q]
        if u and v:
            for a in A[i-u:i]: own.setdefault(a[4],[]).extend(B[q-v:q])
        elif u: mis.add(A[i-1][4])
        i-=u;q-=v
    o={};ex={k:(min(b[1] for b in v),max(b[0] for b in v)) for k,v in own.items()}
    for k,(key,x0,x1) in enumerate(W):
        if k not in own or k in mis: continue
        mine={b[4] for b in own[k]};old={b[4] for b in B if x0-.4<=(b[0]+b[1])/2<=x1+.4}
        if mine==old or sum(max(b[2],b[3]) for b in B if b[4] in mine^old)<ts*.6: continue
        l,h=ex[k]
        # الحد في منتصف الفراغ مع الجارتين
        r_=max((ex[z][1] for z in ex if z>k),default=l-8);g=min((ex[z][0] for z in ex if z<k),default=h+8)
        if r_>l+6 or g<h-6: continue
        o[key]=(max(l-5,(l+r_)/2) if r_<l else (l+r_)/2,min(h+5,(h+g)/2));st.setdefault('linek',[]).append(key)
    return o
def whole(sq,t,rs,w,y0):
    SS=w['g'][1]+w['g'][2];vy=w['v'][1]
    for (c,a,b),(c_,R,_) in zip(sq,rs):
        if not re.search('[\u0621-\u064a\u06d2\u06d3]',t[a:b]): continue
        for z in R:
            if z[0]=='o': continue
            B=[bbox(SS[i]) for i in z[0]];T=min(v[1] for v in B)-vy-y0;D=max(v[3] for v in B)-vy-y0;W=max(v[2] for v in B)-min(v[0] for v in B)
            if len(z)>1 or (max(W,D-T)>3.6 and D>-2.2 or D-T>8) and not(T>.3 and max(W,D-T)<8): break
        else: return False
    return True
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
def mini(t,PC,y0,S):
    """الواو أو الياء الصغيرة آخر الكلمة، وعلامة المد فوقها، بشكلهما ومكانهما في الرسم"""
    k=(S or .0089)/.0089;o=[(b,i) for b,i in PC if 2.4*k<max(b[2]-b[0],b[3]-b[1])<7*k and b[1]-y0>-10*k and b[3]-y0<6.5*k]
    fl=lambda b:b[2]-b[0]>1.6*(b[3]-b[1]);ya='\u06e6' in t
    B=[(b,i) for b,i in o if b[1]-y0>-5.5*k and (b[3]-b[1])>2.3*k and (not fl(b))]
    B=sorted(B,key=lambda z:z[0][0])
    for b,i in B:
        c=(b[0]+b[2])/2
        M=[(d,a) for d,a in o if fl(d) and abs((d[0]+d[2])/2-c)<3.2*k and -1.2*k<b[1]-d[3]<3.5*k]
        if '\u0653' not in t: return [i]
        if M: return [i,min(M,key=lambda z:b[1]-z[0][3])[1]]
    return None
def match(sg,off,t,PC,E,st,key,S=None,G=None,y0=0):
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
    # أجسام الحروف بترتيبها على السطر: إن تساوى عددها قوبل كل جسم بنظيره، ولو مُدّ في الطباعة
    y1=[(p[0][1]-y0,p[0][3]-y0) for p in PC];bE=[i for i in range(len(E)) if sm[i]>=ts*.42 and (Q[i,3]*s>-.6 or hh[i]>ts) and hh[i]>.25*ts and any('\u0621'<=t[k]<='\u064a' or t[k] in '\u06d2\u06d3' for k in E[i][1])and not(max(hw[i],hh[i])<.75*ts and Q[i,1]*s>.3)];bP=[q for q in range(len(PC)) if ps[q]>=ts*.42 and (y1[q][1]>-.6 or ph[q]>ts*1.05) and ph[q]>.25*ts and not(ps[q]<.75*ts and y1[q][0]>.3)]
    bE.sort(key=lambda i:-Q[i,2]);bP.sort(key=lambda q:-P[q,2]);FB=None
    if DBG: print(key,'ts',ts,'y0',y0,[(''.join(t[k] for k in E[i][1]),round(hw[i],1),round(hh[i],1)) for i in bE],[(PC[q][1][0],round(pw[q],1),round(ph[q],1)) for q in bP])
    if y0 and bE and len(bE)==len(bP):
        z=[(pw[q]+1)/(hw[i]+1) for i,q in zip(bE,bP)]
        if max(z)<5 and min(z)>.45 and all(abs(hh[i]-ph[q])<.7*max(hh[i],ph[q])+2 for i,q in zip(bE,bP)):
            FB=list(zip(bE,bP));xs=[];ys=[]
            for i,q in FB[::-1]:
                for a,b in((Q[i,0],P[q,0]),(Q[i,2],P[q,2])):
                    if xs and (a<=xs[-1]+20 or b<=ys[-1]): continue
                    xs.append(a);ys.append(b)
            x=np.interp(cx,xs,ys);lo=cx<xs[0];hi=cx>xs[-1];x[lo]=ys[0]+(cx[lo]-xs[0])*s;x[hi]=ys[-1]+(cx[hi]-xs[-1])*s
            C=np.minimum(12,.8*np.abs(x[:,None]-pcx[None])+.9*np.abs(cy[:,None]+y0-pcy[None])+sz);C[bE,:]=30;C[:,bP]=30
            for i,q in FB: C[i,q]=.08*abs(hw[i]-pw[q])+.3*abs(hh[i]-ph[q])
            I,J=LSA(C);b2=(0,I,J,C);st['fb']=float(C[I,J].sum()+3*(len(E)+len(PC)-2*len(I)))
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
    v,I,J,C=best;res=[];st['v']=float(v)
    # إن خالفت المقابلة ترتيب الحروف أُخذ الترتيب
    if FB:
        mp=dict(zip(I,J))
        if st.get('force') or any(mp.get(i)!=q or C[i,q]>=12 for i,q in FB): _,I,J,C=b2;st['ord']=st.get('ord',0)+1;st.setdefault('ordk',[]).append(key)
    kp=[(i,q) for i,q in zip(I,J) if not((sm[i]<ts and ps[q]<ts and sz[i,q]>3.6) or (sm[i]<ts*.6)!=(ps[q]<ts*.6) and sz[i,q]>5)];I=np.array([a for a,b in kp],int);J=np.array([b for a,b in kp],int)
    if len(I): st.setdefault('avg',[]).append((key,round(float(np.mean([C[a,b] for a,b in kp])),1),len(E)-len(I)))
    # جسم مطبوع واحد يقابل جسمين في الخط: يُضمّان
    un=[i for i in range(len(E)) if i not in I and sm[i]>=ts*.6];E=list(E)
    for i in (un if len(I) else []):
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
            md=[q for q in range(len(PC)) if .3*ts<dim(q)[0]<1.1*ts and dim(q)[0]>1.5*dim(q)[1] and sum(c[0]=='C' for c in SS[PC[q][1][0]])>=9 and not any(c[0]=='L' for c in SS[PC[q][1][0]]) and len(PC[q][1])==1 and pcy[q]<(y0-6 if y0 else np.median(pcy))]
            k1=[(d[k][0]+d[k][1])/2 for bx,d in E for k in d if a<=k<b]
            if md and k1:
                gg=sorted((cx[i],pcx[q]) for i,q in zip(I,J));xe=np.interp(k1[0],[z[0] for z in gg],[z[1] for z in gg]);q=min(md,key=lambda q:abs(pcx[q]-xe))
                if abs(pcx[q]-xe)<ts*1.6:
                    if t[a]=='\u0670' and t[max(0,a-2):a]=='لَ' : R=[]
                    if [PC[q][1]] not in R: R.append([PC[q][1]])
        if not R and re.fullmatch('\u0670\u0653?',t[a:b]) and a and t[a-1] in '\u064e\u0640':
            # الألف الصغيرة بعد اللام خطٌّ مائل متصل بها في الرسم: تُلوَّن مع لامها
            L_=t.rfind('ل',0,a)
            for i,q in zip(I,J):
                bx,d=E[i];p,ids=PC[q]
                if L_>=a-3 and L_ in d and p[3]-p[1]>9:
                    g=cutmap(bx,d,p,s,t);z=[k for k in d if k<L_];y=[k for k in d if k>a];R.append([ids,None if not y else round(g(d[L_][0])*50)-60,None if not z else round(g(d[L_][1])*50)]);break
        if re.search('[\u06e5\u06e6]',t[a:b]) and not re.search('[\u0621-\u064a]',t[a:b]) and re.match('\u0653?[\u06d6-\u06dc]*(\u00a0|$)',t[max(q.end() for q in re.finditer('[\u06e5\u06e6]',t)):]):
            z=mini(t[a:b],PC,y0,S)
            if z: R=[[i] for i in z];cost=0
            else: st.setdefault('mini',[]).append(key)
        if not R and re.fullmatch('\u0670\u0653?',t[a:b]) and len(I):
            # الألف الصغيرة خط قائم رفيع: أقرب خط مثله فوق السطر لم يقابله حرف آخر
            gg=sorted((cx[i],pcx[q]) for i,q in zip(I,J));k_=[k for k in range(a-1,-1,-1) if any(k in E[i][1] for i in I)];k_=k_[0] if k_ else None
            c1=[q for q in range(len(PC)) if 4<ph[q]*.0089/(S or .0089)<9 and ph[q]>1.6*pw[q] and pcy[q]<y0-3]
            if c1 and k_ is not None:
                xe=min(np.interp((E[i][1][k_][0]+E[i][1][k_][1])/2,[z[0] for z in gg],[z[1] for z in gg]) for i in I if k_ in E[i][1]);q=min(c1,key=lambda q:abs(pcx[q]-xe+3))
                if abs(pcx[q]-xe+3)<7: R.append([PC[q][1]])
        if not R and t[a:b]=='\u06e7': continue
        st['seg']+=1
        if not R: st['bad']+=1;st.setdefault('badk',[]).append((key,code,t[a:b]))
        elif cost>6: st['far']+=1;st.setdefault('fark',[]).append((key,code,round(float(cost),1)))
        res.append([code,R,round(float(cost),1)])
    return res
