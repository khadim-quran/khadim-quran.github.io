#!/usr/bin/env python3
"""python3 _build/i18n/langs5.py .   خمس لغات في كل أزرار اللغة والتحويل بين الصفحات. آمن لو اتكرر."""
import re,sys,os
S=sys.argv[1]
for base in('index','mushaf','riwayat'):
    F={'ar':base+'.html','en':'en.html' if base=='index' else base+'-en.html','ur':'ur.html' if base=='index' else base+'-ur.html','fr':'fr.html' if base=='index' else base+'-fr.html','id':'id.html' if base=='index' else base+'-id.html'}
    for l in('ar','en','ur'):
        p=os.path.join(S,F[l]);h=open(p,encoding='utf-8').read();o=h
        h=re.sub(r'(?<=[ ,])(P|PG)=\{"ar": ?"'+re.escape(F['ar'])+r'", ?"en": ?"[^"]+", ?"ur": ?"[^"]+"\}',lambda m:m[1]+'={'+','.join(f'"{k}":"{F[k]}"' for k in('ar','en','fr','id','ur'))+'}',h)
        h=h.replace("N={ar:'الْعَرَبِيَّة',en:'English',ur:'اردو'}","N={ar:'الْعَرَبِيَّة',en:'English',fr:'Français',id:'Indonesia',ur:'اردو'}")
        h=h.replace(f"['en','{F['en']}','English'],['ur','{F['ur']}','اردو']",f"['en','{F['en']}','English'],['fr','{F['fr']}','Français'],['id','{F['id']}','Indonesia'],['ur','{F['ur']}','اردو']")
        h=h.replace("['en.html','English'],['ur.html','اردو']]","['en.html','English'],['fr.html','Français'],['id.html','Indonesia'],['ur.html','اردو']]")
        if 'hreflang="fr"' not in h:h=h.replace('<link rel="alternate" hreflang="ur"',''.join(f'<link rel="alternate" hreflang="{k}" href="https://khadimquran.com/{F[k]}">' for k in('fr','id'))+'<link rel="alternate" hreflang="ur"',1)
        if l=='ar' and base=='index':
            h=h.replace("v=N.includes('ar')?'ar':N.find(l=>P[l])||'en';","v=N.includes('ar')?'ar':N.map(l=>l==='in'||l==='ms'?'id':l).find(l=>P[l])||'en';")
            h=re.sub(r"const F=N\.map\(.*?localStorage\.setItem\('khadim-lang-kids',F\)",'',h)
        if '/*l5*/' not in h:h=h.replace('</style>','/*l5*/.lgs{grid-template-columns:repeat(auto-fit,minmax(92px,1fr))!important}.langs{flex-wrap:wrap}.wgl{flex-wrap:wrap}</style>',1)
        n=h.count('"fr":"'+F['fr']+'"')
        if h!=o:open(p,'w',encoding='utf-8').write(h)
        print(F[l],'maps',n,'lists',h.count("'Français']"),'N',h.count("fr:'Français',id:'Indonesia'"))
p=os.path.join(S,'kids.html');h=open(p,encoding='utf-8').read()
h=h.replace("fr:'en.html',id:'en.html'","fr:'fr.html',id:'id.html'").replace('fr:"en.html",id:"en.html"','fr:"fr.html",id:"id.html"');open(p,'w',encoding='utf-8').write(h)
# محاولة ثانية وحدها لو تعثّر تحميل ترجمة المعاني أو التفسير
import glob as _g,sys
for _f in _g.glob(sys.argv[1]+'/*.html'):
    _t=_o=open(_f,encoding='utf-8').read()
    _t=_t.replace("h=await fetch(u);if(!h.ok)throw 0;","h=await fetch(u).catch(()=>0);if(!h||!h.ok){await new Promise(r=>setTimeout(r,900));h=await fetch(u)}if(!h.ok)throw 0;")
    _a="TRC['p'+s]=fetch('https://quranenc.com/api/v1/translation/sura/'+TRK+'/'+s).then("
    _t=_t.replace(_a,"TRC['p'+s]=(f=>f().then(r=>r.ok?r:Promise.reject()).catch(()=>new Promise(r=>setTimeout(r,900)).then(f)))(()=>fetch('https://quranenc.com/api/v1/translation/sura/'+TRK+'/'+s)).then(")
    if _t!=_o:open(_f,'w',encoding='utf-8').write(_t);print('retry',_f)
