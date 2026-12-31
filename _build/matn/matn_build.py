# -*- coding: utf-8 -*-
"""بيانات المتون لمصحف المتن: صور صفحات نسخة الشيخ، ومكان كل كلمة، والمرجع الصوتي للتسميع. مرة واحدة، أو إذا أرسل الشيخ نسخة أحدث:
pdftoppm -r 160 -png books/<متن>.pdf <مجلد>/<متن>/p ، ثم seg.py ، ثم boxes.py بنص text/<متن>.json ، ثم python3 matn_build.py <مجلد seg> <مجلد boxes> <الموقع>"""
import sys,json,os,re
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import phon
from babs import C,N
A,BX,S=sys.argv[1:4];O=S+'/matn';base=json.load(open(S+'/tasmi/v6/reference/ref-v6-45.json'))
CR={'durrah':(1060,1592,3),'shatibiyyah':(1186,1684,0)}
for m in N:
    d=json.load(open(f'{A}/{m}.json'));V=d['V'];B=json.load(open(f'{BX}/box-{m}.json'));assert len(V)==len(B)==N[m]
    h={x['at'] for x in d['H']};c={n for n,_ in C[m]};assert not h-c,(h-c)
    os.makedirs(f'{O}/{m}',exist_ok=True);P={}
    for n,(v,b) in enumerate(zip(V,B),1): P.setdefault(v['p'],[]).append((n,v,b))
    pages=[];g=[];first={}
    for p in sorted(P):
        im=Image.open(f'{A}/{m}/p-{p:02d}.png').convert('RGB').point(lambda v:min(255,v*255//240));X=[x for _,v,_ in P[p] for x in v['b']]
        x0=min(x[0] for x in X)-6;x1=max(x[0]+x[2] for x in X)+6;y0=41 if m!='durrah' else min(int(json.load(open(f'{A}/{m}-top.json'))[str(p)]) ,X[0][1]);y1=1720 if m!='durrah' else int(json.load(open(f'{A}/{m}-bot.json'))[str(p)])
        im.crop((x0,y0,x1,y1)).save(f'{O}/{m}/{len(pages)+1}.webp',quality=68,method=6);bl=im.copy();dr=ImageDraw.Draw(bl) # النسخة الخالية من الكلمات للتسميع: العناوين والأرقام وحدها
        L=[];G=dict(c=[x1-x0,y1-y0],l=[],w=[],n=[])
        for n,v,b in P[p]:
            for q,(bx,by,bw,bh) in enumerate(v['b']): dr.rectangle((0,by,b['x'][0][1]+4 if q==0 else im.width,by+bh),fill='white')
            first.setdefault(n,len(pages)+1);w=b['w'];x=b['x'];one=v['s']==1;k=b['h']
            rows=[(0,len(w))] if one else [(0,k),(k,len(w))]
            for j,(s,e) in enumerate(rows):
                L.append([[w[i]+('' if i<len(w)-1 else '\u00a0'+str(n)),n,i+1] for i in range(s,e)])
                G['l'].append(b['y'][0 if j==0 else 1]-y0);G['w'].append([[x[i][0]-x0,x[i][1]-x0] for i in range(s,e)]);G['n'].append([x[0][1]-x0+2,x1-x0] if j==0 else 0)
        bl.crop((x0,y0,x1,y1)).save(f'{O}/{m}/b{len(pages)+1}.webp',quality=60,method=6);pages.append(L);g.append(G)
    T=[b['w'] for b in B];ttl=C[m]
    rub=[[1,n,t,first[n]] for n,t in ttl]
    json.dump(dict(p=pages,g=g,rub=rub,c=[N[m]]),open(f'{O}/{m}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    r=phon.asset([[' '.join(w[:b['h']]),' '.join(w[b['h']:])] for w,b in zip(T,B)],m,base)
    json.dump(r,open(f'{O}/{m}-ref.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));print(m,len(pages),'صَفْحَة')
