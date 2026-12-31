# المصحف يفتح نظيفًا، وألوان الشيخ على الحرف نفسه، والمد، والوجه الثاني، وبطاقة الراوي، وأصول الصفحة
# python3 riwaya_patch.py <مجلد الموقع>   (بعد أي بناء. وبيانات الحبر من prep.py)
import re,sys,json,os
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
L=dict(f='f000f0',h='f000f0',y='f000f0',w='f000f0',s='ff6500',i='ee0000',g='0000ff',r='00a81c',l='3365ff',b='00b4e6',e='86a800',m='7a3cff')
N=dict(f='ff6cff',h='ff6cff',y='ff6cff',w='ff6cff',s='ff9040',i='ff5a50',g='86a0ff',r='3fe06a',l='6fa8ff',b='3fd8ff',e='bfe03a',m='b79aff')
v=lambda d:''.join(f'--K{k}:#{c};' for k,c in d.items())
CSS=''':root{%s}:root[data-p=night]{%s}
.kin path,.kin circle{fill:currentColor!important;stroke:currentColor!important;stroke-width:9}.mb1 .kin path{stroke-width:24}.mb2 .kin path{stroke-width:40}.kin{z-index:2!important}
.kfo .lines .prn:not(.kin){opacity:.26}.kfo .lines:not(.pr) .ln{opacity:.55}
.kwm{position:absolute;left:-4.2%%;top:50%%;transform:translate(-50%%,-50%%);width:22px;height:22px;padding:0;border-radius:50%%;border:1.6px solid var(--gold);background:var(--pg);color:var(--wine);font:700 13px/1 system-ui;z-index:6;display:grid;place-items:center}.kwm::after{content:"";position:absolute;inset:-11px}.kwm.on{background:#e00;border-color:#e00;color:#fff}[data-p=night] .kwm:not(.on){color:var(--gold)}.lines:not(.pr)>.ln{position:relative}
.khl [data-tool=x]{display:none!important}.ly.kl i{background:var(--C)!important;width:22px!important;height:22px!important;border-radius:50%%!important;border:0!important}.kl span{font-size:18px}
#kfb{position:fixed;inset-inline:10px;bottom:calc(96px + env(safe-area-inset-bottom));margin:auto;max-width:430px;z-index:30;display:flex;align-items:center;gap:9px;padding:8px 14px;border-radius:26px;background:var(--pg);border:1.5px solid var(--gold);box-shadow:0 5px 18px #0004;font-size:17px}#kfb[hidden]{display:none}#kfb i{flex:none;width:16px;height:16px;border-radius:50%%}#kfb b{flex:1;font-weight:600;line-height:1.3}#kfb span{color:var(--mut)}#kfb button{min-height:40px;min-width:40px;padding:0 13px;border-radius:20px;border:1.2px solid var(--ln);background:none;color:inherit;font:inherit}
.kpg{display:flex;flex-wrap:wrap;gap:7px;justify-content:center;margin:6px 0 12px}.kpg button{display:flex;align-items:center;gap:7px;min-height:42px;padding:3px 13px;border-radius:22px;border:1.4px solid var(--ln);background:var(--pg);color:inherit;font:inherit;font-size:16.5px}.kpg i{width:14px;height:14px;border-radius:50%%;background:var(--C)}.kpg [aria-pressed=true]{border:2.4px solid var(--C)}
.kus{margin:0 0 9px;padding:8px 14px;border:1.2px solid var(--ln);border-inline-start:6px solid var(--C,var(--gold));border-radius:14px;background:var(--pg)}.kus h3{margin:0;font-size:18.5px}.kus p{margin:2px 0;font-size:17px;line-height:1.85}.kus button{min-height:38px;padding:2px 14px;border-radius:19px;border:1.2px solid var(--ln);background:none;color:inherit;font:inherit;font-size:15.5px}
.k2,.kw .k1,.kw .qa{direction:rtl;unicode-bidi:isolate}.k2{display:inline-block}
body:has(#sh.on .kus) #to{display:none!important}
.kmd{margin:0 0 10px;padding:10px 14px;border-radius:14px;border:2px solid var(--Km);background:var(--pg)}.kmd p{display:flex;align-items:center;gap:10px;margin:5px 0;flex-wrap:wrap}.kmd span{min-width:92px;font-size:17px}.kmd u{display:flex;gap:4px;text-decoration:none}.kmd i{width:19px;height:9px;border-radius:5px;background:var(--Km)}.kmd em{font-style:normal;color:var(--mut);font-size:15.5px}'''%(v(L),v(N))
A=lambda t:t.replace('آ','ا\u0653').replace('\u0621\u0627\u0653','\u0621\u0627\u0653')
# أصول ورش من طريق الشاطبية: مسودة تُراجع. الأمثلة تُقابل بنص المجمع
US=[
['m',['الْمَدُّ الْمُتَّصِلُ وَالْمُنْفَصِل','Muttasil and munfasil madd','مدِ متصل اور منفصل'],['الإشباع ست حركات في المدين وجهًا واحدًا، نحو ﴿اَ۬لسَّمَآءِ﴾ و﴿بِمَآ أُنزِلَ﴾.','Six counts in both, one way only, as in ﴿اَ۬لسَّمَآءِ﴾ and ﴿بِمَآ أُنزِلَ﴾.','دونوں مدوں میں چھ حرکات، صرف ایک وجہ، جیسے ﴿اَ۬لسَّمَآءِ﴾ اور ﴿بِمَآ أُنزِلَ﴾۔']],
['b',['مَدُّ الْبَدَل','Madd al-badal','مدِ بدل'],['ثلاثة أوجه: القصر حركتان، والتوسط أربع، والإشباع ست، نحو ﴿ءَامَنُواْ﴾. ويُستثنى من ذلك كلمات معدودة.','Three ways: 2, 4 or 6 counts, as in ﴿ءَامَنُواْ﴾, with a few excepted words.','تین وجہیں: 2، 4 یا 6 حرکات، جیسے ﴿ءَامَنُواْ﴾، چند الفاظ مستثنیٰ ہیں۔']],
['e',['مَدُّ اللِّينِ الْمَهْمُوز','Leen before hamzah','لینِ مہموز'],['وجهان: التوسط أربع حركات، والإشباع ست، نحو ﴿شَےْءٖ﴾ و﴿سَوْءٖ﴾.','Two ways: 4 or 6 counts, as in ﴿شَےْءٖ﴾ and ﴿سَوْءٖ﴾.','دو وجہیں: 4 یا 6 حرکات، جیسے ﴿شَےْءٖ﴾ اور ﴿سَوْءٖ﴾۔']],
['h',['النَّقْل','Naql','نَقْل'],['تُنقل حركة همزة القطع إلى الساكن الصحيح قبلها إذا كان آخر الكلمة، وتُحذف الهمزة، نحو ﴿مَنَ اٰمَنَ﴾، ومنه لام التعريف نحو ﴿اُ۬لَارْضَ﴾.','The vowel of a hamzah moves to the sakin consonant ending the word before it, and the hamzah drops, as in ﴿مَنَ اٰمَنَ﴾. The definite lam is included, as in ﴿اُ۬لَارْضَ﴾.','ہمزہ قطع کی حرکت پچھلے کلمے کے آخری ساکن حرف کو دی جاتی ہے اور ہمزہ حذف ہو جاتا ہے، جیسے ﴿مَنَ اٰمَنَ﴾، اور لامِ تعریف بھی اسی میں ہے جیسے ﴿اُ۬لَارْضَ﴾۔']],
['h',['الْهَمْزُ الْمُفْرَد','Single hamzah','ہمزہ مفردہ'],['تُبدل الهمزة الساكنة حرف مد إذا كانت فاءً للكلمة، نحو ﴿يُومِنُونَ﴾، إلا باب الإيواء.','A sakin hamzah that is the first root letter changes to a madd letter, as in ﴿يُومِنُونَ﴾, except words from iwaʾ.','ساکن ہمزہ جو کلمے کا پہلا اصلی حرف ہو حرفِ مد سے بدلتا ہے، جیسے ﴿يُومِنُونَ﴾، سوائے بابِ ایواء کے۔']],
['h',['الْهَمْزَتَان','Two hamzahs','دو ہمزے'],['في كلمة: تُسهّل الثانية بلا إدخال، وفي المفتوحتين وجه ثانٍ وهو إبدالها ألفًا، نحو ﴿ءَآنذَرْتَهُمُۥٓ﴾. وفي كلمتين متفقتين في الحركة: تسهيل الثانية، أو إبدالها حرف مد.','In one word: the second is eased with no added alif, and when both have fathah it may also change to alif, as in ﴿ءَآنذَرْتَهُمُۥٓ﴾. In two words with the same vowel: ease the second, or change it to a madd letter.','ایک کلمے میں: دوسرے کی تسہیل بغیر ادخال، اور دونوں مفتوح ہوں تو الف سے ابدال بھی، جیسے ﴿ءَآنذَرْتَهُمُۥٓ﴾۔ دو کلموں میں ایک ہی حرکت ہو تو: دوسرے کی تسہیل، یا حرفِ مد سے ابدال۔']],
['s',['صِلَةُ مِيمِ الْجَمْع','Plural mim','میمِ جمع کا صلہ'],['تُضم الميم وتوصل بواو قبل همزة القطع، وتُمد ست حركات، نحو ﴿عَلَيْهِمُۥٓ ءَآنذَرْتَهُمُۥٓ﴾.','Before a hamzah the mim takes dammah joined to a waw, held for six counts, as in ﴿عَلَيْهِمُۥٓ ءَآنذَرْتَهُمُۥٓ﴾.','ہمزہ قطع سے پہلے میم پر ضمہ مع واو کا صلہ، چھ حرکات، جیسے ﴿عَلَيْهِمُۥٓ ءَآنذَرْتَهُمُۥٓ﴾۔']],
['r',['تَرْقِيقُ الرَّاءَات','Thin raʾ','راء کی ترقیق'],['تُرقّق الراء المفتوحة والمضمومة بعد ياء ساكنة أو كسرة لازمة، نحو ﴿خَيْرٞ﴾ و﴿سِرَاجاٗ﴾، على تفصيل واستثناء.','A raʾ with fathah or dammah is thin after a sakin yaʾ or an attached kasrah, as in ﴿خَيْرٞ﴾ and ﴿سِرَاجاٗ﴾, with some exceptions.','مفتوح اور مضموم راء ساکن یاء یا لازم کسرہ کے بعد باریک ہوتی ہے، جیسے ﴿خَيْرٞ﴾ اور ﴿سِرَاجاٗ﴾، کچھ تفصیل کے ساتھ۔']],
['l',['تَغْلِيظُ اللَّامَات','Heavy lam','لام کی تغلیظ'],['تُغلّظ اللام المفتوحة بعد الصاد أو الطاء أو الظاء، مفتوحة كانت أو ساكنة، نحو ﴿ظَلَمَ﴾.','A lam with fathah is heavy after ṣad, ṭaʾ or ẓaʾ that has fathah or sukun, as in ﴿ظَلَمَ﴾.','مفتوح لام، مفتوح یا ساکن صاد، طاء یا ظاء کے بعد پُر ہوتی ہے، جیسے ﴿ظَلَمَ﴾۔']],
['i',['التَّقْلِيل','Taqlil','تقلیل'],['ذوات الراء: التقليل وجهًا واحدًا، نحو ﴿بُشْر۪ىٰ﴾. وذوات الياء: الفتح والتقليل، نحو ﴿بِالْهُد۪ىٰ﴾. ورؤوس الآي في السور الإحدى عشرة: التقليل، وما كان فيه «ها» ففيه وجهان، والمعتمد هنا الفتح، نحو ﴿وَضُحَيٰهَا﴾.','After raʾ: taqlil only, as in ﴿بُشْر۪ىٰ﴾. Other words ending in alif from yaʾ: fath or taqlil, as in ﴿بِالْهُد۪ىٰ﴾. Ayah endings in the eleven surahs: taqlil, while those with “ha” have two ways and fath is adopted here, as in ﴿وَضُحَيٰهَا﴾.','ذوات الراء: صرف تقلیل، جیسے ﴿بُشْر۪ىٰ﴾۔ ذوات الیاء: فتح اور تقلیل، جیسے ﴿بِالْهُد۪ىٰ﴾۔ گیارہ سورتوں کے رؤوسِ آیات: تقلیل، اور جن میں «ها» ہو ان میں دو وجہیں، یہاں معتمد فتح ہے، جیسے ﴿وَضُحَيٰهَا﴾۔']],
['g',['الْإِدْغَام','Idgham','ادغام'],['تُدغم دال «قد» في الضاد والظاء، وتاء التأنيث في الظاء، نحو ﴿فَقَد ظَّلَمَ﴾.','The dal of “qad” merges into ḍad and ẓaʾ, and the feminine taʾ into ẓaʾ, as in ﴿فَقَد ظَّلَمَ﴾.','«قد» کی دال ضاد اور ظاء میں، اور تائے تانیث ظاء میں مدغم ہوتی ہے، جیسے ﴿فَقَد ظَّلَمَ﴾۔']],
['y',['يَاءَاتُ الْإِضَافَة','Yaʾ of idafah','یاءاتِ اضافت'],['تُفتح الياء قبل همزة القطع في أكثر المواضع، نحو ﴿إِنِّيَ أَعْلَمُ﴾، ويُستثنى منها مواضع معدودة.','The yaʾ takes fathah before a hamzah in most places, as in ﴿إِنِّيَ أَعْلَمُ﴾, with a few exceptions.','ہمزہ قطع سے پہلے اکثر مقامات پر یاء مفتوح ہوتی ہے، جیسے ﴿إِنِّيَ أَعْلَمُ﴾، چند مقامات مستثنیٰ ہیں۔']],
['',['بَيْنَ السُّورَتَيْن','Between two surahs','دو سورتوں کے درمیان'],['ثلاثة أوجه: البسملة، والسكت، والوصل.','Three ways: basmalah, a silent pause, or joining.','تین وجہیں: بسملہ، سکت، اور وصل۔']]]
US=json.loads(A(json.dumps(US,ensure_ascii=False)))
D=json.load(open(f'{S}/riwayat/warsh.json'));T={}
for p in D['p']:
    for l in p:
        if isinstance(l,list):
            for k,t in l:T[k]=(T.get(k,'')+' '+t).strip()
