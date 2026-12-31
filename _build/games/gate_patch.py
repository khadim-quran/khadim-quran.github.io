# خطوة الاسم والشكل ومقدار الحفظ: لازمة لكل شخص. آمن لو تكرر، وقبل finish.sh
import sys,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));g=open(D+'/gate.js',encoding='utf8').read().strip()
for f in ('index','en','ur'):
    p=f'{S}/{f}.html';t=open(p,encoding='utf8').read();t,n=re.subn(r'<!--whogate-->.*?<!--/whogate-->',lambda m:g,t,flags=re.S);assert n==1,f;open(p,'w',encoding='utf8').write(t)
p=S+'/kids.html';t=open(p,encoding='utf8').read()
for a,b in (("no:'لم أبدأ بعد'","no:'قِصَارُ السُّوَرِ أَوْ أَقَلّ'"),("no:'Not started yet'","no:'Short surahs or less'"),("no:'ابھی شروع نہیں کیا'","no:'چھوٹی سورتیں یا اس سے کم'")):
    assert t.count(a)+t.count(b)==1,a;t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t);print('gate ok')
