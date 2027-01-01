# -*- coding: utf-8 -*-
"""المصحف الهندي (1 يناير 2027): صفحة قراءة لمصحف الرسم الهندي الباكستاني، 610 صفحات في 15 سطرًا (تقسيم قدرة الله).
المصدر: مشروع DigitalKhatt (github.com/DigitalKhatt/digitalkhatt-js، الإيداع 37d0f14 بتاريخ 25 ديسمبر 2026):
  src/corpus.json   نص المصحف كلمة كلمة (83668 كلمة ومعها علامات الآي)، وأسماء السور والبسملات.
  src/original.json تقسيم الصفحات والسطور (indopak_15_lines_layout).
  fonts/digitalkhatt-indopak.woff2 الخط نفسه (DigitalKhattIndoPak-VF.woff2) بلا أي تعديل، برخصة SIL OFL 1.1 (fonts/OFL-DigitalKhattIndoPak.txt).
  النص والتقسيم منشوران أيضًا في مكتبة QUL (Tarteel) برخصة CC BY 4.0، فيُذكر المصدر في الصفحة.
النص لا يُعدَّل أبدًا: هذا السكربت ينسخه كما هو، ويحسب فقط أول آية في كل صفحة وبداية كل سورة للتنقل.
الفاتحة مرقّمة هنا على طريقة المصاحف الهندية (البسملة بلا رقم)، وعدد آيات كل سورة يُفحص مقابل kids/text.json.
الناتج: indopak.html (من page.html) وindopak/q.json. يفتحها زر «الطبعة» في المصحف (hn في tools/ed.js) على الآية نفسها.
python3 _build/indopak/build.py <الموقع>   (آمن لو اتكرر، ويشغّله finish.sh)"""
import sys,os,re,json,hashlib
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
c=json.load(open(H+'/src/corpus.json',encoding='utf8'));o=json.load(open(H+'/src/original.json',encoding='utf8'))
W=c['words'];P=o['pages'];C=[len(x) for x in json.load(open(S+'/kids/text.json',encoding='utf8'))]
assert len(W)==83668 and len(P)==610 and len(c['titles'])==114 and len(c['basmalas'])==114
D=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
sur=0;last={};pa=[];sp=[0]*114;prev=0
for pi,p in enumerate(P):
    first=None
    for l in p:
        if l[0]=='surah_name':
            sur=l[1];last[sur]=0;sp[sur-1]=sp[sur-1] or pi+1
            if first is None:first=[sur,1]
            continue
        if l[0]=='basmallah':continue
        a,b=l[0],l[1];assert a==prev+1,(pi,l);prev=b
        for i in range(a,b+1):
            if first is None:first=[sur,last[sur]+1]
            w=W[i-1]
            if '\u06dd' in w:
                m=re.search('[٠-٩]+',w)
                if m:n=int(m[0].translate(D));assert n>last[sur],(sur,n);last[sur]=n
    pa.append(first)
assert prev==len(W) and all(last[s]==C[s-1] for s in range(1,115)) and all(sp)
q={'w':W,'p':P,'t':c['titles'],'b':c['basmalas'],'c':o.get('centeredAyahLines',[]),'pa':pa,'sp':sp,'g':o['geometry']}
os.makedirs(S+'/indopak',exist_ok=True)
js=json.dumps(q,ensure_ascii=False,separators=(',',':'))
old=open(S+'/indopak/q.json',encoding='utf8').read() if os.path.exists(S+'/indopak/q.json') else ''
if old!=js:open(S+'/indopak/q.json','w',encoding='utf8').write(js)
V=lambda f:hashlib.md5(open(f,'rb').read()).hexdigest()[:8]
t=open(H+'/page.html',encoding='utf8').read().replace('{QV}',V(S+'/indopak/q.json')).replace('{FV}',V(S+'/fonts/digitalkhatt-indopak.woff2'))
p=S+'/indopak.html'
if not os.path.exists(p) or open(p,encoding='utf8').read()!=t:open(p,'w',encoding='utf8').write(t)
print('indopak',len(P),'صفحة',len(W),'كلمة')
