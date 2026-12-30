# -*- coding: utf-8 -*-
"""طيبة النشر داخل المتون: صور الصفحات من render.js، ومكان كل كلمة، والمرجع الصوتي للتسميع. مرة واحدة أو إذا تغيّر النص:
soffice لتحويل الوورد ثم parse.py، ثم: NODE_PATH=... node render.js <الموقع> <مجلد>، ثم python3 build.py <مجلد> <الموقع>، ثم finish.sh
المصدر: دار الإسلام islamhouse.com، عن برنامج مشكاة علوم القرآن. SHA-256 لملف الوورد: 0b00b133712a3491c67324f040d71a4f7b7a1d1108f5f9e6dfda55d642ddb901
النص المعروض كما في الملف حرفًا وتشكيلًا. ref() ينقل الحركة المكتوبة قبل حرفها للمرجع الصوتي وحده، ولا يمس المعروض."""
import sys,json,os,re
from PIL import Image
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/..');import phon
from babs import C
A,S=sys.argv[1:3];O=S+'/matn/tayyibah'
J=lambda w:re.sub('\u00a0[:،.]+$','',''.join(s for s,_ in w))
V='[\u064b-\u0650\u0652]'
def ref(w):
    w=re.sub('\u0649(?=[\u064b-\u0652])','\u064a',w)
    w=re.sub('[^\u0621-\u0652]','',w).replace('\u0640','');w=re.sub('^([\u064b-\u0652]+)([\u0621-\u064a])',r'\2\1',w)
    w=re.sub(r'(ل\u0651?)([اأإ])(?!\u064b)([\u064e\u064f\u0650])(?=\u0651)',r'\1\2',w);w=re.sub(r'(ل\u0651?)ا([\u064e\u064f\u0650])',r'\1\2ا',w)
    w=re.sub(r'([\u0621-\u064a]\u0651?)ا('+V+r')(?![\u0651])',lambda m:m[1]+m[2]+'ا' if len(m[1])<3 else m[0],w)
    return w
def img(p):
    os.makedirs(O,exist_ok=True)
    for a,b,q in(('d','d',72),('','',72),('b','db',60)):Image.open(f'{A}/{a}{p}.png').convert('RGB').save(f'{O}/{b}{p}.webp',quality=q,method=6)
if __name__=='__main__':
    D=json.load(open(H+'/text.json',encoding='utf8'));G=json.load(open(A+'/geo.json'));T=[[[J(w) for w in h] for h in v] for v in D['v']];pages=[];g=[];first={}
    for p,x in enumerate(G['g'],1):
        L=[]
        for n,l,ws in zip(x['v'],x['l'],x['w']):
            w=T[n-1][0]+T[n-1][1];assert len(w)==len(ws),n;first.setdefault(n,p);L.append([[s+('' if i<len(w)-1 else '\u00a0'+str(n)),n,i+1] for i,s in enumerate(w)])
        pages.append(L);g.append(dict(c=G['c'],l=x['l'],w=x['w'],n=x['n']))
    assert sum(map(len,pages))==1015
    json.dump(dict(p=pages,g=g,rub=[[1,n,t,first[n]] for n,t in C['tayyibah']],c=[1015]),open(O+'.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    base=json.load(open(S+'/tasmi/v6/reference/ref-v6-45.json'));r=phon.asset([[' '.join(ref(w) or w for w in h) for h in v] for v in T],'tayyibah',base)
    for a,v in zip(r['ayahs'],T):a['w']=v[0]+v[1]
    json.dump(r,open(O+'-ref.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    with Pool(4) as P:P.map(img,range(1,len(pages)+1))
    print('tayyibah',len(pages),'صفحة',len(C['tayyibah']),'بابًا')