ALL=' '.join(T.values())
import unicodedata as U
nf=lambda s:U.normalize('NFD',s)
_w=ALL.split();_d={}
for i in range(len(_w)):
    for z in(_w[i],' '.join(_w[i:i+2])): _d.setdefault(nf(z),z)
US=[[c,h,[re.sub('﴿([^﴾]*)﴾',lambda m:'﴿'+_d.get(nf(m[1]),m[1])+'﴾',y) for y in x]] for c,h,x in US]
miss={q for _,_,x in US for y in x for q in re.findall('﴿([^﴾]*)﴾',y) if q not in ALL}
if miss: print('!! ليست في نص المجمع:',miss);sys.exit(1)
HAA=['«رأس آية فيها «ها»، ولورش فيها وجهان: الفتح وهو المعتمد هنا، والتقليل.','An ayah ending with “ha”. Warsh has two ways: fath, which is adopted here, and taqlil.','«ها» والا رأسِ آیت۔ ورش کی دو وجہیں: فتح جو یہاں معتمد ہے، اور تقلیل۔'];HAA[0]=HAA[0].lstrip('«')
JS=open(H+'/riw.js',encoding='utf-8').read().replace('/*US*/[]',"RIW==='warsh'?"+json.dumps(US,ensure_ascii=False)+':[]').replace('T.w2m',"'2'")
def sub(t,a,b,f):
    n=t.count(a);assert n==1,(f,n,a[:80]);return t.replace(a,b)
