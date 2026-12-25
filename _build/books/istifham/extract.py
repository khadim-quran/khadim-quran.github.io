import sys,json
from xml.etree import ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def runs(p):
    out=[]
    for r in p.iter(W+'r'):
        rp=r.find(W+'rPr');col=None;b=False;font=None
        if rp is not None:
            c=rp.find(W+'color');col=c.get(W+'val') if c is not None else None
            bb=rp.find(W+'b');b=bb is not None and bb.get(W+'val') not in ('0','false')
            f=rp.find(W+'rFonts');font=(f.get(W+'cs') or f.get(W+'ascii')) if f is not None else None
            if rp.find(W+'vertAlign') is not None: pass
        t=''.join((e.text or '') for e in r if e.tag==W+'t')
        if r.find(W+'footnoteReference') is not None: t='[^%s]'%r.find(W+'footnoteReference').get(W+'id')
        if t: out.append([t,col,b,font])
    return out
def blocks(node):
    res=[]
    for ch in node:
        if ch.tag==W+'p':
            rr=runs(ch)
            if ''.join(x[0] for x in rr).strip(): res.append({'p':rr})
        elif ch.tag==W+'tbl':
            rows=[]
            for tr in ch.iter(W+'tr'):
                rows.append([[runs(p) for p in tc.iter(W+'p') if ''.join(x[0] for x in runs(p)).strip()] for tc in tr.findall(W+'tc')])
            res.append({'t':rows})
        elif ch.tag==W+'sdt':
            c=ch.find(W+'sdtContent')
            if c is not None: res+=blocks(c)
    return res
d=ET.parse(sys.argv[1]+'/word/document.xml').getroot().find(W+'body')
fn={}
for f in ET.parse(sys.argv[1]+'/word/footnotes.xml').getroot().findall(W+'footnote'):
    fn[f.get(W+'id')]=blocks(f)
json.dump({'body':blocks(d),'fn':fn},open(sys.argv[2],'w'),ensure_ascii=False)
