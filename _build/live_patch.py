# -*- coding: utf-8 -*-
"""عدّاد الصلاة والمناسبات، والأذان للأطفال، وصفحة «ما الجديد»، والاقتراحات. يتشغّل بعد أي بناء: python3 live_patch.py <site>  (آمن لو اتكرر)
محتاج جنبه: live.js و news.json"""
import sys,os,shutil,re,json
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));rd=lambda f:open(S+'/'+f,encoding='utf-8',newline='').read()
def wr(f,t):open(S+'/'+f,'w',encoding='utf-8',newline='').write(t)
import hashlib;wr('tools/live.js',open(D+'/live.js',encoding='utf-8',newline='').read().replace('__SV__',hashlib.md5(open(D+'/seasons/season.js','rb').read()).hexdigest()[:8]));shutil.copy(D+'/news.json',S+'/tools/news.json')
V=re.sub(r'\D','',json.load(open(D+'/news.json',encoding='utf-8'))['v'])
TAG=f'<!--live0--><script defer src="tools/live.js?v={V}"></script><!--live1-->'
# أدوات المسلم: الفرنسية والإندونيسية، والأذان شغّال من نفسه بعد تحديد المدينة (ويتقفل من نفس المكان)
FR=dict(p="Heures de prière",q="Qibla",s="Tasbih",x="Fermer",n=["Fajr","Lever du soleil","Dhouhr","Asr","Maghrib","Icha"],nx="Prochaine prière",in_="dans",h="h",m="min",loc="Utiliser ma position",why="Nous avons besoin de votre position pour calculer les heures de prière et la direction de la qibla. Elle reste sur votre appareil et n’est envoyée à personne.",no="Position introuvable. Autorisez la localisation dans le navigateur, puis réessayez.",up="Mettre à jour la position",me="Méthode de calcul",as_="Asr",a1="Majorité",a2="Hanafite",rem="Lancer l’adhan à l’heure de la prière quand l’application est ouverte",vo="Voix de l’adhan",vn=["Alerte silencieuse","La Mecque","Médine","Muhammad Rifat","Abdul Basit"],fl="Complet",tk="Takbir seulement",try_="Écouter",sp="Arrêter l’adhan",wh="Quelles prières ?",az="Pour le couper, touchez « Arrêter l’adhan » ou éteignez l’écran avec le bouton latéral. Le Fajr a son propre adhan.",ax="L’adhan se lance quand l’application est ouverte à l’écran. Si elle est fermée, comptez sur le calendrier du téléphone ci-dessous.",ld="Chargement…",nn="Lecture impossible. Vérifiez la connexion, puis réessayez.",pl="Toucher pour écouter l’adhan",du="Invocation après l’adhan",cl="Fermer",cal="Ajouter 30 jours d’horaires à mon calendrier",cn="Le calendrier vous avertit même quand l’application est fermée. À refaire chaque mois.",nt="Horaires calculés et approximatifs. Suivez l’adhan de votre ville.",now="C’est l’heure de la prière :",qd="Direction de la qibla",qn="degrés depuis le nord, sens horaire",qs="Lancer la boussole",qt="Tenez le téléphone à plat et tournez jusqu’à ce que la flèche soit en haut.",qk="Vous êtes face à la qibla",qx="Cet appareil n’a pas de boussole. Repérez le nord, puis utilisez les degrés indiqués.",qw="Éloignez le téléphone des métaux et vérifiez avec une mosquée proche.",tap="Toucher pour compter",rs="Recommencer",tot="Aujourd’hui",fr="Libre",ap="Après la prière",src="Sahih Mouslim 597")
ID=dict(p="Waktu salat",q="Kiblat",s="Tasbih",x="Tutup",n=["Subuh","Terbit","Zuhur","Asar","Magrib","Isya"],nx="Salat berikutnya",in_="dalam",h="jam",m="mnt",loc="Gunakan lokasi saya",why="Kami memerlukan lokasimu untuk menghitung waktu salat dan arah kiblat. Lokasi tetap di perangkatmu dan tidak dikirim ke siapa pun.",no="Lokasi tidak ditemukan. Izinkan lokasi di peramban, lalu coba lagi.",up="Perbarui lokasi",me="Metode perhitungan",as_="Asar",a1="Jumhur",a2="Hanafi",rem="Kumandangkan azan saat waktunya tiba selama aplikasi terbuka",vo="Suara azan",vn=["Pemberitahuan tanpa suara","Makkah","Madinah","Muhammad Rifat","Abdul Basit"],fl="Lengkap",tk="Takbir saja",try_="Dengarkan",sp="Hentikan azan",wh="Salat yang mana?",az="Untuk menghentikannya, ketuk “Hentikan azan” atau matikan layar dengan tombol samping. Subuh memiliki azan tersendiri.",ax="Azan berbunyi saat aplikasi terbuka di layar. Jika tertutup, andalkan kalender ponsel di bawah.",ld="Memuat…",nn="Suara tidak dapat diputar. Periksa internet, lalu coba lagi.",pl="Ketuk untuk mendengar azan",du="Doa setelah azan",cl="Tutup",cal="Tambahkan waktu salat 30 hari ke kalender",cn="Kalender mengingatkanmu walau aplikasi tertutup. Tambahkan lagi setiap bulan.",nt="Waktu dihitung dan bersifat perkiraan. Ikutilah azan di kotamu.",now="Kini waktunya salat",qd="Arah kiblat",qn="derajat dari utara, searah jarum jam",qs="Nyalakan kompas",qt="Pegang ponsel mendatar dan berputarlah sampai panah mengarah ke atas.",qk="Kamu sudah menghadap kiblat",qx="Perangkat ini tidak memiliki kompas. Cari arah utara, lalu gunakan derajat yang tertulis.",qw="Jauhkan dari logam dan pastikan dengan masjid terdekat.",tap="Ketuk untuk menghitung",rs="Mulai lagi",tot="Hari ini",fr="Bebas",ap="Setelah salat",src="Sahih Muslim 597")
t=rd('tools/tools.js')
if '/*lv*/' not in t:
    def r(a,b):
        global t
        assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
    dn=re.search(r'done:("لا إله[^"]+")',t).group(1)
    J=lambda d:'{'+','.join(f"{chr(97)+chr(115) if k=='as_' else k}:{json.dumps(v,ensure_ascii=False)}" for k,v in d.items())+f',done:{dn}}}'
    r('src:"صحیح مسلم 597"}}[nt]||{}','src:"صحیح مسلم 597"},fr:'+J(FR)+',id:'+J(ID)+'}[nt]||{}')
    r('<select id="tlm">${te.map((i,l)=>`<option value="${l}"${l===(n.m??ee)?" selected":""}>${i[1][nt]}','<select id="tlm">${te.map((i,l)=>`<option value="${l}"${l===(n.m??ee)?" selected":""}>${i[1][nt]||i[1].en}')
    r('N=t=>nt==="en"?String(t)','N=t=>!et&&!E?String(t)')
    r('E?"ur-PK-u-nu-latn":"en-GB"','E?"ur-PK-u-nu-latn":({fr:"fr-FR",id:"id-ID"}[nt]||"en-GB")')
    r('G=t=>N(t.toLocaleTimeString("en-US"','G=t=>nt==="fr"||nt==="id"?t.toLocaleTimeString("fr-FR",{hour:"2-digit",minute:"2-digit"}):N(t.toLocaleTimeString("en-US"')
    r('S=()=>{try{return JSON.parse(localStorage.getItem(ne)||"{}")||{}}catch{return{}}}','S=()=>{try{let s=JSON.parse(localStorage.getItem(ne)||"{}")||{};return s.la!=null&&s.r===void 0?{...s,r:!0}:s}catch{return{}}}/*lv*/')
    r('/Singapore|Kuala|Jakarta/','/Singapore|Kuala|Jakarta|Makassar|Jayapura|Pontianak|Brunei/')
    wr('tools/tools.js',t)
