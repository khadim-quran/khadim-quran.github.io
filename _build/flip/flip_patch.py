# -*- coding: utf-8 -*-
"""تقليب الصفحة كالورق (الافتراضي) أو بالسحب، وصوت التقليب، في مصحف حفص ومصاحف الروايات.
python3 _build/flip/flip_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,os,re
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__))
css=open(D+'/flip.css',encoding='utf-8').read().strip();js=open(D+'/flip.js',encoding='utf-8').read().strip()
def cut(t,a,b):
    i=t.find(a)
    if i<0:return t
    j=t.index(b,i);return t[:i]+t[j:]
def one(t,a,b,p):
    if b in t:return t
    assert t.count(a)==1,(p,a[:60],t.count(a));return t.replace(a,b)
for b in('mushaf','riwayat'):
    for l in('','-en','-ur'):
        p=f'{S}/{b}{l}.html';t=open(p,encoding='utf-8',newline='').read()
        i=t.find('<!--flip0-->')
        if i>=0:t=t[:i]+t[t.index('<!--flip1-->',i)+12:]
        # الصوت القديم كان من رابط خارجي لم يعد موجودًا
        t=cut(t," // صوت تقليب حقيقي (planish"," const lang=()=>`<div class=\"lgs\">")
        if '${khTurn.ui(sw)}' not in t:t=one(t,"<h3>${LK0.t}</h3>${sw('s-dp',LK0.d,look().d)}${sw('s-fs',LK0.s,look().s)}","${khTurn.ui(sw)}<h3>${LK0.t}</h3>${sw('s-dp',LK0.d,look().d)}",p)
        if 'khTurn.wire()' not in t.split('window.khTurn=')[0]:
            a="$('s-fs').onchange=e=>{lookS(";i=t.index(a);e="},100)}};";j=t.index(e,i)+len(e);t=t[:i]+'khTurn.wire();'+t[j:]
        # مصاحف الروايات تشغّل نصوصها بالترتيب بعد تحميل الرواية (rwx)
        R=b=='riwayat';i=t.index('<script>(async()=>{const bk=') if R else t.rindex('</body>');t=t[:i]+'<!--flip0--><style>'+css+'</style><script'+(' type="text/plain" class="rwx"' if R else '')+'>'+js+'</script><!--flip1-->'+t[i:]
        open(p,'w',encoding='utf-8',newline='').write(t);print('flip ok',b+l)
