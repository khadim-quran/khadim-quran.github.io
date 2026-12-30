# -*- coding: utf-8 -*-
"""ألوان المتون (الدرة والشاطبية): يفرّغ ألوان نسخة الشيخ نقطة نقطة من صور الصفحات نفسها، فلا يتغير حرف ولا تشكيل ولا سطر.
python3 _build/matn/colors.py <الموقع> [متن]   (مرة واحدة، أو إذا تغيّرت صور الصفحات)
يكتب لكل صفحة: cN.webp خريطة الأصناف (قيمة النقطة = الصنف×40، بلا فقد)، وdN.webp الصفحة بالألوان الافتراضية (القراء ورموزهم أحمر والباقي أسود)، وdbN.webp مثلها بلا كلمات للتسميع.
الأصناف: 0 كما هي (ورق وحبر أسود وزخرفة) · 1 القراء ورموزهم · 2 الكلمات القرآنية · 3 العناوين · 4 عدد أبيات الباب بجوار عنوانه · 5 خاتمة الناسخ · 6 ملوّن في نسخة الشيخ ودلالته لم تُؤكَّد (يظهر مع «كل ألوان الشيخ» وحده)
التركيب نفسه في المتصفح عند تشغيل أي لون: page/colors.js (الأصل cN + N.webp). وtext/<متن>-colors.json صنف كل كلمة، للمراجعة بيتًا بيتًا."""
import sys,json,os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
# حبر كل صنف في نسخة الشيخ
INK={'durrah':{0:(20,18,18),1:(178,22,36),2:(48,96,182),5:(74,33,120)},'shatibiyyah':{0:(38,34,36),1:(0,174,239),2:(236,0,140),3:(255,242,0)}}
RED=(196,18,34);BLACK=(24,20,20)
# أبيات لوّن الشيخ فيها كلمات بلون القراء وليس فيها قارئ ولا رمز: «تحبير تيسير»، و«الدرة» و«أضا حجي» (تاريخ النظم)
NOTQ={('durrah',4),('durrah',235)}
def classes(m,p,a,g,L):
    d=255.-a;mag=np.sqrt((d**2).sum(2));I=INK[m];ks=list(I);V=np.array([255.-np.array(I[k],float) for k in ks]);V/=np.linalg.norm(V,axis=1)[:,None]
    strong=mag>150
    # لون الشرطة الرفيعة يبهته ضغط الصورة، فيؤخذ الصنف من متوسط الحبر حولها
    f=np.dstack([nd.gaussian_filter(d[...,i]*strong,1.3) for i in range(3)]);f=f+.6*d
    cos=(f@V.T)/np.maximum(np.sqrt((f**2).sum(2)),1)[...,None];c=np.array(ks)[cos.argmax(2)]
    # النقط الباهتة على الحواف تأخذ صنف أقرب حبر صريح
    ix=nd.distance_transform_edt(~strong,return_distances=False,return_indices=True);c=np.where(strong,c,c[ix[0],ix[1]])
    # شوائب ضغط الصورة: جزيرة صغيرة من صنف داخل صنف آخر
    for k in ks:
        lb,n=nd.label((c==k)&strong)
        if not n:continue
        sz=np.bincount(lb.ravel());sm=(sz<14);sm[0]=False;bad=sm[lb]
        if bad.any():
            ok=strong&~bad;jx=nd.distance_transform_edt(~ok,return_distances=False,return_indices=True);c=np.where(bad,c[jx[0],jx[1]],c)
    c=np.where(strong,c,c[ix[0],ix[1]])
    # الحرف أو الحركة إذا غلب عليه صنف (٨٥٪) فهو كله منه
    lb,n=nd.label(strong)
    if n:
        cnt=np.stack([np.bincount(lb.ravel(),weights=((c==k)&strong).ravel(),minlength=n+1) for k in ks]);tot=np.maximum(cnt.sum(0),1);dom=cnt.max(0)/tot>=.85;dom[0]=False
        c=np.where(dom[lb],np.array(ks)[cnt.argmax(0)][lb],c);c=np.where(strong,c,c[ix[0],ix[1]])
    H_,W=c.shape;rows=np.zeros(H_,bool)
    for y in g['l']:rows[max(0,y-92):y+52]=True
    ttl=~rows
    mx,mn=a.max(2),a.min(2);sat=(mx-mn)>45
    if m=='durrah':
        r_,g_,b_=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int)
        gold=sat&(g_>b_+30)&(mag>40);orn=gold.copy()
        lb,n=nd.label(nd.binary_dilation(mag>40,iterations=2));hit=np.bincount(lb.ravel(),weights=gold.ravel())>25;hit[0]=False;comp=hit[lb]
        word=np.zeros_like(rows[:,None]&np.ones(W,bool))
        for i,y in enumerate(g['l']):
            xs=[x for z in g['w'][i] for x in z];word[max(0,y-92):y+52,max(0,min(xs)-4):max(xs)+4]=True
        orn|=comp&~word
        raw=c.copy();c[orn]=0
        red=(c==1)&ttl[:,None];
        bp=((c==2)|(c==5))&ttl[:,None]
        if p==1:
            top=max(0,g['l'][0]-92);c[:top][(c[:top]==1)|(c[:top]==5)]=0 # البسملة وحدها بلون القرآن
        elif p==len(L):
            y0=g['l'][-1]+52;z=np.zeros_like(red);z[y0:905]=True;c[ttl[:,None]&~z]=0;c[z&(mag>40)&~orn]=5
        else:
            c[bp]=0 # زخرفة جانبي العنوان
            # رقم عدد الأبيات بجوار زهرة العنوان
            lg,q=nd.label(nd.binary_closing(gold,iterations=2));sg=np.bincount(lg.ravel());sg[0]=0
            for sy,sx in [o for i,o in enumerate(nd.find_objects(lg),1) if sg[i]>250]:
                q=(slice(max(0,sy.start-6),sy.stop+6),slice(max(0,sx.start-75),sx.stop+75));c[q][(raw[q]==1)&(r_[q]-g_[q]>40)&(r_[q]-b_[q]>40)&~gold[q]]=4
            c[red&(~orn|(r_-g_>90)&~gold)]=4
        c[(c==5)&~(ttl[:,None]&np.ones(W,bool))]=0
    else:
        c[(c==2)&ttl[:,None]]=6 if p in(1,len(L)) else 4
        c[(c==3)&rows[:,None]&~ttl[:,None]]=3
    clean=(rows[:,None]&~orn) if m=='durrah' else np.ones(c.shape,bool) # حيث لا زخرفة: الحبر الأسود يخلو من أي صبغة
    return c.astype(np.uint8),mag,clean
