# -*- coding: utf-8 -*-
"""القرآن في قسم الأطفال داخل مصحف حفص نفسه: ‎mushaf*.html?kd=h‎ (حفظ) و‎?kd=m‎ (مراجعة). الملفات kids/hq.js وkids/hq.css وkids/frames.
python3 _build/kq/kq_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh بعد tasmi_patch وقبل adult_build)"""
import sys,re,hashlib
S=sys.argv[1];h=lambda f:hashlib.md5(open(f'{S}/kids/{f}','rb').read()).hexdigest()[:8]
HD='<!--kq0--><script>if(/[?&]kd=[hm]/.test(location.search)){document.documentElement.classList.add(\'kd\');window.KDM=/^(page|trk|paper|plain2|big|read)$/;document.write(\'<link rel="stylesheet" href="kids/hq.css?v=%s">\')}</script><!--/kq0-->'%h('hq.css')
BD='<!--kq1--><script>if(window.KDM)document.write(\'<script src="kids/hq.js?v=%s"><\\/script>\')</script><!--/kq1-->'%h('hq.js')
A="s(k,v){try{localStorage.setItem('khadim-mushaf-'+k,JSON.stringify(v))}catch(e){}}";B="s(k,v){if(window.KDM&&KDM.test(k))return;try{localStorage.setItem('khadim-mushaf-'+k,JSON.stringify(v))}catch(e){}}"
C="location.replace(P[v]+location.search+location.hash)";D="/[?&]kd=/.test(location.search)||"+C
for l in('','-en','-ur'):
    p=f'{S}/mushaf{l}.html';t=open(p,encoding='utf-8',newline='').read()
    t=re.sub(r'<!--kq(\d)-->.*?<!--/kq\1-->','',t,flags=re.S).replace(B,A).replace(D,C)
    assert t.count(A)==1 and t.count(C)==1 and t.count('<!--/kp-->')==1 and t.count('</body></html>')==1,p
    t=t.replace(A,B).replace(C,D).replace('<!--/kp-->','<!--/kp-->'+HD).replace('</body></html>',BD+'</body></html>')
    open(p,'w',encoding='utf-8',newline='').write(t);print('kq ok',l or 'ar')
