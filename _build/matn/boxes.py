# -*- coding: utf-8 -*-
"""مكان كل كلمة على صفحة نسخة الشيخ: من نص البيت ومواضع سطوره (seg.py). python3 boxes.py <مجلد seg> <متن> <نص.json> <الناتج.json>
النص يخدم التسميع والبحث وتحديد الكلمات، والمعروض للطالب هو صفحة الشيخ نفسها."""
import sys,json,re,os,numpy as np
from PIL import Image,ImageFont
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
A,m,T,O=sys.argv[1:5];S=json.load(open(f'{A}/{m}.json'));V=S['V'];t=json.load(open(T))
from fontTools.ttLib import TTFont;import tempfile;Z=tempfile.mktemp('.ttf');f_=TTFont(H+'/../../fonts/scheherazade-400.woff2');f_.flavor=None;f_.save(Z)
F=ImageFont.truetype(Z,100,layout_engine=ImageFont.Layout.RAQM);IM={};C={}
def pg(p):
    if p not in IM: IM[p]=np.asarray(Image.open(f'{A}/{m}/p-{p:02d}.png').convert('RGB')).min(2)<150
    return IM[p]
def clean(s):
    s=re.sub('اْل','الْ',s);s=re.sub('ال([\u064e\u064f\u0650])([\u0621-\u064a])\u0651',r'ال\2ّ\1',s);s=s.replace('\u0640','')
    w=[]
    for x in s.split():
        L=len(re.findall('[\u0621-\u064a]',x))
        if L==0: 
            if w: w[-1]+=re.sub('[^\u064b-\u0652]','',x)
            continue
        if w and len(re.findall('[\u0621-\u064a]',w[-1]))==1 and w[-1][0] in 'لبكفو': w[-1]+=x;continue
        w.append(x)
    return w
def wd(x):
    x=re.sub('[^\u0621-\u0652]','',x)
    if x not in C: C[x]=F.getlength(x)+18
    return C[x]
def U_(ys,w): # صفوف إطار الصفحة: ما بعد أول صف حبره يملأ العرض لا يدخل
    f=np.where(ys>.55*w)[0];f=f[f>len(ys)*.5];m=np.zeros(len(ys),bool)
    if len(f): m[max(0,f[0]-6):]=True
    return m
def segs(v):
    a=pg(v['p']);o=[]
    def one(b,l,r,first=False):
        x,y,w,h=b;band=a[y+8:y+h-8,x+l:x+r];ys=band.sum(1);ys=np.where(U_(ys,r-l),0,ys);c=int(np.argmax(np.convolve(ys,np.ones(9),'same')))
        core=band[max(0,c-20):c+13];col=core.any(0)
        # حبر السطر المجاور لا يدخل: القطع البعيدة عن معظم الشطر تُترك
        xs=np.where(col)[0];pt=np.split(xs,np.where(np.diff(xs)>60)[0]+1);big=max(pt,key=lambda p:core[:,p].sum());keep=[p for p in pt if core[:,p].sum()>.12*core[:,big].sum() or (len(p)>14 and min(abs(p[0]-big[-1]),abs(big[0]-p[-1]))<75)]
        lo,hi=min(p[0] for p in keep),max(p[-1] for p in keep);col=col.copy();col[:lo]=False;col[hi+1:]=False
        g=dict(x0=x+l+int(lo),x1=x+l+int(hi)+1,col=col,o=x+l,y=y+8+c)
        if first: # الشرطة بعد رقم البيت
            from scipy.ndimage import label,find_objects
            R=band[:,-185:] if r-l>185 else band;lb,k=label(R,np.ones((3,3)));z=[]
            for q in find_objects(lb):
                hh,ww=q[0].stop-q[0].start,q[1].stop-q[1].start
                if hh<=9 and 9<=ww<=26 and abs((q[0].start+q[0].stop)/2-c)<22: z.append(q[1].start)
            if z: g['x1']=x+l+(R is not band and r-l-185)+max(z)-1;g['dash']=1;g['col'][g['x1']-x-l:]=False
        return g
    b=v['b'];n=int(b[0][2]*.0)
    if v['s']==1:
        s=v['x']-b[0][0];o=[one(b[0],s,b[0][2],True),one(b[0],0,s)]
    else:o=[one(b[0],0,b[0][2],True),one(b[1],0,b[1][2])]
    # الرقم المطبوع في أول الشطر: ينتهي عند الشرطة
    return o
