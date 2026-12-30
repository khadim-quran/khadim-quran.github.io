# -*- coding: utf-8 -*-
"""طيبة النشر: من ملف الوورد (دار الإسلام) إلى text.json بلا تغيير حرف ولا تشكيل، ومعه لون الملف نفسه (الأحمر = القراء ورموزهم).
soffice --headless --convert-to docx ar_tibah_alnshr_fi_alkraat_alashr.doc ثم python3 -I parse.py <word/document.xml>
الناتج: v: لكل بيت شطران، وكل شطر كلمات، وكل كلمة قطع [نص، أحمر؟]. وh: [قبل أي بيت، العنوان كما هو]. وخطوات البناء في build.py"""
import sys,re,json,os
from xml.etree import ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
P=[]
for p in E.parse(sys.argv[1]).iter(W+'p'):
    ch=[]
    for r in p.iter(W+'r'):
        c=r.find(f'{W}rPr/{W}color');red=c is not None and c.get(W+'val')=='FF0000'
        for t in r:
            s=(t.text or '') if t.tag==W+'t' else '\n' if t.tag in(W+'br',W+'cr') else ' ' if t.tag==W+'tab' else ''
            ch+=[(x,red) for x in s]
    L=[[]]
    for x in ch:
        if x[0]=='\n':L.append([])
        else:L[-1].append(x)
    P+=[l for l in L if ''.join(x[0] for x in l).strip()]
def words(ch):
    o=[[]]
    for x,red in ch:
        if x.isspace():
            if o[-1]:o.append([])
            continue
        w=o[-1]
        if w and (w[-1][1]==red or '\u064b'<=x<='\u0652'):w[-1][0]+=x   # الحركة على لون حرفها
        else:w.append([x,red])
    if not o[-1]:o.pop()
    r=[]
    for w in o:  # علامة الترقيم مع الكلمة التي قبلها
        if r and re.fullmatch('[:،.]+',''.join(s for s,_ in w)):r[-1].append(['\u00a0'+''.join(s for s,_ in w),False])
        else:r.append(w)
    return [[[s,int(c)] for s,c in w] for w in r]
V=[];T=[];end=''
for ch in P:
    s=''.join(x[0] for x in ch);m=re.match(r'\s*\[(\d+)\]\s?',s)
    if m:
        assert int(m[1])==len(V)+1,s;b=ch[m.end():];z=''.join(x[0] for x in b);q=re.search(r'\*\s?\*\s?\*',z);assert q,z
        V.append([words(b[:q.start()]),words(b[q.end():])])
        raw=re.sub(r'\s+','',z.replace('*',''));mine=re.sub(r'\s+','',''.join(s for h in V[-1] for w in h for s,_ in w));assert raw==mine,(raw,mine)
    elif V and len(V)==1015:end=s.strip()
    else:T.append([len(V)+1,s.strip()])
assert len(V)==1015
json.dump(dict(v=V,h=T,end=end),open(os.path.dirname(os.path.abspath(__file__))+'/text.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(V),len(T),end)