t=rd('tools/tools.js')
if '/*rm*/' not in t:      # رمضان: العشاء في تقويم أم القرى بعد المغرب بساعتين، ومواقيت أي يوم للإمساكية
    for a,b in(("let n=xt[te[e.m??ee][0]]();","let n=xt[te[e.m??ee][0]]();/*rm*/try{if(te[e.m??ee][0]===\"UmmAlQura\"&&new Intl.DateTimeFormat(\"en-u-ca-islamic-umalqura-nu-latn\",{month:\"numeric\"}).formatToParts(t).find(i=>i.type===\"month\").value===\"9\")n.ishaInterval=120}catch{}"),("window.khTools={p:ge,","window.khTools={d:t=>jt(ft(t)),names:u.n,p:ge,")):
        assert t.count(a)==1,a;t=t.replace(a,b)
    wr('tools/tools.js',t)
x=rd('index.html');i=x.index('.tlo{position');j=x.index('.dvp{margin');css=x[i:j]
wr('tools/tools.css',':root{--card:var(--paper)}\n'+css)
NW=json.load(open(D+'/news.json',encoding='utf-8'))['bell']
for f in ('index.html','en.html','ur.html','fr.html','id.html','kids.html'):
    if not os.path.exists(S+'/'+f): continue
    x=rd(f);x=re.sub('<!--live0-->.*?<!--live1-->','',x,flags=re.S)
    x=x.replace("L.unshift({id:'pr'","L.push({id:'pr'")      # أخبار الشيخ والأكاديمية أولًا دائمًا
    if 'const NEWS=[' in x:
        x=re.sub(r"/\*wk\*/.*?/\*wk1\*/",'',x,flags=re.S)
        x=x.replace('const NEWS=[','const NEWS=[/*wk*/'+json.dumps(NW,ensure_ascii=False)+',/*wk1*/',1)
        # التذكير يعمل من نفسه لمن حدد مدينته ولم يقفله
        x=x.replace("if(g.r&&g.la!=null)addEventListener('load'","if(g.r!==false&&g.la!=null)addEventListener('load'")
    k=x.rindex('</body>');wr(f,x[:k]+TAG+x[k:]);print('ok',f)
