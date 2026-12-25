# -*- coding: utf-8 -*-
"""بطاقة الترحيب: زر «شارك البطاقة» (صورة)، ومن غير عدّ (1 من 6)، وختم الشيخ واضح في المقاسات الصغيرة.
python3 _build/card/card_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,os,re,shutil,hashlib
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));shutil.copy(D+'/card.js',S+'/tools/card.js')
V=hashlib.md5(open(D+'/card.js','rb').read()).hexdigest()[:8];TAG=f'<!--card0--><script defer src="tools/card.js?v={V}"></script><!--card1-->'
for f in ('index.html','en.html','ur.html'):
    p=S+'/'+f;x=open(p,encoding='utf-8',newline='').read()
    def r(a,b):
        global x
        if b in x: return
        assert x.count(a)==1,(f,x.count(a),a);x=x.replace(a,b)
    r("function cdHTML(c){const tt=","function cdHTML(c){window._cd=c;const tt=")
    r('<div class="cdr">${esc(c.r)}</div>',r"<div class=\"cdr\">${esc(c.r.replace(/\s*\(\s*\d+\D+\d+\s*\)\s*$/,''))}</div>".replace('\\"','"'))
    r('<img src="seal.webp" alt="" width="64" height="64">','<img src="seal-m.webp" alt="" width="104" height="104">')
    r('<img src="seal.webp" alt="" width="34" height="34">','<img src="seal-s.webp" alt="" width="46" height="46">')
    r('''`<img src="${sl.getAttribute('src')}" alt="" width="40" height="40">`''','`<img src="seal-s.webp" alt="" width="46" height="46">`')
    r("ov.querySelector('.cdbody').innerHTML=cdHTML(n)};","ov.querySelector('.cdbody').innerHTML=cdHTML(n);window.khCard&&khCard(ov)};")
    r("setTimeout(()=>ov.querySelector('.cdc')?.focus(),50)}","window.khCard&&khCard(ov);setTimeout(()=>ov.querySelector('.cdc')?.focus({preventScroll:true}),50)}")
    r('html body .tjd>summary img{width:34px;height:34px;','html body .tjd>summary img{width:46px;height:46px;')
    x=re.sub('<!--card0-->.*?<!--card1-->','',x,flags=re.S);k=x.rindex('</body>');x=x[:k]+TAG+x[k:]
    open(p,'w',encoding='utf-8',newline='').write(x);print('card ok',f)
p=S+'/sw.js';x=open(p,encoding='utf-8',newline='').read()
if 'seal-m.webp' not in x: open(p,'w',encoding='utf-8',newline='').write(x.replace("'seal.webp',","'seal.webp','seal-m.webp','seal-s.webp','tools/card.js',",1))
