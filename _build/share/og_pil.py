# -*- coding: utf-8 -*-
"""صور معاينة أقسام الرئيسية s/img/c-*.jpg بـ Pillow (بديل og_sec.js حين لا يتوفر متصفح): بنفس الشكل، من sections.json.
python3 _build/share/og_pil.py <الموقع> [أقسام بعينها، أو بادئة تنتهي بـ * مثل az*]
تحتاج Pillow بـ raqm (لكتابة العربية موصولة). الأيقونة تُرسم من مسار SVG نفسه (M L H V A C Z)."""
import sys,os,re,json,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));ONLY=sys.argv[2:]
SC=json.load(open(D+'/sections.json',encoding='utf-8'))
FA=S+'/fonts/messiri-ar-700.woff2';FL=S+'/fonts/messiri-la-700.woff2';FU=S+'/fonts/noto-naskh-400.woff2';FK=S+'/fonts/scheherazade-700.woff2'
K={'ar':'مِنْ بَرْنَامَجِ خَادِمِ الْقُرْآنِ الْكَرِيم','en':'From the Khadim al-Quran app','ur':'خادم القرآن الکریم پروگرام سے'}
NM={'ar':'خادم القرآن الكريم','en':'Khadim al-Quran','ur':'خادم القرآن الکریم'}
def F(p,n):return ImageFont.truetype(p,n,layout_engine=ImageFont.Layout.RAQM)
def hx(c):c=c.lstrip('#');return tuple(int(c[i:i+2],16) for i in (0,2,4))
def arc(x1,y1,rx,ry,ph,fa,fs,x2,y2):
    # تحويل قوس SVG إلى نقاط
    if rx==0 or ry==0:return[(x2,y2)]
    p=math.radians(ph);c,s=math.cos(p),math.sin(p);dx,dy=(x1-x2)/2,(y1-y2)/2;x1p=c*dx+s*dy;y1p=-s*dx+c*dy
    rx,ry=abs(rx),abs(ry);l=x1p**2/rx**2+y1p**2/ry**2
    if l>1:rx*=math.sqrt(l);ry*=math.sqrt(l)
    n=rx*rx*ry*ry-rx*rx*y1p*y1p-ry*ry*x1p*x1p;d=rx*rx*y1p*y1p+ry*ry*x1p*x1p;co=math.sqrt(max(0,n/d))*(-1 if fa==fs else 1)
    cxp,cyp=co*rx*y1p/ry,-co*ry*x1p/rx;cx=c*cxp-s*cyp+(x1+x2)/2;cy=s*cxp+c*cyp+(y1+y2)/2
    ang=lambda ux,uy,vx,vy:math.atan2(ux*vy-uy*vx,ux*vx+uy*vy)
    t1=ang(1,0,(x1p-cxp)/rx,(y1p-cyp)/ry);dt=ang((x1p-cxp)/rx,(y1p-cyp)/ry,(-x1p-cxp)/rx,(-y1p-cyp)/ry)
    if not fs and dt>0:dt-=2*math.pi
    if fs and dt<0:dt+=2*math.pi
    k=max(4,int(abs(dt)*8));return[(cx+rx*math.cos(t1+dt*i/k)*c-ry*math.sin(t1+dt*i/k)*s,cy+rx*math.cos(t1+dt*i/k)*s+ry*math.sin(t1+dt*i/k)*c) for i in range(1,k+1)]
def paths(svg):
    out=[]
    for el in re.finditer(r'<(path|circle|rect)\b([^>]*)/?>',svg):
        t,a=el.group(1),el.group(2);g=lambda k:float(re.search(k+r'="([-\d.]+)"',a).group(1))
        if t=='circle':
            cx,cy,r=g('cx'),g('cy'),g('r');out.append([(cx+r*math.cos(i/24*2*math.pi),cy+r*math.sin(i/24*2*math.pi)) for i in range(25)]);continue
        if t=='rect':
            x,y,w,h=g('x'),g('y'),g('width'),g('height');out.append([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]);continue
        d=re.search(r'\bd="([^"]*)"',a).group(1);tk=re.findall(r'[MmLlHhVvAaCcZzSsQq]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?',d)
        i=0;x=y=0;sx=sy=0;cur=None;cmd=None
        def num():
            nonlocal i;v=float(tk[i]);i+=1;return v
        while i<len(tk):
            if re.match(r'[A-Za-z]',tk[i]):cmd=tk[i];i+=1
            elif cmd in('M','m'):cmd='L' if cmd=='M' else 'l'
            r=cmd.islower();C=cmd.upper()
            if C=='M':
                nx,ny=num(),num();x,y=(x+nx,y+ny) if r else (nx,ny);cur=[(x,y)];out.append(cur);sx,sy=x,y
            elif C=='L':nx,ny=num(),num();x,y=(x+nx,y+ny) if r else (nx,ny);cur.append((x,y))
            elif C=='H':nx=num();x=x+nx if r else nx;cur.append((x,y))
            elif C=='V':ny=num();y=y+ny if r else ny;cur.append((x,y))
            elif C=='Z':x,y=sx,sy;cur.append((x,y))
            elif C=='A':
                rx,ry,ph,fa,fs,nx,ny=[num() for _ in range(7)];ex,ey=(x+nx,y+ny) if r else (nx,ny);cur+=arc(x,y,rx,ry,ph,int(fa),int(fs),ex,ey);x,y=ex,ey
            elif C=='C':
                v=[num() for _ in range(6)]
                if r:v=[v[0]+x,v[1]+y,v[2]+x,v[3]+y,v[4]+x,v[5]+y]
                for j in range(1,13):
                    t=j/12;cur.append(((1-t)**3*x+3*(1-t)**2*t*v[0]+3*(1-t)*t*t*v[2]+t**3*v[4],(1-t)**3*y+3*(1-t)**2*t*v[1]+3*(1-t)*t*t*v[3]+t**3*v[5]))
                x,y=v[4],v[5]
            else:i+=1
    return out
