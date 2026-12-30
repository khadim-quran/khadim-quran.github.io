# -*- coding: utf-8 -*-
"""«الترجمة» داخل المصحف (30 ديسمبر 2026): tools/mtr.js و.css في مصحف حفص بكل لغات الواجهة. python3 _build/tr/tr_patch.py <الموقع> (من finish.sh قبل adult_build، آمن لو تكرر)
لغة ترجمة جديدة: langs.json وfetch.py. والربط: زر «اقرأ في المصحف» في بطاقة الكتاب (حقل "q" في books.json) وفي كارت الرئيسية (home2_patch)، والرابط mushaf.html?tr=ne."""
import sys,os,re,json,hashlib,shutil
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));L=json.load(open(H+'/langs.json',encoding='utf8'))
for l in L:assert l['v'] and all(os.path.exists(f"{S}/mushaf/tr/{l['id']}/{s}.json") for s in range(1,115)),l['id']
j=open(H+'/mtr.js',encoding='utf8').read();assert j.count('/*langs*/[]')==1
open(S+'/tools/mtr.js','w',encoding='utf8').write(j.replace('/*langs*/[]',json.dumps(L,ensure_ascii=False,separators=(',',':'))));shutil.copy(H+'/mtr.css',S+'/tools/mtr.css')
V=lambda f:hashlib.md5(open(S+'/tools/'+f,'rb').read()).hexdigest()[:8]
for f in('mushaf','mushaf-en','mushaf-ur'):
    p=f'{S}/{f}.html';o=t=open(p,encoding='utf-8',newline='').read();t=re.sub(r'<!--mtr-->.*?<!--/mtr-->','',t,flags=re.S)
    a="+(B.contains('pl')&&!B.contains('nofr')?62:0)+'px'";b="+(B.contains('pl')&&!B.contains('nofr')?62:0)+(window.KTRh||0)+'px'"
    if b not in t:assert t.count(a)==1,f;t=t.replace(a,b)
    # بطاقة «ضغطة على الصفحة» لا تغطي الترجمة لمن دخل من زر «اقرأ في المصحف»، وتظهر له في فتحة أخرى
    t,n=re.subn(r"setTimeout\(\(\)=>\{(?:if\(\$\('mtr'\).*?return\})?toast\(L\.hint\)",lambda m:"setTimeout(()=>{if($('mtr')||/[?&]tr=/.test(location.search)){LS.s('seen-tap3',0);return}toast(L.hint)",t);assert n==1,f
    # بطاقة أقدم (اضغط على رقمها لإظهار الأزرار) لم تعد صحيحة، وكانت تومض قبلها بخُمس ثانية
    t=re.sub(r"if\(!LS\.g\('seen',0\)\)\{LS\.s\('seen',1\);setTimeout\(\(\)=>toast\('[^']*'\),700\)\}","",t)
    k=t.rindex('</body>');t=t[:k]+f'<!--mtr--><link rel="stylesheet" href="tools/mtr.css?v={V("mtr.css")}"><script defer src="tools/mtr.js?v={V("mtr.js")}"></script><!--/mtr-->'+t[k:]
    if t!=o:open(p,'w',encoding='utf-8',newline='').write(t)
print('ترجمة المصحف',[(l['id'],l['v']) for l in L])