def paint(a,c,m,col,clean):
    o=a.astype(float).copy();I=INK[m]
    for k,t in col.items():
        z=c==k
        if not z.any():continue
        v=255.-np.array(I[{4:1 if m=='durrah' else 2,6:1 if m=='durrah' else 2}.get(k,k)],float)
        al=np.clip(((255.-o[z])@v)/(v@v),0,1)[:,None];o[z]=255*(1-al)+np.array(t,float)*al
    z=(c==0)&clean;lo=a[z].astype(float)@np.array([.299,.587,.114]);o[z]=lo[:,None]
    return Image.fromarray(np.clip(o+.5,0,255).astype(np.uint8))
DEF={1:RED,2:BLACK,3:BLACK,4:BLACK,5:BLACK,6:BLACK}
def page(x):
    m,p=x;D=json.load(open(f'{S}/matn/{m}.json'));g=D['g'][p-1];T=[]
    R=lambda f:np.asarray(Image.open(f'{S}/matn/{m}/{f}.webp').convert('RGB'))
    a=R(p);c,mag,cl=classes(m,p,a,g,D['g']);ink=mag>150
    for i,l in enumerate(D['p'][p-1]):
        y=g['l'][i]
        for j,(w,n,k) in enumerate(l):
            x0,x1=g['w'][i][j];s=(slice(max(0,y-86),y+48),slice(max(0,x0),x1))
            if (m,n) in NOTQ: c[s][c[s]==1]=6
            cc=np.bincount(c[s][ink[s]],minlength=7);t=max(1,cc.sum());T.append([n,k,w.split('\u00a0')[0]]+[int(round(100*v/t)) for v in cc[:7]])
    Image.fromarray(c*40).save(f'{S}/matn/{m}/c{p}.webp',lossless=True,method=4)
    paint(a,c,m,DEF,cl).save(f'{S}/matn/{m}/d{p}.webp',quality=80,method=5)
    paint(R(f'b{p}'),c,m,DEF,cl).save(f'{S}/matn/{m}/db{p}.webp',quality=70,method=5)
    return m,T
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(m,p) for m in(sys.argv[2:] or list(INK)) for p in range(1,len(json.load(open(f'{S}/matn/{m}.json'))['g'])+1)];O={}
    with Pool() as P:
        for m,T in P.imap(page,J):
            for n,*r in T:O.setdefault(m,{}).setdefault(n,[]).append(r)
    for m in O:json.dump(O[m],open(f'{H}/text/{m}-colors.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));print(m,len(O[m]))
