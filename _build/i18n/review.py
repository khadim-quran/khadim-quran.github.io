# ملف إكسل لكل لغة (فرنسي، إندونيسي) لمن يراجع الترجمة:  python3 _build/i18n/review.py . <مجلد خارج الموقع>
import json,re,sys,os,html
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
S,O=sys.argv[1:3];D=S+'/_build/i18n/';J=lambda f:json.load(open(D+f,encoding='utf-8'))
def data(f):
    return json.loads(re.search(r'<script id="data"[^>]*>(.*?)</script>',open(S+'/'+f,encoding='utf-8').read(),re.S)[1])
AR=re.compile('[\u0621-\u064a]');LT=re.compile('[A-Za-zÀ-ÿ]{2}')
SKIP={'id','ref','rb','loc','kd','u','sec','k','ids','w','c','s'}
def pairs(a,b,out,up=''):
    if isinstance(b,list):
        if isinstance(a,list) and len(a)==len(b):
            for x,y in zip(a,b):pairs(x,y,out,up)
        else:
            for y in b:pairs(None,y,out,up)
    elif isinstance(b,dict):
        for k in b:
            if k in SKIP or(k=='r' and up!='tb'):continue
            pairs(a.get(k) if isinstance(a,dict) else None,b[k],out,k)
    elif isinstance(b,str) and LT.search(b):out.append((a if isinstance(a,str) else '',b))
TX={0:dict(f='fr',n='Francais',src='Texte arabe',en='Texte anglais',tr='Traduction française',cx='Correction proposée',nt='Remarque',ok='État',v=['Correct','À corriger'],pl='Où',
 tabs=['Lire d’abord','Hadiths et foi','Questions','Enfants','Textes de l’app'],
 how=['Relecture de la traduction française de « Khadim al-Quran »','https://khadim-quran.github.io/fr.html','',
 'Comment faire :','1. Commencez par la feuille « Hadiths et foi » : c’est la plus importante.','2. Lisez la colonne jaune « État » : choisissez « Correct » ou « À corriger ».','3. Si c’est à corriger, écrivez la phrase juste dans « Correction proposée ». La colonne « Remarque » est libre.','4. Ne modifiez pas les versets en arabe ni les signes ﴿ ﴾.','5. Il n’est pas nécessaire de tout relire : même une seule feuille est utile. Renvoyez ensuite le fichier. Les textes pour adultes emploient « vous », ceux de l’espace enfants « tu ».','','Exemple :','État : À corriger · Correction proposée : la phrase juste · Remarque : terme plus courant','',
 'Sources utilisées :','Sens des versets : Rachid Maach, sur QuranEnc.com','Tafsir : al-Moukhtasar, sur QuranEnc.com','Hadiths : HadeethEnc.com quand le hadith y existe en français ; sinon traduction à vérifier en priorité','Questions, leçons et textes de l’application : traduits de l’arabe et de l’anglais avec l’aide de l’IA, pas encore relus par un spécialiste']),
1:dict(f='id',n='Indonesia',src='Teks Arab',en='Teks Inggris',tr='Terjemahan Indonesia',cx='Usulan perbaikan',nt='Catatan',ok='Status',v=['Benar','Perlu diperbaiki'],pl='Tempat',
 tabs=['Baca dulu','Hadis dan akidah','Soal','Anak','Teks aplikasi'],
 how=['Pemeriksaan terjemahan Indonesia «Khadim al-Quran»','https://khadim-quran.github.io/id.html','',
 'Caranya:','1. Mulailah dari lembar «Hadis dan akidah»: ini yang paling penting.','2. Pada kolom kuning «Status» pilih «Benar» atau «Perlu diperbaiki».','3. Jika perlu diperbaiki, tulis kalimat yang benar di «Usulan perbaikan». Kolom «Catatan» bebas diisi.','4. Jangan mengubah ayat berbahasa Arab maupun tanda ﴿ ﴾.','5. Tidak harus memeriksa semuanya: satu lembar saja sudah bermanfaat. Lalu kirim kembali berkasnya.','','Contoh:','Status: Perlu diperbaiki · Usulan perbaikan: kalimat yang benar · Catatan: istilah yang lebih lazim','',
 'Sumber yang dipakai:','Makna ayat: Kementerian Agama Republik Indonesia, di QuranEnc.com','Tafsir: Al-Mukhtashar, di QuranEnc.com','Hadis: HadeethEnc.com bila hadisnya tersedia dalam bahasa Indonesia; selain itu mohon diperiksa lebih dulu','Soal, pelajaran, dan teks aplikasi: diterjemahkan dari bahasa Arab dan Inggris dengan bantuan AI, belum diperiksa ahli'])}
REL=re.compile(r'Bukhari|Sahih|Tirmidh|Dawud|ﷺ|Allah|Paradise|Hell|Prophet|Resurrection|angel|good deed|pray|fast|Ramadan|wudu|Messenger|Lord|sin\b',re.I)
def L(p):
    try:return json.load(open(S+'/tools/'+p,encoding='utf-8'))
    except Exception:return None
