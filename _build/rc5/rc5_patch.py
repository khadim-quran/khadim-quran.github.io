# -*- coding: utf-8 -*-
"""قرّاء الخمسة الكبار (طلب د. إسلام، 1 يناير 2027): صوت مصاحف القراءات من «أسيادنا الخمسة الكبار» فقط
(الحصري، المنشاوي، عبد الباسط، مصطفى إسماعيل، محمود علي البنا). ومن ليس منهم ويعمل الآن يبقى، في آخر الاختيارات.
- حفص (mushaf*.html): نضيف مصطفى إسماعيل والبنا إلى RCS (everyayah آية آية).
- الروايات (riwayat*.html): RDX = قرّاء إضافيون لكل رواية من mp3quran بمواضع الآيات. ورش: عبد الباسط.
  الاختيار في «الاستماع» (صف «بصوت من؟»)، ويُحفظ في khadim-mushaf-<رواية>~rc. ولو اختلف عدد آيات السورة عند القارئ
  الإضافي عن عدّ الرواية، تُقرأ السورة بالقارئ الأول.
python3 _build/rc5/rc5_patch.py <مجلد الموقع>   (آمن لو تكرر، ومن finish.sh قبل adult_build)."""
import sys,os
S=sys.argv[1]
def rd(f): return open(f,encoding='utf-8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf-8',newline='').write(t)
def sub(t,a,b,f):
    assert t.count(a)==1,(f,t.count(a),a[:80]);return t.replace(a,b)
# ---- حفص
NEW={'mushaf.html':',["e","Mustafa_Ismail_48kbps","الشَّيْخُ مُصْطَفَى إِسْمَاعِيل","الشَّيْخُ مُصْطَفَى إِسْمَاعِيل"],["n","mahmoud_ali_al_banna_32kbps","الشَّيْخُ الْبَنَّا","الشَّيْخُ مَحْمُود عَلِيّ الْبَنَّا"]',
     'mushaf-en.html':',["e","Mustafa_Ismail_48kbps","Sheikh Mustafa Ismail","Sheikh Mustafa Ismail"],["n","mahmoud_ali_al_banna_32kbps","Sheikh al-Banna","Sheikh Mahmoud Ali al-Banna"]',
     'mushaf-fr.html':',["e","Mustafa_Ismail_48kbps","Cheikh Moustafa Ismaïl","Cheikh Moustafa Ismaïl"],["n","mahmoud_ali_al_banna_32kbps","Cheikh al-Banna","Cheikh Mahmoud Ali al-Banna"]',
     'mushaf-id.html':',["e","Mustafa_Ismail_48kbps","Syekh Mustafa Ismail","Syekh Mustafa Ismail"],["n","mahmoud_ali_al_banna_32kbps","Syekh al-Banna","Syekh Mahmud Ali al-Banna"]',
     'mushaf-ur.html':',["e","Mustafa_Ismail_48kbps","شیخ مصطفیٰ اسماعیل","شیخ مصطفیٰ اسماعیل"],["n","mahmoud_ali_al_banna_32kbps","شیخ البنا","شیخ محمود علی البنا"]'}
for f,add in NEW.items():
    p=S+'/'+f;t=rd(p)
    if 'Mustafa_Ismail_48kbps' in t: continue
    i=t.index('const RCS=[');j=t.index(']],RC=()=>',i)
    t=t[:j+1]+add+t[j+1:];wr(p,t)