def icon(svg,size,col,sw=1.7):
    s=4;W=size*s;im=Image.new('RGBA',(W,W),(0,0,0,0));dr=ImageDraw.Draw(im);k=W/24;w=int(sw*k)
    for P in paths(svg):
        Q=[(a*k,b*k) for a,b in P]
        if len(Q)>1:dr.line(Q,fill=col,width=w,joint='curve')
        for a,b in (Q[0],Q[-1]):dr.ellipse((a-w/2,b-w/2,a+w/2,b+w/2),fill=col)
    return im.resize((size,size),Image.LANCZOS)
def wrap(dr,t,f,W,rtl):
    L=[];cur=''
    for w in t.split(' '):
        n=(cur+' '+w).strip()
        if dr.textlength(n,font=f,direction='rtl' if rtl else 'ltr')<=W:cur=n
        else:L.append(cur);cur=w
    L.append(cur);return L
def make(k,l,v):
    t,d,_=v[l]
    if l=='ur':d=d.replace(':','،').replace('،،','،')
    c1,c2=[hx(x) for x in v['col']];W,H=1200,630;rtl=l!='en'
    im=Image.new('RGB',(W,H));px=im.load()
    for yy in range(H):
        for xx in range(0,W,4):
            f=min(1,max(0,(xx/W*0.6+(1-yy/H)*0.4)));col=tuple(int(c2[i]+(c1[i]-c2[i])*f) for i in range(3))
            for q in range(4):px[xx+q,yy]=col
    dr=ImageDraw.Draw(im,'RGBA');dr.rounded_rectangle((18,18,W-18,H-18),34,outline=(215,178,110,150),width=2)
    bx=820 if rtl else 80;box=(bx,165,bx+300,465)
    sh=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((box[0],box[1]+14,box[2],box[3]+14),46,fill=(0,0,0,110));im.paste(sh.filter(ImageFilter.GaussianBlur(14)),(0,0),sh.filter(ImageFilter.GaussianBlur(14)))
    dr=ImageDraw.Draw(im,'RGBA');dr.rounded_rectangle(box,46,fill=(255,255,255,40),outline=(243,207,122),width=4)
    ic=icon(v['ic'],190,(243,207,122));im.paste(ic,(box[0]+55,box[1]+55),ic)
    fa=FA if l=='ar' else FL if l=='en' else FU;fT=F(fa,78 if l!='ur' else 70);fD=F(fa,34 if l!='ur' else 32);fK=F(FK if l!='en' else FL,34 if l!='en' else 28)
    xr=765 if rtl else 435;tw=380 if False else 640
    def put(y,s,f,col):
        w=dr.textlength(s,font=f,direction='rtl' if rtl else 'ltr');x=xr-w if rtl else xr;dr.text((x,y),s,font=f,fill=col,direction='rtl' if rtl else 'ltr')
    TL=wrap(dr,t,fT,690,rtl);DL=wrap(dr,d,fD,690,rtl)[:3]
    hh=52+len(TL)*98+len(DL)*56;y=(H-hh)/2-20
    put(y,K[l],fK,(243,207,122));y+=58
    for s in TL:put(y,s,fT,(255,248,232));y+=98
    for s in DL:put(y,s,fD,(255,244,222));y+=56
    # شارة الاسم أسفل
    seal=Image.open(S+'/seal-m.webp').convert('RGBA').resize((56,56));fN=F(FA if l!='en' else FL,26);nw=dr.textlength(NM[l],font=fN,direction='rtl' if rtl else 'ltr');pw=int(nw+110)
    px0=48 if rtl else W-48-pw;dr.rounded_rectangle((px0,522,px0+pw,590),34,fill=(255,250,240))
    im.paste(seal,(px0+pw-66 if rtl else px0+10,528),seal)
    dr.text((px0+pw-80-nw if rtl else px0+76,538),NM[l],font=fN,fill=(107,26,44),direction='rtl' if rtl else 'ltr')
    n=f'c-{k}'+('' if l=='ar' else '-'+l);im.save(f'{S}/s/img/{n}.jpg',quality=84,optimize=True);return n
def want(k):return not ONLY or any(k==o or (o.endswith('*') and k.startswith(o[:-1])) for o in ONLY)
n=0
for k,v in SC.items():
    if not want(k):continue
    for l in('ar','en','ur'):
        if l in v:make(k,l,v);n+=1
print('og images',n)