F=Font(name='Arial',size=11);B=Font(name='Arial',size=11,bold=True,color='FFFFFF');HF=PatternFill('solid',fgColor='6B2A33');Y=PatternFill('solid',fgColor='FFF6CC');T=Side(style='thin',color='DDD3C4');BD=Border(T,T,T,T)
def flat(x,o):
    if isinstance(x,str):o.append(x)
    elif isinstance(x,list):[flat(y,o) for y in x]
    elif isinstance(x,dict):[flat(y,o) for y in x.values()]
    return o
lab=lambda r:[y for y in flat(r,[])]
for k,t in TX.items():
    lg=t['f'];AD=J('adult.json');LE=J('lessons.json');DI=J('dict.json');rel=[];app=[];kid=[];seen=set()
    a,b,e=data('index.html'),data(lg+'.html'),data('en.html')
    # بطاقات الأحاديث: العربي بجانب الترجمة
    for m in re.finditer(r'"k": "h", "x": "([^"]+)", "r": "([^"]*)", "tr": "([^"]+)"',open(f'{S}/{lg}.html',encoding='utf-8').read()):
        if LT.search(m[3]):rel.append((m[2],m[1],'',m[3]))
    R=[L(f'ramadan-{x}.json') for x in('ar','en',lg)]
    if all(R):
        # أحكام رمضان وأحاديثه: العربي بجانب الترجمة حيث يتطابق الترتيب
        def tri(a,e,z):
            if isinstance(z,dict):
                for q in z:tri(a.get(q) if isinstance(a,dict) else None,e.get(q) if isinstance(e,dict) else None,z[q])
            elif isinstance(z,list):
                sa=isinstance(a,list) and len(a)==len(z);se=isinstance(e,list) and len(e)==len(z)
                for i,q in enumerate(z):tri(a[i] if sa else None,e[i] if se else None,q)
            elif isinstance(z,str) and len(z)>6 and LT.search(z) and not re.match(r'(Sahih|Jami|Sunan|Musnad|Al-Fiqh)',z):rel.append(('Ramadan',a if isinstance(a,str) else '',e if isinstance(e,str) else '',z))
        tri(*R)
    for x,v in AD.items():
        if not isinstance(v,list):continue
        (rel if REL.search(x) and len(x)>25 else app).append(('',"",x,v[k]))
    for x,v in LE.items():(rel if REL.search(x) and len(x)>25 else kid).append((['Enfants','Anak'][k],'',x,v[k]))
    for x,v in DI.items():
        if isinstance(v,list) and len(v)>k and isinstance(v[k],str):(rel if REL.search(x) and len(x)>40 else kid).append((['Enfants','Anak'][k],'',x,v[k]))
    qs=[]
    for z in('q','ai'):
        qa,qb,qe=[(d['q'] if z=='q' else d['ai']['q']) for d in(a,b,e)];ia={q['id']:q for q in qa};ie={q['id']:q for q in qe}
        for q in qb:
            o=[];pairs(ia.get(q['id']),q,o);oe=[];pairs(None,ie[q['id']],oe)
            for i,(x,y) in enumerate(o):
                if y in seen or len(y)<4:continue
                seen.add(y);qs.append((q.get('loc',''),x,oe[i][1] if len(oe)==len(o) else '',y))
    W=Workbook();w=W.active;w.title=t['tabs'][0];w.column_dimensions['A'].width=95
    for i,x in enumerate(t['how'],1):
        c=w.cell(i,1,x);c.font=Font(name='Arial',size=15 if i==1 else 12,bold=i in(1,4,11,14));c.alignment=Alignment(wrap_text=True,vertical='top')
    w['A2'].hyperlink=t['how'][1]
    for n,rows in zip(t['tabs'][1:],(rel,qs,kid,app)):
        w=W.create_sheet(n);w.append([t['pl'],t['src'],t['en'],t['tr'],t['ok'],t['cx'],t['nt']]);u=set()
        for r in rows:
            r=[re.sub(r'\s+$','',html.unescape(str(x))) for x in r]
            if (r[2],r[3]) in u or not r[3] or r[2]==r[3]:continue
            u.add((r[2],r[3]));w.append([("'"+x if x[:1] in '=+-@' and len(x)>1 else x) for x in r])
        for i,z in enumerate((20,44,44,54,16,44,28)):w.column_dimensions['ABCDEFG'[i]].width=z
        if not any(r[1] for r in rows):w.column_dimensions['B'].hidden=True
        for row in w.iter_rows(min_row=1):
            for c in row:
                h=c.row==1;c.font=B if h else F;c.border=BD;c.fill=HF if h else Y if c.column>4 else PatternFill();ar=isinstance(c.value,str) and c.column==2 and AR.search(c.value)
                c.alignment=Alignment(wrap_text=True,vertical='top',horizontal='right' if ar else None,readingOrder=2 if ar else 0)
        v=DataValidation(type='list',formula1='"'+','.join(t['v'])+'"',allow_blank=True);w.add_data_validation(v);v.add(f'E2:E{w.max_row}')
        w.freeze_panes='E2';w.auto_filter.ref=w.dimensions;print(lg,n,w.max_row-1)
    os.makedirs(O,exist_ok=True);W.save(f"{O}/Khadim al-Quran - {t['n']}.xlsx")
