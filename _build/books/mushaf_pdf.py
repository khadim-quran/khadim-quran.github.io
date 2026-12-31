"""ضغط مصحف مصوّر: الإطار صورة مشتركة للصفحات، والنص طبقة حبر بلا رموز مشتركة (JBIG2 generic)، وما تغيّر من الإطار والفواصل صورة واحدة للصفحة.
يحتاج برنامج jbig2enc (مساره في JB) وpypdfium2 وpikepdf وscipy. الأصلان من archive.org: EQuran00001 (green.pdf) وMushafMadinaHafsWasat1440 (m1440.pdf). RANGE=0,625 و0,640.
BLANK=1 MIN=3 FINE='-170,-190,700,-42;-170,845,700,920;-170,-42,-42,845;547,-42,700,845' W=750 TH=140 Q=68 RANGE=$1 TITLE='مصحف المدينة النبوية، إصدار ١٤٢١هـ (طُبعت النسخة عام ١٤٢٩هـ)' python3 mushaf_pdf.py dl/green.pdf $2
SIG=265,75,355,118 FINE='60,-51,235,-13;370,-51,600,-13;285,1049,370,1086;-160,-140,800,-61;-160,1097,800,1170;-160,-61,-62,1097;718,-61,800,1097' W=930 TH=140 Q=46 SS=2 RANGE=$1 TITLE='مصحف المدينة النبوية، طبعة ١٤٤٠هـ' python3 mushaf_pdf.py dl/m1440.pdf $2
ثم تُنقل أول 3 صفحات (الأغلفة) إلى آخر الملف، فيصير رقم صفحة الملف رقم صفحة المصحف. وتُقابَل كل صفحة بأصلها قبل النشر."""
import sys,io,subprocess,tempfile,os,zlib,numpy as np,pypdfium2 as P,pikepdf
from PIL import Image,ImageFilter
from scipy import ndimage as N
from multiprocessing import Pool
IN,OUT=sys.argv[1:3];SIG=tuple(map(int,os.environ['SIG'].split(','))) if os.environ.get('SIG') else None;W=int(os.environ.get('W',930));UP=2;TH=int(os.environ.get('TH',140));Q=int(os.environ.get('Q',55));B=16;LO=int(os.environ.get('LO',0));PD=int(os.environ.get('PD',9));RT=int(os.environ.get('RT',95));DT=int(os.environ.get('DT',34))
JB=os.path.dirname(os.path.abspath(__file__))+'/jb/b/jbig2'
_d=None
def pg(i):
    global _d
    if _d is None:_d=P.PdfDocument(IN)
    p=_d[i];w,h=p.get_size();return p.render(scale=W/w).to_pil().convert('RGB').resize((W,round(W*h/w)))
def jpg(a,q):
    b=io.BytesIO();Image.fromarray(a.astype('uint8')).save(b,'JPEG',quality=q,optimize=True,subsampling=0);return b.getvalue()
def bx(i):
    # الخط الأسود الداخلي للإطار، وبصمة الزخرفة التي تتوسط الرأس
    g=np.asarray(pg(i)).astype(int);H,Wd=g.shape[:2];D=g.max(2)<130;cy,cx=H//2,Wd//2
    col=D[int(H*.3):int(H*.7)].mean(0);L=[x for x in range(cx,0,-1) if col[x]>.8];R=[x for x in range(cx,Wd) if col[x]>.8]
    if not L or not R:return i,H,None,None
    row=D[:,L[0]+40:R[0]-40].mean(1);T=[y for y in range(cy,0,-1) if row[y]>.8];U=[y for y in range(cy,H) if row[y]>.8]
    if not T or not U:return i,H,None,None
    s=None
    if SIG:a,b,c,d=SIG;s=g[b:d,L[0]+a:L[0]+c].astype(np.int16)
    return i,H,(L[0],T[0],R[0],U[0]),s
def fine(x0,y0,H,Wd):
    # مناطق تُطابَق بالحدّ الدقيق (الرأس والرقم وما خارج الإطار)، نسبةً إلى ركن الإطار الداخلي
    for q in filter(None,os.environ.get('FINE','').split(';')):
        u0,v0,u1,v1=map(int,q.split(','));yield slice(max(0,y0+v0),max(0,min(H,y0+v1))),slice(max(0,x0+u0),max(0,min(Wd,x0+u1)))
