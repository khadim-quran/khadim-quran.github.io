# -*- coding: utf-8 -*-
"""نظم قصير (تحفة الأطفال، الجزرية) من ملفنا النصي <متن>.txt إلى <متن>.json بصيغة طيبة النشر نفسها (tayyibah/parse.py).
python3 -I parse.py <متن>   ثم render.js ثم build.py (الأوامر في أول build.py)
صيغة الملف: «# مفتاح: قيمة» للعنوان والمؤلف والمصدر والخاتمة، و«## اسم الباب»، وكل بيت سطر فيه شطراه بينهما |، وما بين {} أحمر (الرموز والأمثلة القرآنية).
النص نصنا نحن، كُتب وروجع على أكثر من نسخة منشورة، ولا يُنقل إليه تحقيق أو حاشية من طبعة محفوظة الحقوق. وطلب الشيخ (1 يناير 2027) أن يكون الأصل نسخة الشيخ محمد تميم الزعبي: الكلمات وترتيب الأبيات على تحقيقه، وما خالفه يُذكر للشيخ."""
import sys,re,json,os
H=os.path.dirname(os.path.abspath(__file__));m=sys.argv[1]
def words(s):
    ch=[];red=False
    for x in s:
        if x=='{':red=True
        elif x=='}':red=False
        else:ch.append((x,red))
    o=[[]]
    for x,r in ch:
        if x.isspace():
            if o[-1]:o.append([])
            continue
        w=o[-1]
        if w and (w[-1][1]==r or '\u064b'<=x<='\u0652'):w[-1][0]+=x   # الحركة على لون حرفها
        else:w.append([x,r])
    if not o[-1]:o.pop()
    return [[[s,int(c)] for s,c in w] for w in o]
M={};V=[];T=[]
for l in open(f'{H}/{m}.txt',encoding='utf8'):
    l=l.strip()
    if not l:continue
    if l.startswith('## '):T.append([len(V)+1,l[3:].strip()]);continue
    if l.startswith('# '):k,v=l[2:].split(':',1);M[k.strip()]=v.strip();continue
    a,b=l.split('|');assert l.count('{')==l.count('}'),l;V.append([words(a),words(b)])
    assert re.fullmatch('[\u0621-\u0652\u0670 ]+',re.sub('[{}|]','',l)),l
# عدد أبيات كل باب بجوار عنوانه، كما في طيبة النشر
T=[[n,f'{t} ({(T[i+1][0] if i+1<len(T) else len(V)+1)-n})'] for i,(n,t) in enumerate(T)]
json.dump(dict(v=V,h=T,end=M.pop('end'),meta=M),open(f'{H}/{m}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(m,len(V),'بيتًا',len(T),'بابًا')
