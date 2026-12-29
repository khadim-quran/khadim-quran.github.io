import sys,glob,json,numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter1d as U
b=sys.argv[1]; dbg=[]
def runs(m):
    d=np.diff(np.r_[0,m.astype(int),0]);return list(zip(np.where(d==1)[0],np.where(d==-1)[0]))
for f in sorted(glob.glob(b+'/p-*.png')):
    a=np.asarray(Image.open(f).convert('RGB')).astype(int);H,W,_=a.shape
    mx,mn=a.max(2),a.min(2);ink=(mn<150)
    # الإطار: أعمدة وصفوف يغطيها الحبر أو اللون
    fr=(mn<215); cols=fr.mean(0); rows=fr.mean(1)
    L=[i for i in range(W//5) if cols[i]>.45]; Rr=[i for i in range(W*4//5,W) if cols[i]>.45]
    T=[i for i in range(H//6) if rows[i]>.45]; B=[i for i in range(H*5//6,H) if rows[i]>.45]
    if not(L and Rr and T and B): print(f,'no frame',len(L),len(Rr),len(T),len(B)); continue
    x0,x1,y0,y1=max(L)+5,min(Rr)-5,max(T)+5,min(B)-5
    if b=='shatibiyyah': y0,y1=41,1720
    dbg.append((f,x0,x1,y0,y1))
json.dump({int(d[0][-6:-4]):d[3] for d in dbg},open(b+"-top.json","w"));json.dump({int(d[0][-6:-4]):d[4] for d in dbg},open(b+"-bot.json","w"));print(len(dbg))
for d in dbg[:6]+dbg[-3:]: print(d)
from scipy.signal import find_peaks
out=[];
for f,x0,x1,y0,y1 in dbg:
    a=np.asarray(Image.open(f).convert('RGB')).astype(int)[y0:y1,x0:x1]; m=3 if b=='durrah' else 14; a=a[:,m:-m]; X=x0+m
    mn=a.min(2); sat=a.max(2)-mn; ink=mn<140
    W=a.shape[1]
    P=U(ink.sum(1).astype(float),17)
    P[:22]=0;P[-14:]=0
    pk,_=find_peaks(P,distance=46,prominence=18 if b=='durrah' else 25,height=20)
    r,g,bl=a[...,0],a[...,1],a[...,2]
    if b=='durrah': hd=(g>r-10)&(g-bl>60)&(sat>60)          # الزهرتان الخضراوان
    else: hd=(r>200)&(g>190)&(bl<120)                        # العناوين صفراء
    rows=[]
    for p in pk:
        s=slice(max(0,p-16),p+17); xs=np.where(ink[s].any(0))[0]
        rows.append(dict(y=int(p),l=int(xs.min()),r=int(W-xs.max()),h=int(hd[max(0,p-25):p+26].sum()),n=int(ink[s].sum())))
    out.append((f,X,y0,W,rows))
    if len(sys.argv)>2 and f[-6:-4] in sys.argv[2].split(','): print(f,W,y1-y0); [print('  ',r) for r in rows]
V=[];HD=[];bad=[]
for pi,(f,X,Y,W,rows) in enumerate(out):
    pg=int(f[-6:-4]); a=np.asarray(Image.open(f).convert('RGB')).astype(int)[Y:,X:X+W]; ink=a.min(2)<150; hh=ink.shape[0]
    P=ink.sum(1)
    if pg==(30 if b=='durrah' else 95): rows=rows[:2 if b=='durrah' else 7]
    if pg==2: rows=[r for r in rows if r['y']>(330 if b=='durrah' else 600)]
    rows=[r for r in rows if not(b=='durrah' and r['n']<2000 and r['r']<120 and r['h']<500) and not(b=='shatibiyyah' and r['r']>85 and any(q is not r and abs(q['y']-r['y'])<72 and q['n']>r['n'] for q in rows))]
    ys=[r['y'] for r in rows]
    cut=[]
    for i,y in enumerate(ys):
        def val(p,q):
            s=U(P[p:q].astype(float),5); m=s.min(); c=np.where(s<=m+1)[0]; return p+int(c[len(c)//2])
        t=val(ys[i-1]+10,y-12) if i else max(0,y-68)
        e=val(y+18,ys[i+1]-14) if i<len(ys)-1 else min(hh-1,y+62)
        cut.append([max(t,y-72),min(e,y+72)])
    for r,(t,e) in zip(rows,cut):
        isH=(r['h']>1500 or (r['r']>85 and r['l']>85)) if b=='durrah' else r['h']>5000 or (r['r']>85 and (r['l']>85 or r['h']>1500))
        second=b=='durrah' and r['r']>85 and r['l']<70 and r['h']<1500
        if b=='durrah' and not isH and r['l']<70 and r['n']<4200 and V and V[-1]['p']==pg and not V[-1].get('s'): second=True
        if isH and not second: HD.append(dict(p=pg,b=[X,Y+t,W,e-t],at=len(V)+1)); continue
        if second:
            if not V or V[-1].get('s')==2 or V[-1]['p']!=pg: bad.append(('orphan2',f,r)); continue
            V[-1]['b'].append([X,Y+int(t),W,int(e-t)]); V[-1]['s']=2; V[-1].pop('x',0); continue
        if r['r']>115: bad.append(('odd',f,r)); continue
        v=dict(p=pg,b=[[X,Y+int(t),W,int(e-t)]]); V.append(v)
        if b=='shatibiyyah' or r['l']<150:
            col=ink[r['y']-30:r['y']+30].any(0); lo,hi=int(W*.36),int(W*.64); g=runs(~col[lo:hi])
            q=max(g,key=lambda z:z[1]-z[0]); v['x']=X+lo+(q[0]+q[1])//2; v['g']=int(q[1]-q[0]); v['s']=1
no=[(i+1,v['p']) for i,v in enumerate(V) if not v.get('s')]
print(b,'verses',len(V),'headings',len(HD),'bad',bad,'one-line no second',no)
print('small gaps',[(i+1,v['p'],v['g']) for i,v in enumerate(V) if v.get('x') and v['g']<14])
json.dump(dict(V=V,H=HD),open(b+'.json','w'),default=int)
# عدد الأبيات بين العناوين
at=[h['at'] for h in HD]+[len(V)+1]; print([(HD[i]['p'],HD[i]['at'],at[i+1]-at[i]) for i in range(len(HD))])

import collections
c=collections.Counter(v['p'] for v in V)
for (f,X,Y,W,rows) in out:
    ys=[r['y'] for r in rows]; d=np.diff(ys)
    print(int(f[-6:-4]),c[int(f[-6:-4])],'first',ys[0],'last',ys[-1],'maxgap',d.max(),'mingap',d.min()) if '-v' in sys.argv else 0