for f in('riwayat.html','riwayat-en.html','riwayat-ur.html'):
    t=open(f'{S}/{f}',encoding='utf-8').read()
    if 'kwm' in t: print(f,'معمول من قبل');continue
    a=t.index('/* ألوان الخلاف مع حفص */');b=t.index('.kw{margin:0 0 9px',a);t=t[:a]+'/* ألوان الخلاف مع حفص */\n'+CSS+'\n'+t[b:]
    t=sub(t,'border-radius:10px;background:var(--c)}','border-radius:10px}',f)
    t=sub(t,"const O='wfhigysrlbm',WY={","const O='bigrlesyhfwm',LO='fhiygsrlbemw',KC=(c,t)=>t==='s'&&(RIW!=='warsh'||!c.includes('s'))?'f':t,WY={\"haa\":"+json.dumps(HAA,ensure_ascii=False)+',',f)
    for q,z in(("b:'مد البدل واللين المهموز',m:","b:'مَدُّ الْبَدَل',e:'مَدُّ اللِّينِ الْمَهْمُوز',m:RIW==='warsh'?'الْمَدُّ الْمُتَّصِلُ وَالْمُنْفَصِل':"),("b:'Madd al-badal and leen',m:","b:'Madd al-badal',e:'Leen before hamzah',m:RIW==='warsh'?'Muttasil and munfasil madd':"),("b:'مدِ بدل اور لینِ مہموز',m:","b:'مدِ بدل',e:'لینِ مہموز',m:RIW==='warsh'?'مدِ متصل و منفصل':")): t=sub(t,q,z,f)
    a=t.index("let vis=null;try{vis=JSON.parse(localStorage.getItem('khadim-mushaf-kh'))");b=t.index('const save=()=>',a)
    t=t[:a]+"let vis=null;try{vis=JSON.parse(localStorage.getItem('khadim-mushaf-kh2'))}catch(e){}if(!vis||typeof vis!=='object')vis={w:1,f:1,h:1,i:1,g:1,y:1,s:1,r:1,l:1,b:1,e:1,m:0};\n"+t[b:]
    t=sub(t,"localStorage.setItem('khadim-mushaf-kh',","localStorage.setItem('khadim-mushaf-kh2',",f)
    t=sub(t,"M=m;N=n;K=d;bad=0;decoAll()}).catch(()=>{bad=1});const ld=load();","M=m;N=n;K=d;bad=0;if(RIW==='susi'){decoAll();return}return fetch(`riwayat/ink-${RIW}.json`).then(r=>{if(!r.ok)throw 0;return r.json()}).then(I=>{INK=I;const o={};I.forEach(p=>{for(const k in p)new Set(p[k].filter(v=>v[0]!=='j').flatMap(v=>v[0]==='t'||v[0]==='n'?['m']:[...v[0]].map(G))).forEach(t=>o[t]=(o[t]||0)+1)});for(const t in o)N[t]=o[t];decoAll()})}).catch(()=>{bad=1});",f)
    a=t.index('// لون النوع على الحرف نفسه: مكان الحرف');b=t.index("B.classList.add('khl')",a);t=t[:a]+JS+'const ld=load();\n'+t[b:]
    t=sub(t,"P={a:{w:1,f:1,h:1,i:1,g:1,y:1,s:1,r:1,l:1,b:1,m:1},f:{f:1},u:{h:1,i:1,g:1,y:1,s:1,r:1,l:1,b:1,m:1}}","P={a:{w:1,f:1,h:1,i:1,g:1,y:1,s:1,r:1,l:1,b:1,e:1,m:1},f:{f:1},u:{h:1,i:1,g:1,y:1,s:1,r:1,l:1,b:1,e:1,m:1}}",f)
    t=sub(t,"""</p><div class="sg" data-nk>${['a'""","""</p><h3>${X.pg}</h3><div class="kpg">${(c=>[...LO].filter(t=>c[t]&&t!=='w').map(t=>`<button data-fo="${t}" style="--C:var(--K${KC(t,t)})" aria-pressed="${FO===t}"><i></i>${TN[t]} <small>${AR(c[t])}</small></button>`).join('')||`<p class="sm">${X.no}</p>`)(pcs())}</div><p class="sm" style="text-align:center">${X.ph}</p><div class="sg" data-nk>${['a'""",f)
    t=sub(t,"${[...O].filter(t=>N[t]).map(t=>`<button class=\"ly kl\" style=\"--c:var(--k${t});--C:var(--K${t})\"","${[...LO].filter(t=>N[t]).map(t=>`<button class=\"ly kl\" style=\"--C:var(--K${KC(t,t)})\"",f)
    t=sub(t,"""<button class="b" data-ru style="width:100%;margin:8px 0">${T.ru}</button>""","""${RIW==='warsh'?`<button class="b" data-w2 style="width:100%;margin:8px 0 0">${W2?X.w1:X.w2}</button>`:''}<button class="b" data-ru style="width:100%;margin:8px 0">${T.ru}</button>""",f)
    t=sub(t,"S.querySelector('[data-ru]').onclick=e=>{e.stopPropagation();rules()};","S.querySelector('[data-ru]').onclick=e=>{e.stopPropagation();usul()};{const b=S.querySelector('[data-w2]');if(b)b.onclick=e=>{e.stopPropagation();shut();tw()}}S.querySelectorAll('[data-fo]').forEach(b=>b.onclick=e=>{e.stopPropagation();const t=b.dataset.fo;shut();foc(FO===t?'':t)});",f)
    t=sub(t,"const word=x=>esc(x).replace(/\\{([a-z]+)([^}]*)\\}/g,(m,c,t)=>`<span style=\"color:var(--K${G(c[0])})\">${t}</span>`)","const word=x=>esc(x).replace(/\\{([a-z]+)([^}]*)\\}/g,(m,c,t)=>c==='j'?t:`<span style=\"color:var(--K${KC(c,[...O].find(z=>tp(c).includes(z)))})\">${t}</span>`)",f)
    a=t.index("${L.length?L.map(x=>`<div class=\"kw${ay+':'+x[0]===k?' me':''}\">");b=t.index(".join(''):`<p class=\"sm\" style=\"text-align:center\">${K?T.no",a)
    t=t[:a]+"""${(m=>m.length?`<p style="text-align:center"><b style="color:var(--Km)">${m.join(' · ')}</b></p>`:'')([...new Set((INK&&INK[(ap[ay]||cur)-1]||{})[k]||[])].filter(v=>v[0]==='t'||v[0]==='n').map(v=>X.tn[v[0]]+' · '+X.ha))}${L.length?L.map(x=>card1(ay,x,ay+':'+x[0]===k))"""+t[b:]
    # كل المصاحف تفتح بالألوان، ومن أخفاها يُحفظ اختياره (قرار د. إسلام، 25 ديسمبر 5:07 م)
    t=sub(t,"let plain=LS.g('plain',0);","let plain=LS.g('plain2',0);",f);t=sub(t,"LS.s('plain',plain)","LS.s('plain2',plain)",f)
    t=sub(t,"setPl(plain);\nconst eo=","setPl(plain);if(window.khUsul&&RIW==='warsh')try{if(!localStorage.getItem('khadim-mushaf-raw-'+RIW)){localStorage.setItem('khadim-mushaf-raw-'+RIW,1);setTimeout(()=>{if(!$('sh').classList.contains('on')){$('to').className='';khUsul()}},900)}}catch(e){}\nconst eo=",f)
    for q,z in(('وَمُصْحَفُ السُّوسِيِّ بِنَصِّ الْمُجَمَّعِ وَخَطِّه. ','وَمُصْحَفُ السُّوسِيِّ بِنَصِّ الْمُجَمَّعِ وَخَطِّه. وَدَلَالَاتُ الْأَلْوَانِ وَمَوَاضِعُهَا قُوبِلَتْ بِمَصَاحِفِ الرِّوَايَاتِ فِي مَوْقِعِ إِسْلَام وِيب. '),('Al-Susi uses the Complex’s text and font. ','Al-Susi uses the Complex’s text and font. The colour key and its places were checked against the riwayah Mushafs of Islamweb. '),('سوسی کا متن اور خط بھی کمپلیکس کا ہے۔ ','سوسی کا متن اور خط بھی کمپلیکس کا ہے۔ رنگوں کی علامات اور مقامات کا اسلام ویب کے مصاحفِ روایات سے مقابلہ کیا گیا۔ ')): t=sub(t,q,z,f)
    # زر الراوي: أصول الرواية أولًا
    t=sub(t,'b.onclick=()=>{open_(`<h2>${T.h}</h2><div class="rwl">','b.onclick=()=>{open_(`<h2>${T.h}</h2><button class="b p" data-usl style="width:100%;margin-bottom:8px">${{ar:"أُصُولُ رِوَايَة",en:"Rules of",ur:"اصولِ روایت"}[LG]} ${RWN[RIW][0]}</button><div class="rwl">',f)
    t=sub(t,"$('sh').querySelectorAll('[data-r]').forEach(x=>x.onclick=()=>{const r=x.dataset.r;","$('sh').querySelector('[data-usl]').onclick=e=>{e.stopPropagation();khUsul()};$('sh').querySelectorAll('[data-r]').forEach(x=>x.onclick=()=>{const r=x.dataset.r;",f)
    open(f'{S}/{f}','w',encoding='utf-8').write(t);print(f,'ok')
for f in('mushaf.html','mushaf-en.html','mushaf-ur.html'):
    t=open(f'{S}/{f}',encoding='utf-8').read()
    if "plain2" in t: continue
    t=sub(t,"let plain=LS.g('plain',0);","let plain=LS.g('plain2',0);",f);t=sub(t,"LS.s('plain',plain)","LS.s('plain2',plain)",f);open(f'{S}/{f}','w',encoding='utf-8').write(t);print(f,'ok')
