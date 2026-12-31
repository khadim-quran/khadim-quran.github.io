# -*- coding: utf-8 -*-
"""صور المعاينة في s/img (1200×630) وأسماء الألعاب في games.json. يُشغّل يدويًا عند إضافة كتاب أو لعبة، والموقع مفتوح على المنفذ 8200:
python3 _build/share/og.py .   (يحتاج playwright)"""
import sys,json,os,html
from playwright.sync_api import sync_playwright
S=os.path.abspath(sys.argv[1]);D=os.path.dirname(os.path.abspath(__file__));H='http://localhost:8200/';E=html.escape
CSS='''@font-face{font-family:M;src:url(/fonts/messiri-ar-700.woff2);unicode-range:U+0600-06FF,U+FB50-FEFF}@font-face{font-family:M;src:url(/fonts/messiri-la-700.woff2);unicode-range:U+0000-024F,U+2000-206F}@font-face{font-family:N;src:url(/fonts/nastaliq-urdu.woff2)}
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;display:flex;flex-direction:column;background:#fffaf0;border:12px solid #6b1a2c;font-family:M,system-ui;color:#6b1a2c;overflow:hidden}main{flex:1;display:flex;align-items:center;gap:48px;padding:26px 54px;min-height:0;outline:3px solid #d3b272;outline-offset:-10px}
.i{flex:none;height:430px;display:grid;place-items:center}.i img{max-height:430px;max-width:330px;border-radius:8px;box-shadow:0 14px 34px #0004}.i.g{width:380px}.i.g svg,.i.g img{width:360px;height:360px;box-shadow:none;object-fit:contain}.x{flex:1;min-width:0}.k{font-size:32px;color:#8a6420}h1{font-size:62px;line-height:1.45;margin:6px 0}p{font-size:34px;line-height:1.6;color:#6d5a4c}[lang=ur] h1,[lang=ur] p,[lang=ur] .k,[lang=ur] footer b{font-family:N;line-height:2}
footer{height:118px;background:#6b1a2c;color:#fdf1d3;display:flex;align-items:center;gap:22px;padding:0 44px}footer img{width:88px}footer b{font-size:42px}footer span{margin-inline-start:auto;font-size:30px;background:#fdf1d3;color:#6b1a2c;border-radius:40px;padding:10px 30px}'''
NM={'ar':'خادم القرآن الكريم','en':'Khadim al-Quran','ur':'خادم القرآن الکریم','fr':'Khadim al-Quran','id':'Khadim al-Quran'}
SC={'ar':('المكتبة','قسم الأسئلة','ألعاب القرآن','صاحبك يدعوك إلى اللعب','سؤال لك من القرآن','أجب، واعرف الصواب وسببه'),'en':('Library','Questions','Quran games','Your friend invites you to play','A question for you from the Quran','Answer it, and see what is right and why'),'ur':('کتب خانہ','سوالات','قرآنی کھیل','آپ کا دوست آپ کو کھیلنے کی دعوت دیتا ہے','آپ کے لیے قرآن سے ایک سوال','جواب دیں اور وجہ جانیں'),'fr':('Bibliothèque','Questions','Jeux du Coran','Votre ami vous invite à jouer','Une question sur le Coran pour vous','Répondez, puis découvrez pourquoi'),'id':('Perpustakaan','Soal','Permainan Al-Quran','Temanmu mengajakmu bermain','Satu soal Al-Quran untukmu','Jawab, lalu lihat alasannya')}
CV={'ithaf-albariyyah':'ithaf','wazn-fala':'wazn','nepali-quran':'nepali'}
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':1200,'height':630},service_workers='block');g=c.new_page();os.makedirs(S+'/s/img',exist_ok=True)
    def shot(n,lg,pic,cls,k,t,x,sec):
        g.goto(H+'404x');g.set_content(f'<html lang="{lg}" dir="{"rtl" if lg in("ar","ur") else "ltr"}"><base href="{H}"><style>{CSS}</style><body><main>{f"""<div class="i {cls}">{pic}</div>""" if pic else ""}<div class="x"><div class="k">{E(k)}</div><h1>{E(t)}</h1><p>{E(x)}</p></div></main><footer><img src="seal-m.webp"><b>{NM[lg]}</b><span>{E(sec)}</span></footer>');g.evaluate("Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0))])");g.evaluate("(()=>{const h=document.querySelector('h1');let z=62;while((h.offsetHeight>290||h.scrollWidth>h.clientWidth)&&z>30)h.style.fontSize=(z-=2)+'px'})()");g.wait_for_timeout(60);g.screenshot(path=f'{S}/s/img/{n}.jpg',type='jpeg',quality=82)
    q=json.load(open(S+'/books/list.json'))
    if len(sys.argv)>2:q={k:q[k] for k in sys.argv[2:]}   # كتب بعينها وحدها: og.py . mushaf-1421
    for i,m in q.items():
        f=f'books/covers/{CV.get(i,i)}.webp';shot('b-'+i,'ar',f'<img src="{f}">' if os.path.exists(f'{S}/{f}') else '','','المصحف' if m['s']=='ms' else 'من المكتبة',m['t']['ar'],m.get('a',{}).get('ar',''),'المصحف' if m['s']=='ms' else SC['ar'][0])
    if len(sys.argv)>2:sys.exit()
    shot('b-istifham','ar','<img src="books/covers/istifham.webp">','','درس تفاعلي','باب الاستفهام المكرر','الشيخ مصطفى فتحي صقر',SC['ar'][0])
    for l in SC:shot('q-'+l,l,'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#6b1a2c" stroke="#d3b272" stroke-width="3"/><path d="M37 39c0-8 6-13 13.500-13S64 31 64 38c0 9-13 10-13 20" fill="none" stroke="#fdf1d3" stroke-width="7" stroke-linecap="round"/><circle cx="51" cy="72" r="4.500" fill="#f3cf7a"/></svg>','g',SC[l][1],SC[l][4],SC[l][5],SC[l][1])
    G={}
    for l in SC:
        k=b.new_context(viewport={'width':412,'height':850},service_workers='block',storage_state=os.environ.get('KH_STATE') or None).new_page();k.goto(H+f'kids.html?lg={l}&go=games');k.wait_for_timeout(4000)
        L=k.evaluate("""[...document.querySelectorAll('[data-arc],.gg [data-g]')].map(b=>{const e=b.querySelector('svg,img'),s=e.tagName==='IMG'?`<img src="${e.getAttribute('src')}">`:e.outerHTML;return[(b.dataset.arc||'x'+b.dataset.g),b.querySelector('b').innerText.trim(),(b.querySelector('small')||{innerText:''}).innerText.trim(),s]})""")
        assert len(L)>10,(l,len(L));G[l]={x[0]:[x[1],x[2]] for x in L}
        for i,t,x,s in L:shot(f'g-{i}-{l}',l,s,'g',SC[l][3],t,x,SC[l][2])
        k.context.close()
    json.dump(G,open(D+'/games.json','w'),ensure_ascii=False,indent=0);print({l:len(v) for l,v in G.items()})
