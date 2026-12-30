# -*- coding: utf-8 -*-
"""تشكيل كلام الواجهة العربي (طلب د. إسلام، 30 ديسمبر 2026): العناوين والأزرار والرسائل في الصفحات العربية كلها.
نصوص المصدر تبقى بلا تشكيل كما كانت، وtools/tsk.js يشكّلها وقت العرض من dict.txt: سطر لكل عبارة مشكولة، ومفتاحها هي نفسها بلا تشكيل.
كلمة جديدة أو تصحيح = سطر في dict.txt ثم finish.sh. وما لم يُشكَّل بعدُ يطبعه:  NODE_PATH=... node _build/tsk/check.js http://127.0.0.1:8123/
خارج القاموس عمدًا: بطاقة الترحيب (‎.cdov) و«غرفة المحاضرات» (طلب د. إسلام ألا تتغيرا)، والقرآن والمتون، والتفسير ومعاني الكلمات وشروح الأسئلة ونصوص الأحاديث.
التشكيل مكتوب داخل كل صفحة، لا في ملف يُحمَّل وحده: مع النت البطيء كانت الصفحة تظهر بلا تشكيل ثواني حتى يصل الملف. وtools/tsk.js باقٍ لمن عنده صفحة قديمة محفوظة.
python3 _build/tsk/tsk_patch.py <site> --off   أول خطوة في finish.sh: ينزعه حتى لا تنسخه بقية الخطوات إلى صفحات اللغات
python3 _build/tsk/tsk_patch.py <site>   (آمن لو اتكرر، وآخر خطوة في finish.sh)"""
import sys,re,os,json,glob
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(p,encoding='utf-8',newline='').read()
cut=lambda t:re.sub(r'<script(?: defer)? src="tools/tsk\.js[^>]*></script>','',re.sub(r'<!--tsk0-->.*?<!--tsk1-->','',t,flags=re.S))
if '--off' in sys.argv:
    for p in glob.glob(S+'/*.html'):
        t=rd(p);u=cut(t)
        if u!=t:open(p,'w',encoding='utf-8',newline='').write(u)
    sys.exit()
DI=re.compile('[\u064b-\u0652]');D={}
for l in rd(H+'/dict.txt').split('\n'):
    l=' '.join(l.split())
    if not l or l[0]=='#':continue
    assert re.fullmatch('[\u0621-\u063a\u0641-\u0652 ]+',l),l
    k=DI.sub('',l);assert D.get(k,l)==l,('مكرر',l,D[k]);D[k]=l
for k in ('غرفة المحاضرات','أهلًا بك في خادم القرآن الكريم'):assert DI.sub('',k) not in D,k
js=rd(H+'/tsk.js').replace('for(const v of __D__','for(const v of '+json.dumps('|'.join(D[k] for k in sorted(D)),ensure_ascii=False))
open(S+'/tools/tsk.js','w',encoding='utf-8',newline='').write(js)
assert '</script' not in js and '<!--' not in js
IN='<!--tsk0--><script>'+re.sub(r'^//.*\n','',js,flags=re.M)+'</script><!--tsk1-->'
for f in ('index','mushaf','kids','matn','riwayat','book','exam','login'):
    p=f'{S}/{f}.html';t=rd(p);u=cut(t)
    i=re.search(r'<head[^>]*>',u).end();m=re.search(r'<meta charset[^>]*>',u);i=m.end() if m else i
    u=u[:i]+IN+u[i:]
    if u!=t:open(p,'w',encoding='utf-8',newline='').write(u)
print('tsk ok',len(D),len(js.encode())//1024,'KB')