# ---- الروايات
RDXL={'riwayat-fr.html':'Cheikh Abdul Basit','riwayat-id.html':'Syekh Abdul Basith'}
RDXF=lambda f:"const RDX={warsh:[[52,'abdulbasit-abdulsamad/r2',{ar:'الشَّيْخُ عَبْدُ الْبَاسِط',en:'"+RDXL.get(f,'Sheikh Abdul Basit')+"',ur:'شیخ عبد الباسط'}]]};"
H3={'riwayat.html':'بِصَوْتِ مَن؟','riwayat-en.html':'Which reciter?','riwayat-ur.html':'کس قاری کی آواز؟','riwayat-fr.html':'Quel récitateur ?','riwayat-id.html':'Qari yang mana?'}
# fr وid تولّدهما adult_build من en، ونرقّعهما هنا بنفس الشيء حتى تُشغَّل
for f,lg in (('riwayat.html','ar'),('riwayat-en.html','en'),('riwayat-ur.html','ur'),('riwayat-fr.html','en'),('riwayat-id.html','en')):
    p=S+'/'+f;t=rd(p)
    if 'const RDX=' in t: continue
    t=sub(t,f"const RDR=RDS[RIW],RNM=RDR[2]['{lg}']",
      RDXF(f)+"const RDL=[RDS[RIW]].concat(RDX[RIW]||[]),RCK='khadim-mushaf-'+RIW+'~rc';let RCI=(()=>{try{const v=+localStorage.getItem(RCK);return v>0&&v<RDL.length?v:0}catch(e){return 0}})(),RDR=RDL[RCI],RNM=RDR[2]['"+lg+"']",f)
    # الصوت: base يتغير مع القارئ، والسورة التي يختلف عدّها عند القارئ الإضافي تُقرأ بالأول
    t=sub(t,"const base='https://cdn.mp3quran.net/audio/'+RDR[1]+'/',TM={};",
      "const CDN='https://cdn.mp3quran.net/audio/',TM={},FB={};let base=CDN+RDR[1]+'/';\nwindow.KMsetRc=i=>{if(i===RCI||!RDL[i])return;try{stop()}catch(e){}RCI=i;RDR=RDL[i];RNM=RDR[2]['"+lg+"'];base=CDN+RDR[1]+'/';for(const k in TM)delete TM[k];for(const k in FB)delete FB[k];try{localStorage.setItem(RCK,String(i))}catch(e){}};",f)
    t=sub(t,"const tim=s=>TM[s]||(TM[s]=(async()=>{const u=`https://mp3quran.net/api/v3/ayat_timing?surah=${s}&read=${RDR[0]}`;",
      "const tim=s=>TM[s]||(TM[s]=(async()=>{const R0=FB[s]?RDL[0]:RDR,u=`https://mp3quran.net/api/v3/ayat_timing?surah=${s}&read=${R0[0]}`;",f)
    t=sub(t,"if(!o[1])throw 0;if(RIW==='susi'",
      "if(!o[1])throw 0;if(RCI&&!FB[s]&&D.cnt[s-1]&&Object.keys(o).filter(k=>+k>0).length!==D.cnt[s-1]){FB[s]=1;delete TM[s];return tim(s)}if(RIW==='susi'",f)
    t=sub(t,"const src=s=>base+String(s).padStart(3,'0')+'.mp3'",
      "const src=s=>(FB[s]?CDN+RDL[0][1]+'/':base)+String(s).padStart(3,'0')+'.mp3'",f)
    t=sub(t,"let t;try{t=await tim(x[0])}catch(e){if(me===sn){A.pause();A.muted=false;toast(T.e)}return}if(me!==sn||!Q.length)return;",
      "let t;try{t=await tim(x[0])}catch(e){if(me===sn){A.pause();A.muted=false;toast(T.e)}return}if(me!==sn||!Q.length)return;if(A.getAttribute('src')!==src(x[0])){A.src=src(x[0]);A.play().catch(()=>{})}",f)
    # «الاستماع»: صف «بصوت من؟» حين يكون للرواية أكثر من قارئ
    i=t.index('function listen(){');a=t.index('<h3>',i)
    t=t[:a]+"${typeof RDL!=='undefined'&&RDL.length>1?`<h3>"+H3[f]+"</h3><div class=\"row\">${RDL.map((r,k)=>`<button class=\"b\" data-rcx=\"${k}\" aria-pressed=\"${k===RCI}\">${r[2]['"+lg+"']}</button>`).join('')}</div>`:''}"+t[a:]
    i=t.index('function listen(){');b=t.index("const S=$('sh');S.querySelectorAll('[data-h]')",i)
    t=t[:b]+"const S=$('sh');S.querySelectorAll('[data-rcx]').forEach(b=>b.onclick=()=>{window.KMsetRc&&KMsetRc(+b.dataset.rcx);draw()});S.querySelectorAll('[data-h]')"+t[b+len("const S=$('sh');S.querySelectorAll('[data-h]')"):]
    wr(p,t)
print('rc5: ok')
