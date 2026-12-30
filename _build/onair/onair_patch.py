# -*- coding: utf-8 -*-
"""شريط «الآن بث مباشر» في الرئيسية وقت الدرس (طلب د. إسلام، 30 ديسمبر 2026): tools/onair.js، والشرح في أوله.
python3 _build/onair/onair_patch.py <مجلد الموقع>   (آمن لو اتكرر، داخل finish.sh قبل adult_build)"""
import sys,re,hashlib
S=sys.argv[1];V='<!--onair--><script src="tools/onair.js?v=%s" defer></script><!--/onair-->'%hashlib.md5(open(S+'/tools/onair.js','rb').read()).hexdigest()[:8]
for f in ['index','en','ur']:
    p=f'{S}/{f}.html';o=t=open(p,encoding='utf-8',newline='').read();t=re.sub(r'<!--onair-->.*?<!--/onair-->','',t,flags=re.S);k=t.rindex('</body>');t=t[:k]+V+t[k:]
    if t!=o:open(p,'w',encoding='utf-8',newline='').write(t)
print('onair ok')
