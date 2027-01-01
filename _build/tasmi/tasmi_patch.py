# -*- coding: utf-8 -*-
"""التسميع بالصوت في مصحف حفص (الملفات في tasmi/). يحقن السطرين في صفحات المصحف، ويمنع عامل الخدمة من تخزين ملفات المحرك مرتين.
python3 _build/tasmi/tasmi_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,re,hashlib
S=sys.argv[1];h=lambda f:hashlib.md5(open(f'{S}/tasmi/{f}','rb').read()).hexdigest()[:8]
tag=f'<!--tasmi--><link rel="stylesheet" href="tasmi/tasmi.css?v={h("tasmi.css")}"><script src="tasmi/tasmi.js?v={h("tasmi.js")}"></script><!--/tasmi-->'
for l in('','-en','-ur'):
    p=f'{S}/mushaf{l}.html';t=open(p,encoding='utf-8',newline='').read();t=re.sub(r'<!--tasmi-->.*?<!--/tasmi-->','',t,flags=re.S)
    assert t.count('</body></html>')==1,p
    open(p,'w',encoding='utf-8',newline='').write(t.replace('</body></html>',tag+'</body></html>'));print('tasmi ok',l or 'ar')
p=f'{S}/sw.js';t=open(p,encoding='utf-8',newline='').read();A="icon-[^/]*\\.png$/.test(u.pathname)";B="icon-[^/]*\\.png$|\\/tasmi\\/v6\\/(models|reference)\\//.test(u.pathname)"
if B not in t:
    assert t.count(A)==1;open(p,'w',encoding='utf-8',newline='').write(t.replace(A,B))
# المزامنة مع حساب جوجل (حساب الطالب نفسه) لا تعمل أثناء التسميع ولا مراجعة أخطائه، ولا بعد الجلسة مباشرة (1 يناير 2027، طلب د. إسلام): ترفع ما تغيّر حين يخرج من البرنامج (visibilitychange)، أو بعد دقيقتين بلا لمس
BZ="window.khTasmi&&khTasmi.busy&&khTasmi.busy()"
for b in('mushaf','riwayat'):
    for l in('','-en','-ur'):
        p=f'{S}/{b}{l}.html';t=open(p,encoding='utf-8',newline='').read();o=t
        for a,c in(("const editing=()=>/^(TEXTAREA|INPUT)$/.test(","const editing=()=>!!("+BZ+")||/^(TEXTAREA|INPUT)$/.test("),
                   ("async function run(apply){const ac=acct();if(!ac)return;","async function run(apply){const ac=acct();if(!ac)return;if("+BZ+"){clearTimeout(window.KSQ);window.KSQ=setTimeout(()=>{if(document.hidden&&!running)sync(false)},6000);return true}"),
                   ("setInterval(()=>{if(!acct()||document.hidden)return;","['pointerdown','keydown','touchstart'].forEach(e=>addEventListener(e,()=>{window.KIA=Date.now()},{passive:true,capture:true}));setInterval(()=>{if(!acct()||document.hidden||"+BZ+"||Date.now()-(window.KIA||0)<120000)return;")):
            if c in t:continue
            assert t.count(a)==1,(p,t.count(a),a);t=t.replace(a,c)
        if t!=o:open(p,'w',encoding='utf-8',newline='').write(t);print('tasmi sync guard',b+l)