def med(t):
    ids,x0,y0=t;S=np.stack([np.asarray(pg(i)) for i in ids]);m=np.median(S,0)
    for q in fine(x0,y0,*m.shape[:2]):m[q]=np.percentile(S[(slice(None),)+q],100,axis=0) if not os.environ.get('BLANK') else 254
    return m
def one(t):
    i,base=t;a=np.asarray(pg(i)).astype(np.int16)
    if base is None:return i,a.shape,None,jpg(a,62),None,[]
    H=a.shape[0];b=np.load(base[0]).astype(np.int16);BOX=base[1]
    if b.shape!=a.shape:return i,a.shape,None,jpg(a,62),None,[]
    x0,y0,x1,y1=BOX;c=a[y0:y1,x0:x1]
    tint=N.binary_opening((c.min(2)<243)&(c.max(2)>120),np.ones((4,4)));lb,nn=N.label(N.binary_dilation(tint,iterations=3))
    sz=N.sum(tint,lb,range(1,nn+1)) if nn else [];big=np.isin(lb,[q+1 for q,v in enumerate(sz) if v>=60])
    big|=N.binary_dilation(big,iterations=9)&N.binary_opening((c.max(2)-c.min(2)>45)&(c.max(2)>150),np.ones((2,2)))
    keep=N.binary_dilation(N.binary_fill_holes(N.binary_closing(np.pad(big,8),iterations=6)[8:-8,8:-8]|big),iterations=1)
    for q in N.find_objects(N.label(keep)[0]):   # رأس السورة: المستطيل كله بخطّيه
        if q[1].stop-q[1].start>250:keep[max(0,q[0].start-PD):q[0].stop+PD,max(0,q[1].start-PD):q[1].stop+PD]=True
        else:keep[max(0,q[0].start-4):q[0].stop+4,max(0,q[1].start-1):q[1].stop+1]=True
    c=c.copy();c[keep]=255
    g=Image.fromarray(c.max(2).astype('uint8')).resize(((x1-x0)*UP,(y1-y0)*UP),Image.LANCZOS)
    # حدّ الحبر منتصف المسافة بين أغمق نقطة قريبة وبياض الورق، فلا ينقطع الخط الرفيع ولا يثخن العريض
    v=np.asarray(g).astype(int);lm=N.minimum_filter(v,5);m=(v<np.maximum(TH,(lm+250)//2-LO))&(lm<205)
    # وصلات الشعرة بين جزأين داكنين: قاع محلّي أغمق من جانبيه، فلا تنفصل سنّ عن حرفها فتُقرأ نقطة
    w_=np.pad(v,4,mode='edge');S_=lambda y,x:w_[4+y:4+y+v.shape[0],4+x:4+x+v.shape[1]]
    rg=np.zeros_like(m)
    for y_,x_ in((0,3),(3,0),(2,2),(2,-2)):rg|=(v<190)&(S_(y_,x_)-v>22)&(S_(-y_,-x_)-v>22)
    rg&=~m;ml,_=N.label(m,np.ones((3,3)));rl,rn=N.label(rg,np.ones((3,3)))
    if rn:   # لا يُضاف إلا ما يصل جزأين فعلًا
        mx=N.maximum_filter(ml,3);mi=N.minimum_filter(np.where(ml>0,ml,10**9),3);ix=range(1,rn+1);A_=N.maximum(mx,rl,ix);I_=N.minimum(mi,rl,ix)
        m|=np.concatenate([[False],(A_>0)&(I_<10**9)&(A_!=I_)])[rl]
    l_,n_=N.label(m,np.ones((3,3)));m&=np.concatenate([[False],N.sum(m,l_,range(1,n_+1))>=6])[l_] if n_ else m
    f=tempfile.mktemp('.png');Image.fromarray(~m).save(f);jb=subprocess.run([JB,'-p',f],capture_output=True).stdout;os.remove(f);assert jb
    # الخلفية: نفس الصفحة بلا حبر
    mm=N.binary_dilation(c.max(2)<235,iterations=1)&N.binary_dilation(c.max(2)<205,iterations=2)
    r=a.copy();s=r[y0:y1,x0:x1];mm&=~keep
    if mm.any():
        idx=N.distance_transform_edt(mm|keep,return_distances=False,return_indices=True);s[mm]=s[idx[0],idx[1]][mm]
    # فرق يتسامح مع زحزحة بكسل واحد في الإطار
    lo=N.minimum_filter(b,(3,3,1));hi=N.maximum_filter(b,(3,3,1));e=np.maximum(lo-r,r-hi).max(2)
    # زخرفة الإطار ملوّنة: لا يُعاد رسمها إلا لفرق كبير، والرأس والرقم والداخل والهامش بالحدّ الدقيق
    t=np.full(e.shape,DT);col=N.uniform_filter((b.min(2)<200).astype(float),25)>.25;t[col]=RT
    ea=abs(r-b).max(2)
    for q in fine(x0-3,y0-3,H,W):t[q]=DT;e[q]=ea[q]   # هنا نص: بلا تسامح
    t[y0:y1,x0:x1]=DT
    d=N.binary_opening(e>t,np.ones((2,2)));d[y0:y1,x0:x1]|=keep
    lab,n=N.label(N.binary_dilation(d,iterations=2),np.ones((3,3)));sz=N.sum(d,lab,range(1,n+1)) if n else []
    d&=np.isin(lab,[j+1 for j,v in enumerate(sz) if v>=int(os.environ.get('MIN',12))])
    # علامة على الإطار نفسه (حزب أو سجدة أو سكتة): تُنقل بمستطيلها كاملة
    g_=d.copy();g_[y0-6:y1+6,x0-6:x1+6]=False
    for q in fine(x0-3,y0-3,H,W):g_[q]=False
    l2,_=N.label(N.binary_dilation(g_,iterations=7))
    for q in N.find_objects(l2):
        if g_[q].sum()>=60 and q[0].stop-q[0].start>30:d[max(0,q[0].start-10):q[0].stop+10,max(0,q[1].start-4):min(q[1].stop+4,W)]=True
    k=np.zeros(((H+B-1)//B,(W+B-1)//B),bool);yy,xx=np.where(N.binary_dilation(d,iterations=2));np.logical_or.at(k,(yy//B,xx//B),True)
    k=N.binary_closing(np.pad(k,2),np.ones((1,3)))[2:-2,2:-2]
    # مستطيلات من الخانات المختلفة وحدها: امتداد أفقي ثم رأسي ما دام الصف كله مختلفا
    T=[];k=k.copy()
    while k.any():
        y,x=map(int,np.argwhere(k)[0]);x2=x
        while x2<k.shape[1] and k[y,x2]:x2+=1
        y2=y+1
        while y2<k.shape[0] and k[y2,x:x2].all():y2+=1
        k[y:y2,x:x2]=False
        Y0,Y1,X0,X1=y*B,min(H,y2*B),x*B,min(W,x2*B);T.append((X0,Y0,X1-X0,Y1-Y0))
    if T:   # صورة واحدة للصفحة تُرسم من خلال نوافذ القطع
        w=np.full_like(r,255)
        for X,Y,u,v in T:w[Y:Y+v,X:X+u]=r[Y:Y+v,X:X+u]
        X0=min(q[0] for q in T);Y0=min(q[1] for q in T);X1=max(q[0]+q[2] for q in T);Y1=max(q[1]+q[3] for q in T)
        f=io.BytesIO();Image.fromarray(w[Y0:Y1,X0:X1].astype('uint8')).save(f,'JPEG',quality=Q,optimize=True,progressive=True,subsampling=int(os.environ.get('SS',0)));T=[(X0,Y0,X1-X0,Y1-Y0,f.getvalue(),T)]
    return i,a.shape,1,None,jb,T
if __name__=='__main__':
    d=P.PdfDocument(IN);n=len(d);A,Z=map(int,(os.environ.get('RANGE') or f'0,{n}').split(','));F=0
    t=tempfile.mkdtemp();BS={}
    with Pool(4) as po:
        Bx=po.map(bx,range(n),chunksize=8);from collections import Counter,defaultdict
        cx=Counter((H,b[0]) for i,H,b,_ in Bx if b);cl=[]   # صنف لكل موضع إطار ولكل زخرفة رأس
        for i,H,b,g in Bx:
            if not b:continue
            k=max(((H,b[0]+e) for e in(-1,0,1)),key=lambda q:cx[q])
            for c in cl:
                if c['k']==k and (g is None or (abs(g-c['g']).max(2)>60).mean()<.04):c['v'].append((i,b));break
            else:cl.append(dict(k=k,g=g,v=[(i,b)]))
        sm=[c for c in cl if len(c['v'])<5];cl=[c for c in cl if len(c['v'])>=5]
        for c in sm:
            q=[d for d in cl if d['k']==c['k']]
            if q:min(q,key=lambda d:0 if c['g'] is None else abs(d['g']-c['g']).mean())['v'].extend(c['v'])
        C=lambda q:Counter(q).most_common(1)[0][0];of={}
        ms=po.map(med,[([i for i,_ in c['v']][::max(1,len(c['v'])//30)][:30],C(b[0] for _,b in c['v']),C(b[1] for _,b in c['v'])) for c in cl],chunksize=1)
        for j,(c,m) in enumerate(zip(cl,ms)):
            x0,x1=[C(b[q] for _,b in c['v']) for q in(0,2)];y0,y1=[C(b[q] for _,b in c['v']) for q in(1,3)]
            box=(x0+3,y0+3,x1-2,y1-2);m[box[1]:box[3],box[0]:box[2]]=np.percentile(m[box[1]:box[3],box[0]:box[2]].reshape(-1,3),75,axis=0)
            BS[j]=m.astype('uint8');np.save(f'{t}/{j}.npy',BS[j]);1 and print('class',j,c['k'],box,len(c['v']))
            for i,_ in c['v']:of[i]=(j,box)
        R=po.map(one,[(i,(f'{t}/{of[i][0]}.npy',of[i][1]) if i in of else None) for i in range(A,Z)],chunksize=8)
    o=pikepdf.new();img=lambda data,w,h,flt,**kw:o.make_indirect(pikepdf.Stream(o,data,Type=pikepdf.Name.XObject,Subtype=pikepdf.Name.Image,Width=w,Height=h,Filter=pikepdf.Name('/'+flt),**kw))
    rgb=dict(ColorSpace=pikepdf.Name.DeviceRGB,BitsPerComponent=8);fr={p:img(jpg(BS[p],int(os.environ.get('BQ',82))),W,BS[p].shape[0],'DCTDecode',**rgb) for p in BS}
    tot=[0,0,0]
    for i,sh,ok,full,jb,T in R:
        H=sh[0];X={};c=[];k=.6
        def put(name,ob,x,y,w,h):X['/'+name]=ob;c.append(f'q {w*k:.3f} 0 0 {h*k:.3f} {x*k:.3f} {(H-y-h)*k:.3f} cm /{name} Do Q')
        if not ok:put('F',img(full,W,H,'DCTDecode',**rgb),0,0,W,H);tot[0]+=len(full)
        else:
            put('B',fr[of[i][0]],0,0,W,H)
            for x,y,w,h,q,V in T:
                c.append('q '+' '.join(f'{X*k:.2f} {(H-Y-v)*k:.2f} {u*k:.2f} {v*k:.2f} re' for X,Y,u,v in V)+' W n');put('T0',img(q,w,h,'DCTDecode',**rgb),x,y,w,h);c.append('Q');tot[1]+=len(q)
            x0,y0,x1,y1=of[i][1];c.append('0.08 0.07 0.07 rg');put('M',img(jb,(x1-x0)*UP,(y1-y0)*UP,'JBIG2Decode',ImageMask=True,BitsPerComponent=1,Decode=[1,0] if os.environ.get('INV') else [0,1]),x0,y0,x1-x0,y1-y0);tot[2]+=len(jb)
        p=o.add_blank_page(page_size=(round(W*k,2),round(H*k,2)));p.Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(X));p.Contents=o.make_stream('\n'.join(c).encode())
    # الفهرس بمواضع الصفحات نفسها
    with pikepdf.open(IN) as s, o.open_outline() as ol:
        lv=[]
        for it in d.get_toc():
            dst=it.get_dest();q=dst.get_index() if dst else None
            if q is None or not A<=q<Z:continue
            e=pikepdf.OutlineItem(it.get_title(),q-A);lv=lv[:it.level]
            (lv[-1].children if lv else ol.root).append(e);lv.append(e)
    with o.open_metadata() as m:m['dc:title']=os.environ.get('TITLE','')
    o.save(OUT,object_stream_mode=pikepdf.ObjectStreamMode.generate,linearize=False);print('full pages',[(i,len(f)) for i,_,ok,f,*_ in R if not ok]);print(OUT,len(o.pages),os.path.getsize(OUT),'full',tot[0],'tiles',tot[1],'text',tot[2])
