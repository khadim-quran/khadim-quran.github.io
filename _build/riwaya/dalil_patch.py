# -*- coding: utf-8 -*-
"""زر «الدليل» تحت كل أصل في بطاقة أصول ورش: أبيات الشاطبية بأرقامها من dalil.txt.
python3 _build/riwaya/dalil_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,os,re,json
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));L=[]
for l in open(D+'/dalil.txt',encoding='utf-8'):
    l=l.strip()
    if l.startswith('='): L.append([])
    m=re.match(r'(\d+) (.*) \.\.\. (.*)$',l)
    if m: L[-1].append([int(m[1]),m[2],m[3]])
assert len(L)==13 and all(L)
T={'riwayat.html':('الدَّلِيل','الشَّاطِبِيَّة','الْأَبْيَاتُ وَأَرْقَامُهَا مِنْ مَتْنِ الشَّاطِبِيَّةِ بِتَحْقِيقِ الشَّيْخِ مُحَمَّد تَمِيم الزُّعْبِيّ.'),
'riwayat-en.html':('The proof','Al-Shatibiyyah','The verses and their numbers are from the text of al-Shatibiyyah edited by Sheikh Muhammad Tamim al-Zu‘bi.'),
'riwayat-ur.html':('دلیل','شاطبیہ','اشعار اور ان کے نمبر متنِ شاطبیہ، تحقیق شیخ محمد تمیم زعبی سے ہیں۔')}
CSS='''<style id="kdlcss">.kus button+.kdb,.kdb{margin-inline-start:6px}.kus p+.kdb{margin-inline-start:0}.kdb[aria-expanded=true]{background:#6a2a33!important;color:#fdf1d3!important;border-color:#6a2a33!important}
.kdl{margin:8px 0 4px;direction:rtl}.kdl[hidden]{display:none}.kdl b{display:block;text-align:center;font-size:15.5px;color:var(--mut)}
.kdl div{display:flex;flex-wrap:wrap;justify-content:center;column-gap:10px;margin:0 0 7px;padding:6px 8px;border-block:1.5px solid #c9a24a;background:#c9a24a1c;font:700 21px/1.95 "Traditional Arabic","Sch",serif;text-align:center}
.kdl s{text-decoration:none;font-weight:400;color:var(--mut);font-size:16px}.kdl i{font-style:normal;color:var(--Ki,#c62828)}</style>'''
esc=lambda s:json.dumps(s,ensure_ascii=False)
for f,(b,n,src) in T.items():
    p=S+'/'+f;t=open(p,encoding='utf-8',newline='').read()
    t=re.sub(r'/\*dl0\*/.*?/\*dl1\*/\n?','',t,flags=re.S);t=re.sub('<style id="kdlcss">.*?</style>','',t,flags=re.S)
    def r(a,z):
        global t
        if z in t: return
        assert t.count(a)==1,(f,t.count(a),a);t=t.replace(a,z)
    js='/*dl0*/const KDL=RIW===\'warsh\'?%s:[],KDT=%s;const kdl=i=>{const L=KDL[i];if(!L)return\'\';const h=s=>s.replace(/\\[(.*?)\\]/g,\'<i>$1</i>\');return `<button class="kdb" aria-expanded="false" onclick="event.stopPropagation();const d=this.nextElementSibling;d.hidden=!d.hidden;this.setAttribute(\'aria-expanded\',!d.hidden)">${KDT[0]}</button><div class="kdl" hidden lang="ar" dir="rtl"><b>${KDT[1]}</b>${L.map(v=>`<div><span><s>(${v[0]})</s> ${h(v[1])}</span><span aria-hidden="true">∴</span><span>${h(v[2])}</span></div>`).join(\'\')}</div>`};/*dl1*/\n'%(esc(L),'['+','.join(map(esc,(b,n,src)))+']')
    k=t.index('const usul=()=>{');t=t[:k]+js+t[k:]
    r("${L.map(([c,t,x])=>`<div class=\"kus\"","${L.map(([c,t,x],i)=>`<div class=\"kus\"")
    r("<button data-us=\"${c}\">${X.se}</button>`:''}</div>`","<button data-us=\"${c}\">${X.se}</button>`:''}${US.length?kdl(i):''}</div>`")
    r('<p class="sm">${X.rv} ${T.rn}</p>','<p class="sm">${X.rv} ${T.rn}${KDL.length?\' \'+KDT[2]:\'\'}</p>')
    k=t.index('</head>');t=t[:k]+CSS+t[k:]
    open(p,'w',encoding='utf-8',newline='').write(t);print('dalil ok',f)
