# -*- coding: utf-8 -*-
"""مسمى الشيخ (نص الشيخ نفسه، 30 ديسمبر 2026): لقب «فضيلة الشيخ» مرفوع من البرنامج كله، ومكانه تحت الاسم سطران بنصهما (L في home2_patch.py وهنا).
داخل الجمل يبقى «الشيخ» وحدها. يعمل على الصفحات الأصلية (عربي، إنجليزي، أردو) قبل adult_build:  python3 _build/title/title_patch.py <site>   (آمن لو اتكرر)"""
import sys,re,os
S=sys.argv[1]
AR=('مُدَرِّسُ الْقِرَاءَاتِ وَعُلُومِهَا بِالْأَزْهَرِ الشَّرِيف','وَمُقْرِئُ الْقِرَاءَاتِ الْعَشْرِ مِنْ طَرِيقَيِ الشَّاطِبِيَّةِ وَالدُّرَّةِ وَطَيِّبَةِ النَّشْر')
EN=('Teacher of the Qira’at and their sciences at al-Azhar al-Sharif','and master reciter of the ten Qira’at by the ways of al-Shatibiyyah and al-Durrah, and of Tayyibat al-Nashr')
UR=('ازہر شریف میں قراءات اور علومِ قراءات کے مدرس','اور شاطبیہ و درّہ اور طیبۃ النشر کے طریق سے قراءاتِ عشرہ کے مقرئ')
two=lambda L:f'</b><small class="shl2">{L[0]}<br>{L[1]}</small><b>'
def sweep(t):
    t=re.sub(r"(sciN:'(?:فضيلة )?(?:الشيخ )?مصطفى فتحي صقر)'",lambda m:"sciN:'مُصْطَفَى فَتْحِي صَقْر"+two(AR)+"'",t)
    t=t.replace("sciN:'Sheikh Mustafa Fathi Saqr'","sciN:'Sheikh Mustafa Fathi Saqr"+two(EN)+"'")
    t=re.sub(r"sciN:'(?:فضیلۃ )?(?:الشیخ )?مصطفیٰ فتحی صقر'",lambda m:"sciN:'مصطفیٰ فتحی صقر"+two(UR)+"'",t)
    return t.replace('لفضيلة الشيخ','للشيخ').replace('فضيلة الشيخ','الشيخ').replace('فضیلۃ الشیخ ','')
if __name__=='__main__':
    n=0
    for f in ['index','en','ur','kids','mushaf','mushaf-en','mushaf-ur','riwayat','riwayat-en','riwayat-ur']:
        p=f'{S}/{f}.html'
        if not os.path.exists(p):continue
        t=open(p,encoding='utf-8',newline='').read();u=sweep(t)
        if 'id="shl2css"' not in u:
            k=u.index('</head>');u=u[:k]+'<style id="shl2css">.shl2{display:block;margin:2px 0 4px;font-size:.92em;font-weight:400;line-height:1.7}</style>'+u[k:]
        if u!=t:open(p,'w',encoding='utf-8',newline='').write(u);n+=1
        assert 'فضيلة الشيخ' not in u and 'فضیلۃ الشیخ' not in u,f
    print('title ok',n)