def num(n): return F.getlength('-'+str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')))*1.0+22
def fit(sg,W,first,n):
    """يقسم الشطر (من اليمين) على كلمات أطوالها المتوقعة W، ويختار الفراغات الأقرب. يرجع (كلفة، حدود)"""
    U=([num(n)] if first else [])+W;tot=sum(U);L=sg['x1']-sg['x0'];k=L/tot;col=sg['col'];o=sg['o'];gaps=[sg['x1']]
    d=np.diff(np.r_[1,col.astype(int),1]);st=np.where(d==-1)[0];en=np.where(d==1)[0]
    G=[(o+(a+b)/2,b-a) for a,b in zip(st,en) if sg['x0']<o+a and o+b<sg['x1']];G.sort(key=lambda z:-z[0])
    X=[(sg['x1'],99)]+G+[(sg['x0'],99)];N=len(X);n_=len(U);INF=1e9
    D=[[INF]*N for _ in range(n_+1)];B=[[0]*N for _ in range(n_+1)];D[0][0]=0
    for i in range(1,n_+1):
        e=U[i-1]*k
        for j in range(i,N if i==n_ else N-1):
            bs=INF
            for q in range(j-1,-1,-1):
                w=X[q][0]-X[j][0]
                if w>e*2+60:break
                if D[i-1][q]<INF:
                    c=D[i-1][q]+((w-e)/(e*.5+14))**2-min(X[j][1],14)*.035
                    if c<bs:bs=c;B[i][j]=q
            D[i][j]=bs
    if D[n_][N-1]>=INF: # لا تكفي الفراغات: تقسيم بالنسبة
        cs=np.r_[0,np.cumsum(U)]*k;return 50,[sg['x1']-c for c in cs][(1 if first else 0):]
    r=[N-1];
    for i in range(n_,0,-1): r.append(B[i][r[-1]])
    r=[X[q][0] for q in r[::-1]];return D[n_][N-1],r[(1 if first else 0):]
out=[];bad=[]
for n,(v,x) in enumerate(zip(V,t),1):
    ws=clean(x[0]+' '+x[1]);h0=len(clean(x[0]));sg=segs(v);W=[wd(w) for w in ws];best=None
    for h in [h0]:
        ds=sg[0].get('dash');a=fit(sg[0],W[:h],not ds,n);b=fit(sg[1],W[h:],False,n);ka=(sg[0]['x1']-sg[0]['x0'])/(sum(W[:h])+(0 if ds else num(n)));kb=(sg[1]['x1']-sg[1]['x0'])/sum(W[h:])
        c=a[0]+b[0]+30*abs(np.log(ka/kb))+(0 if h==h0 else 12)
        if best is None or c<best[0]:best=(c,h,a[1],b[1])
    c,h,a,b=best;bx=[[round(a[i+1]),round(a[i])] for i in range(h)]+[[round(b[i+1]),round(b[i])] for i in range(len(ws)-h)]
    out.append(dict(w=ws,h=h,x=bx,y=[sg[0]['y'],sg[1]['y']]));bad.append((round(float(c/len(ws)),2),n,bool(ds)))
json.dump(out,open(O,'w'),ensure_ascii=False,separators=(',',':'))
bad.sort(reverse=True);print(m,len(out),'متوسط',round(sum(b[0] for b in bad)/len(bad),2),'أصعب',[b[:2] for b in bad[:14]],'بلا شرطة',[b[1] for b in bad if not b[2]][:30])