# أول زيارة: لغة الموبايل نفسها. ومن اختار لغة أو فتح البرنامج قبل ذلك لا يتغير عليه شيء
x=rd('index.html');a="v=localStorage.getItem(K),g='khadim-lang-go';"
if '/*auto*/' not in x:
    assert x.count(a)==1
    x=x.replace(a,"g='khadim-lang-go';let v=localStorage.getItem(K);/*auto*/if(!v&&!navigator.webdriver&&!/bot|crawl|spider/i.test(navigator.userAgent)&&!Object.keys(localStorage).some(k=>/^(khadim|baqara)/.test(k)&&k!=='khadim-theme-v2')){const N=(navigator.languages||[navigator.language]).map(l=>String(l).slice(0,2).toLowerCase());v=N.includes('ar')?'ar':N.find(l=>P[l])||'en';localStorage.setItem(K,v);const F=N.map(l=>l==='in'||l==='ms'?'id':l).find(l=>['ar','en','ur','fr','id'].includes(l));if(v!=='ar'&&(F==='fr'||F==='id'))localStorage.setItem('khadim-lang-kids',F)}");wr('index.html',x)
for f in os.listdir(S):
    if f.startswith(('mushaf','riwayat')) and f.endswith('.html'):
        x=rd(f);y=x.replace("if(g.r&&g.la!=null)addEventListener('load'","if(g.r!==false&&g.la!=null)addEventListener('load'")
        if y!=x: wr(f,y);print('adhan',f)
