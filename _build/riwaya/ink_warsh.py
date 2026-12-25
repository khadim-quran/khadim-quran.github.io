# إعادة خريطة ألوان ورش من riwayat/kh-warsh.json (بعد warsh_fix.py). الاستعمال من جذر المستودع: python3 _build/riwaya/ink_warsh.py
import sys,json,re,os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
import inkmap as I
src=open(D+'/prep.py').read();ns={};i=src.index('def madd(');j=src.index('HA={**');exec('import re\n'+src[i:j],ns);madd=ns['madd']
r='warsh';S=os.path.dirname(os.path.dirname(D))
def ex(key,t,nx,sg):
    if r!='warsh': return []
    return [(c,a,b) for c,a,b in madd(t,nx) if not any(a<z[2] and z[1]<b and 's' in z[0] for z in sg)]
P,st=I.run(S,r,ex)
json.dump([{k:[[c]+R for c,R,_ in v] for k,v in p.items()} for p in P],open(S+'/riwayat/ink-warsh.json','w'),separators=(',',':'))
print({k:(v if not isinstance(v,list) else len(v)) for k,v in st.items()})
