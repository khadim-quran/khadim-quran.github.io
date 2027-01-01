# -*- coding: utf-8 -*-
"""يبني adhkar.html (قسم الأذكار) من data.py. الآيات تُؤخذ من kids/text.json (نص المصحف نفسه في البرنامج).
python3 _build/adhkar/build.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh)"""
import sys,os,re,json,html
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
import data
Q=json.load(open(S+'/kids/text.json',encoding='utf-8'))
AR='٠١٢٣٤٥٦٧٨٩';num=lambda n:''.join(AR[int(c)] for c in str(n))
E=lambda t:html.escape(t,quote=False)
def ay(s,a):
    t=Q[s-1][a-1]
    if s!=1 and a==1 and t.startswith('بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ '):t=t[len('بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ '):]
    return t
def seg(s,a1,a2,start=None):
    out=[]
    for a in range(a1,a2+1):
        t=ay(s,a)
        if a==a1 and start:
            # البحث بالحروف وحدها (ترتيب الشدة والحركة يختلف بين الكتابات)
            H=re.compile('[\u064b-\u0653\u0670\u06d6-\u06ed\u0640]');nz=lambda c:{'ٱ':'ا','آ':'ا','أ':'ا','إ':'ا'}.get(c,c);k=[j for j,c in enumerate(t) if not H.match(c)];b=''.join(nz(t[j]) for j in k);w=''.join(nz(c) for c in H.sub('',start))
            i=b.find(w);assert i>=0,(s,a,start);t=t[k[i]:]
        out.append(E(t)+f' <span class="an">{num(a)}</span>')
    return '<span class="qr">﴿'+' '.join(out)+'﴾</span>'
def item(x):
    o={}
    if x.get('h'):o['h']=E(x['h'])
    p=[]
    if x.get('a'):p.append('<span class="pre">'+data.AUDH+'</span>')
    if x.get('q'):
        for (s,a1,a2) in x['q']:
            if x.get('b'):p.append('<span class="bs">بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ</span>')
            p.append(seg(s,a1,a2))
    if x.get('t'):
        t=E(x['t']);t=re.sub(r'\[\[(\d+):(\d+)(?:-(\d+))?\|([^\]]+)\]\]',lambda m:seg(int(m[1]),int(m[2]),int(m[3] or m[2]),m[4]),t)
        p.append(t)
    o['t']=' '.join(p)
    if x.get('q'):o['r']=' · '.join(f'سُورَةُ {SQ[s-1]}: {num(a1)}'+('' if a1==a2 else f'–{num(a2)}') for (s,a1,a2) in x['q'])
    for k in 'fs':
        if x.get(k):o[k]=E(x[k])
    o['n']=x.get('n',1)
    return o
SQ=['الْفَاتِحَةِ','الْبَقَرَةِ','آلِ عِمْرَانَ']+['']*108+['الْإِخْلَاصِ','الْفَلَقِ','النَّاسِ']
G=[];ALL={}
for gk,gt,cats in data.C:
    L=[]
    for ck,ct,ic,note,items in cats:
        ALL[ck]=dict(t=ct,i=ic,d=note,g=gt,x=[item(x) for x in items]);L.append(ck)
    G.append([gt,L])
HI='<path d="M7 11V6.500a1.500 1.500 0 0 1 3 0V11M10 10V4.500a1.500 1.500 0 0 1 3 0V10M13 10V5.500a1.500 1.500 0 0 1 3 0V12M16 9a1.500 1.500 0 0 1 3 0v5a7 7 0 0 1-7 7h-.5a6.500 6.500 0 0 1-5.200-2.600L3.500 15a1.500 1.500 0 0 1 2.200-2L7 14.300V11"/>'
DATA=json.dumps(dict(G=G,C=ALL,HI=HI),ensure_ascii=False,separators=(',',':'))
assert '&#' not in DATA and '&amp;' not in DATA,'entity'
import hashlib
SHV=hashlib.md5(open(S+'/tools/share.js','rb').read()).hexdigest()[:8]
PAGE=open(D+'/page.html',encoding='utf-8').read().replace('__DATA__',DATA).replace('__SHR__',f'<script src="tools/share.js?v={SHV}"></script>')
open(S+'/adhkar.html','w',encoding='utf-8').write(PAGE)
print('adhkar ok',len(ALL),'أقسام',sum(len(c['x']) for c in ALL.values()),'ذكرًا',len(PAGE)//1024,'KB')
