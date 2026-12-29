# -*- coding: utf-8 -*-
"""الجولة التعريفية (طلب د. إسلام، 30 ديسمبر 2026): tools/tour.js في كل صفحة. النصوص والخطوات كلها فيه، وكل خطوة محدد زر ثم النص بخمس لغات.
python3 _build/tour/tour_patch.py <مجلد الموقع>   (آمن لو اتكرر، داخل finish.sh قبل adult_build)"""
import sys,re,hashlib
S=sys.argv[1];V='<!--tour--><script src="tools/tour.js?v=%s" defer></script><!--/tour-->'%hashlib.md5(open(S+'/tools/tour.js','rb').read()).hexdigest()[:8]
for f in ['index','en','ur','kids','book','mushaf','mushaf-en','mushaf-ur','riwayat','riwayat-en','riwayat-ur']:
    p=f'{S}/{f}.html';o=t=open(p,encoding='utf-8',newline='').read();t=re.sub(r'<!--tour-->.*?<!--/tour-->','',t,flags=re.S);k=t.rindex('</body>');t=t[:k]+V+t[k:]
    if t!=o:open(p,'w',encoding='utf-8',newline='').write(t)
print('tour ok')
