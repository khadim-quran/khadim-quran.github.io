# -*- coding: utf-8 -*-
"""كلمات الشيخ القصيرة: بطاقة في الترحيب، وعنوان في «من توجيهات فضيلة الشيخ». النصوص في words.json بالخمس لغات.
كلمة جديدة = عنصر جديد في words.json، بنص الشيخ كما هو. python3 _build/words/words_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh)"""
import sys,os,json,re
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));W=json.load(open(D+'/words.json',encoding='utf-8'))
CSS='<style id="wdcss">.cdq.cdwd{white-space:pre-line;line-height:1.75;text-wrap:balance}.cdq.cdwd .cdst{display:block;font-size:1.5em;line-height:1.4;margin:2px 0 8px;padding-bottom:10px;border-bottom:1.5px solid color-mix(in srgb,var(--gold) 65%,transparent)}</style>'
A="<div class=\"cdq${c.k==='h'?' cdh':''}\">${c.t?";B="<div class=\"cdq${c.k==='h'?' cdh':''}${c.w?' cdwd':''}\">${c.t?"
for f in('index','en','ur'):
    p=f'{S}/{f}.html';s=open(p,encoding='utf-8',newline='').read()
    s=re.sub(r'\{"k": "s", "w": "[^"]*"[^{}]*\}(?:, )?','',s)
    k=[m.end() for m in re.finditer(r'cardsS:\[',s)];assert len(k)==3,k   # عربي، إنجليزي، أردو
    for g,i in reversed(list(zip(('ar','en','ur'),k))):
        s=s[:i]+''.join(json.dumps({'k':'s','w':w['key'],**w[g]},ensure_ascii=False)+', ' for w in W)+s[i:]
    if B not in s:assert s.count(A)==1,(f,s.count(A));s=s.replace(A,B)
    s=re.sub(r'<style id="wdcss">.*?</style>','',s,flags=re.S);s=s.replace('</head>',CSS+'</head>',1)
    open(p,'w',encoding='utf-8',newline='').write(s);print('words ok',f)
p=D+'/../i18n/adult.json';d=json.load(open(p,encoding='utf-8'));n=dict(d)
for w in W:
    for q in('t','x','r'):
        if q in w['en']:n[w['en'][q]]=[w['fr'][q],w['id'][q]]
if n!=d:json.dump(n,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
