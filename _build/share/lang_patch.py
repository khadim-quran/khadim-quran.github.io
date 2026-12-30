# -*- coding: utf-8 -*-
"""زر المشاركة بجانب كل لغة (طلب د. إسلام، 30 ديسمبر 2026) في لوحة اللغة بكل الصفحات. آخر خطوة في finish.sh، بعد توليد كل الصفحات. آمن التكرار.
python3 _build/share/lang_patch.py .
الكود في tools/lang.js، وصفحات المعاينة s/l-*.html من share_patch.py، وصورها من og_lang.py. لغة جديدة: سطر في الثلاثة."""
import sys,re,glob,hashlib
S=sys.argv[1];n=0;v=hashlib.md5(open(S+'/tools/lang.js','rb').read()).hexdigest()[:8];V=f'<!--lgs--><script src="tools/lang.js?v={v}"></script><!--/lgs-->'
A=re.compile(r"""(aria-pressed="\$\{k===(?:me|'\w\w')\}">\$\{N\[k\]\}</button>`\))\.join\(''\);""")
B=""".map((h,i)=>`<span class="lgc">${h}${khLang.b(Object.keys(N)[i])}</span>`).join('');"""
for f in sorted(glob.glob(S+'/*.html')):
    t=a=open(f,encoding='utf-8',newline='').read();ne=f.endswith('/ne.html')
    if not ne and 'const btns=()=>Object.keys(N)' not in t:continue
    if not ne and B not in t:t,c=A.subn(lambda m:m[1]+B,t);assert c==1,(f,c)
    t=re.sub(r'<!--lgs-->.*?<!--/lgs-->','',t);k=t.index('<script',t.index('<body'));t=t[:k]+V+t[k:];n+=1
    if t!=a:open(f,'w',encoding='utf-8',newline='').write(t)
print('lang share ok',n)
