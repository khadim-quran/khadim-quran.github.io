# -*- coding: utf-8 -*-
"""الاستماع في الخلفية والشاشة مقفولة، في مصحف حفص (تلاوته ملف لكل آية). مصاحف الروايات تلاوتها ملف واحد لكل سورة، فلا تحتاجه.
python3 _build/bgplay/bg_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh بعد flip_patch)"""
import sys,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));js=open(D+'/bg.js',encoding='utf-8').read().strip()
for b in('mushaf',):
    for l in('','-en','-ur'):
        p=f'{S}/{b}{l}.html';t=open(p,encoding='utf-8',newline='').read();i=t.find('<!--bg0-->')
        if i>=0:t=t[:i]+t[t.index('<!--bg1-->',i)+10:]
        assert t.count('<!--flip0-->')==1,p
        t=t.replace('<!--flip0-->','<!--bg0--><script>'+js+'</script><!--bg1--><!--flip0-->')
        open(p,'w',encoding='utf-8',newline='').write(t);print('bg ok',b+l)
