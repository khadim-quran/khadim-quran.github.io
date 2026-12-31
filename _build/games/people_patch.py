# الاسم أول الدخول، وأشكال الكبار، وزخارف «مصحفي». يُشغَّل بعد levels_patch.py: python3 people_patch.py <site>
import sys,re,os,subprocess,base64,urllib.parse
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from frames import F
P=S+'/kids.html';t=open(P,encoding='utf8').read()
if '/*people1*/' in t: sys.exit('already patched')
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)
# ---- رجل وسيدة
r("a:'#3f86c9'}};","a:'#3f86c9'},m:{m:'#8c6f56',d:'#6b523d',l:'#b0937a',a:'#e6cf9a'},f:{m:'#7b3a50',d:'#5c2739',l:'#a4607a',a:'#e6cf9a'}};")
r("const c=C[w]||C.b,b=w!=='g',","const c=C[w]||C.b,b=w!=='g'&&w!=='f',")
HB="""if(w==='m'){hair=`<path d="M55 84c-1 34 17 55 45 55s46-21 45-55c-4 10-7 15-14 17-9 3-18-1-31-1s-22 4-31 1c-7-2-10-7-14-17z" fill="${U('h')}"/><path d="M85 104q15-8 30 0-4 3-15 3t-15-3z" fill="${U('h')}"/><path d="M88 111q12 9 24 0" fill="none" stroke="#e79a90" stroke-width="3.6" stroke-linecap="round"/><path d="M53 66C53 34 72 20 100 20s47 14 47 46c-30-9-64-9-94 0z" fill="#fffdf6" stroke="#d9cdb4" stroke-width="1.6"/><path d="M54 60c30-8 62-8 92 0M57 50c28-7 58-7 86 0" fill="none" stroke="#dccfae" stroke-width="2" stroke-dasharray="3 4"/>`}
 else if(w==='f'){back=`<path d="M100 18C58 18 40 50 41 92c1 34-6 52-14 72 22 14 48 18 73 18s51-4 73-18c-8-20-15-38-14-72 1-42-17-74-59-74z" fill="${U('m')}"/>`;hair=`<path fill-rule="evenodd" d="M100 18C58 18 41 48 42 90c1 28 6 44 22 56 20 9 52 9 72 0 16-12 21-28 22-56 1-42-16-72-58-72zM100 50c25 0 38 14 38 37 0 26-16 43-38 43s-38-17-38-43c0-23 13-37 38-37z" fill="${U('m')}"/><path d="M62 72Q72 42 100 41t38 31" fill="none" stroke="${c.l}" stroke-width="3" stroke-linecap="round" opacity=".7"/><path d="M58 138q42 26 84 0M66 150q34 18 68 0" fill="none" stroke="${c.d}" stroke-width="2.4" stroke-linecap="round" opacity=".55"/>`}
 else """
r("if(w==='g'){back=`","if(w==='g'){back=`".replace("if(w==='g')",HB+"if(w==='g')"))
# ---- المؤنث والرفيق، ونصوص الكبار
i=t.index('module.exports=ART');h,q=t[:i],t[i:]
for a in ("kid().w==='g'","k.w==='g'","(w||W())==='g'","(w==='g'?T.girl"): assert a in q,a
q=q.replace("(w==='g'?T.girl:T.boy)","'—'").replace("kid().w==='g'","FEM(kid().w)").replace("k.w==='g'","FEM(k.w)").replace("(w||W())==='g'","FEM(w||W())")
q=q.replace("(W()==='b'?'g':'b')","OTH(W())").replace("k.w==='b'?'g':'b'","OTH(k.w)").replace("w==='b'?'g':'b'","OTH(w)")
q=q.replace("FEM(k.w)?'clap':'flex'","FEM(k.w)?'clap':k.w==='m'?'like':'flex'")
t=h+q
AD="""/*people1*/const FEM=w=>w==='g'||w==='f',ADL=w=>w==='m'||w==='f',OTH=w=>({b:'g',g:'b',y:'g',m:'m',f:'f'}[w]||'g');
const AT={ar:{par:'الْمُتَابَعَةُ وَالضَّبْط',team:'الْعَبْ مَعَ غَيْرِك',wm:'أَهْلًا بِعَوْدَتِك، نُكْمِل؟',wf:'أَهْلًا بِعَوْدَتِكِ، نُكْمِل؟'},en:{par:'Progress and settings',team:'Play together',wm:'Welcome back. Continue?',wf:'Welcome back. Continue?'},ur:{par:'پیش رفت اور ترتیبات',team:'مل کر کھیلیں',wm:'خوش آمدید، جاری رکھیں؟',wf:'خوش آمدید، جاری رکھیں؟'}};let AT0=null;
const adSet=()=>{const w=(kid()||{}).w,a=AT[LG]||AT.ar;AT0=AT0||{par:T.par,team:X.team};const ad=ADL(w);T.par=ad?a.par:AT0.par;if(ad)X.team=a.team;else if(!XF)X.team=AT0.team;X.ww={...X.ww,m:a.wm,f:a.wf};if(ad)X.nd=X.nd.filter(s=>!/أمك|أبيك|والدي|إخوت|أمكِ|أُمّ|أَبِيك|وَالِدَي|إِخْوَت|parent|mother|father|brother|sibling|sister|امی|ابو|والدین|بہن|بھائی|mère|père|frère|sœur|orang tua|ibu|ayah|saudara|kakak|adik/i.test(s))};
"""
r("// ---- نصوص زائدة\n",AD+"// ---- نصوص زائدة\n")
r("if(XF)Object.assign(X,FEM(k.w)?XF:XB);const G=g('goal'),","if(XF)Object.assign(X,FEM(k.w)?XF:XB);adSet();const G=g('goal'),")
r("if(XF)Object.assign(X,FEM(kid().w)?XF:XB);","if(XF)Object.assign(X,FEM(kid().w)?XF:XB);adSet();")
# نموذج الاسم داخل القسم
r("""<label class="kc g"><input type="radio" name="w" value="g">${ART.kid('g','stand')}<b>${T.girl}</b></label></div>""","""<label class="kc g"><input type="radio" name="w" value="g">${ART.kid('g','stand')}<b>${T.girl}</b></label><label class="kc m"><input type="radio" name="w" value="m">${ART.kid('m','stand')}<b>${MFN[0]}</b></label><label class="kc f"><input type="radio" name="w" value="f">${ART.kid('f','stand')}<b>${MFN[1]}</b></label></div>""")
r("const form=()=>`<form","const MFN={ar:['رَجُل','سَيِّدَة'],en:['Man','Woman'],ur:['مرد','خاتون']}[LG];\nconst form=()=>`<form")
r("const w=f.w.value,a=+$('#na').value||0;","const w=f.w.value,a=ADL(w)?18:+$('#na').value||0;")
r("$('#nn').focus()};wire()}","$('#nn').focus()};wire()}")
r("function wire(){const f=$('#nf');","function wire(){const f=$('#nf');if(f)f.addEventListener('change',()=>{$('#na').hidden=ADL(f.w.value)});")
# ---- المقترح للحفظ يبدأ بعد المحفوظ، ورتب الكبار
r("hD=(su,a)=>!!g(`d:${su}:${a}`);","hD=(su,a)=>!!g(`d:${su}:${a}`)||hzIs(su,a);let hzIt=0,hzIf=null;const hzIs=(su,a)=>{const n=Date.now();if(n-hzIt>400){const k=kid();hzIf=k&&k.hm==='j'?hzP(k,me).F:null}hzIt=n;return!!hzIf&&!!hzIf[su-1][a]};")
r("function nextStart(k){const e=k.d!=='b';","function nextStart(k){const e=k.d!=='b';if(k.hm==='j'&&k.jz){const F=hzP(k,k.id||me).F;for(let i=0;i<114;i++){const q=e?114-i:i+1;for(let a=1;a<=CNT[q-1];a++)if(!F[q-1][a])return[q,a]}return null}")
r("rkName=(r,w)=>Z.R[r][FEM(w||W())?1:0];","rkName=(r,w)=>{const x=w||W(),i=FEM(x)?1:0;if(ADL(x)){const a={ar:['قَارِئ|قَارِئَة','مُوَاظِب|مُوَاظِبَة','مُجْتَهِد|مُجْتَهِدَة','مُثَابِر|مُثَابِرَة','نَشِيطٌ فِي الْمُرَاجَعَة|نَشِيطَةٌ فِي الْمُرَاجَعَة','ثَابِتٌ عَلَى الْوِرْد|ثَابِتَةٌ عَلَى الْوِرْد','سبّاق|سَبَّاقَة','قُدْوَة|قُدْوَة'],en:['Reader','Regular','Diligent','Persevering','Active reviser','Steady in the daily portion','Frontrunner','Role model'],ur:['قاری|قاریہ','پابند|پابند','محنتی|محنتی','ثابت قدم|ثابت قدم','دہرائی میں سرگرم|دہرائی میں سرگرم','ورد کا پابند|ورد کی پابند','سبقت لے جانے والا|سبقت لے جانے والی','بہترین مثال|بہترین مثال']}[LG];if(a&&a[r]){const p=a[r].split('|');return p[i]||p[0]}}return Z.R[r][i]};")
# ---- رسالة الترحيب على قدر الحفظ، وبيانات اللاعب الثاني
WL="""const WLT={ar:{hi:'أَهْلًا',my:'حِفْظُك',lv:'مُسْتَوَاك',L:['بِدَايَةٌ طَيِّبَة','مُجْتَهِد','مُتَمَكِّن','مُتَقَدِّم'],M:['كُلُّ آيَةٍ تَحْفَظُهَا نُورٌ فِي قَلْبِك. نَبْدَأُ خُطْوَةً خُطْوَة.','مَا شَاءَ الله! بِدَايَةٌ جَمِيلَة، وَكُلَّ يَوْمٍ تَزِيد.','مَا شَاءَ الله! بَلَغْتَ شَوْطًا كَبِيرًا. نُثَبِّتُ مَا حَفِظْتَ وَنُكْمِل.','مَا شَاءَ الله، تَبَارَكَ الله! نُرَاجِعُ مَعًا الْمَوَاضِعَ الدَّقِيقَة.'],K:'مَا شَاءَ الله، تَبَارَكَ الله! الْقُرْآنُ كَامِلًا فِي صَدْرِك. ثَبَّتَكَ اللهُ عَلَيْه.',r:'الْأَسْئِلَةُ وَالْأَلْعَابُ جَاهِزَةٌ عَلَى مُسْتَوَاك.',t:'أَخْتَبِرُ حِفْظِي',a:'أَحْفَظُ',b:'أَلْعَبُ عَلَى مُسْتَوَايَ',c:'تَعْدِيلُ حِفْظِي',np:'لَاعِبٌ جَدِيد',pl:'اكْتُبِ اسْمَه، وَاخْتَرْ شَكْلَه، ثُمَّ مِقْدَارَ حِفْظِه.',nx:'التَّالِي'},en:{hi:'Welcome,',my:'You know',lv:'Your level',L:['A good start','Keen','Strong','Advanced'],M:['Every verse you learn is a light in your heart. Step by step.','Ma sha Allah! A lovely start, growing every day.','Ma sha Allah! You have come a long way. Let us keep it firm and go on.','Ma sha Allah! Let us review the finer places together.'],K:'Ma sha Allah! You carry the whole Quran. May Allah keep it firm in your heart.',r:'Your questions and games are ready at your level.',t:'Test myself',a:'Memorise',b:'Play at my level',c:'Change',np:'New player',pl:'Write the name, choose a figure, then how much is memorised.',nx:'Next'},ur:{hi:'خوش آمدید،',my:'آپ کا حفظ',lv:'آپ کا درجہ',L:['اچھی ابتدا','محنتی','مضبوط','اعلیٰ'],M:['ہر یاد کی ہوئی آیت دل کا نور ہے۔ قدم بہ قدم چلتے ہیں۔','ما شاء اللہ! خوبصورت آغاز، ہر دن آگے بڑھیں۔','ما شاء اللہ! آپ بہت آگے آ چکے ہیں۔ پکا کرتے ہیں اور آگے بڑھتے ہیں۔','ما شاء اللہ، تبارک اللہ! آئیے باریک مقامات دہراتے ہیں۔'],K:'ما شاء اللہ، تبارک اللہ! پورا قرآن آپ کے سینے میں ہے۔ اللہ اسے پختہ رکھے۔',r:'سوال اور کھیل آپ کے درجے پر تیار ہیں۔',t:'اپنا امتحان لوں',a:'یاد کروں',b:'اپنے درجے پر کھیلوں',c:'حفظ بدلیں',np:'نیا کھلاڑی',pl:'نام لکھیں، شکل چنیں، پھر حفظ کی مقدار۔',nx:'آگے'}}[LG];
const wlTop=k=>{const H=hzP(k,k.id),t=hzT(H,k.id);return`<h2>${WLT.hi} ${esc(k.n)}</h2><p class="wlv"><span>${WLT.my}: <b>${hzN(k)}</b></span><span>${WLT.lv}: <b>${WLT.L[t-1]}</b> ${[1,2,3,4].map(i=>`<i class="${i<=t?'d':''}">${IC.star}</i>`).join('')}</span></p><p class="msg">${H.J>29.9?WLT.K:WLT.M[t-1]} ${WLT.r}</p>`};
const wlF=k=>hzP(k,k.id).J>29.9,wlBt=k=>`<div class="wlb"><button class="bt pr" id="wa">${wlF(k)?WLT.t:WLT.a}</button><button class="bt ok" id="wb">${WLT.b}</button><button class="lk" id="wc">${WLT.c}</button></div>`;
// لاعب جديد: اسمه وشكله ثم حفظه، ويُحفظ على الجهاز
let tmNew=null;function newP(){view='newp';R.innerHTML=top(WLT.np)+`<main class="pad"><p class="msg">${WLT.pl}</p>${form()}</main>`;$('#bk').onclick=()=>go(team);$('#na').hidden=true;$('#nf .bt').textContent=WLT.nx;$('#nf').onsubmit=e=>{e.preventDefault();const f=e.target,n=$('#nn').value.trim(),w=f.w.value;if(!n){toast(HFZ.nm);$('#nn').focus();return}const id=Date.now().toString(36)+(Math.random()*1296|0).toString(36);K['k:'+id]={n,w,m:ADL(w)?'p':'1',...(ADL(w)?{a:18}:{})};sv();tmNew=id;go(hz,()=>go(team),{id,n,w})}}
"""
r("function welcome(o){",WL+"function welcome(o){")
r("<h2>${(X.ww[k.w]||X.ww.b)}</h2><p class=\"msg\">${X.wl}</p><div class=\"rcs\">${rcs(o)}</div><button class=\"lk\" id=\"lt\">","${wlTop(k)}${o.length?`<p class=\"msg wlr\">${X.wl}</p><div class=\"rcs\">${rcs(o)}</div>`:''}${wlBt(k)}<button class=\"lk\" id=\"lt\">")
r("d.querySelector('#lt').onclick=()=>d.remove();if(ax&&","d.querySelector('#wa').onclick=()=>{d.remove();wlF(k)?go(play,'z',0):QS()};d.querySelector('#wb').onclick=()=>{d.remove();go(games)};d.querySelector('#wc').onclick=()=>{d.remove();go(hz,()=>go(home))};d.querySelector('#lt').onclick=()=>d.remove();if(ax&&")
r("if(wel!==me){wel=me;if(o.length)welcome(o.slice(0,4))}","if(wel!==me){if(!hzHas(k))return hz(()=>go(home));wel=me;if(g('wd')!==dayK()){s('wd',dayK());welcome(o.slice(0,2))}}")
r("on=new Set(P.slice(0,4).map((_,i)=>i));","on=new Set();{const q=P.findIndex(x=>x.id===me);if(q>0)P.unshift(...P.splice(q,1));const z=P.findIndex(x=>x.id===tmNew);if(z>1)P.splice(1,0,...P.splice(z,1));P.slice(0,4).forEach((_,i)=>on.add(i))}")
r("while(P.length<2){P.push({n:`${X.gst} ${N(P.length)}`,w:P.length%2?'g':'b'});on.add(P.length-1)}","")
r("if(ap)ap.onclick=()=>{P.push({n:`${X.gst} ${N(P.filter(x=>!x.id).length+1)}`,w:P.length%2?'g':'b'});if(on.size<4)on.add(P.length-1);dr()};","if(ap)ap.onclick=()=>go(newP);")
r("if(S.length<2)return toast(X.need2);","if(S.length<2)return P.length<2?go(newP):toast(X.need2);const nh=S.find(p=>!hzHas(K['k:'+p.id]));if(nh)return go(hz,()=>go(team),nh);")
r("${IC.plus}<b>${X.gst}</b>","${IC.plus}<b>${WLT.np}</b>")
# ---- زخارف «مصحفي»
SG="<b>${FRN[0]}</b>${seg('fr',frOf(),FRK.map((x,i)=>[x,`<i class=\"frs fr-${x}\"></i>${FRN[i+1]}`]))}"
r("seg('lm',lv==='p'?'p':'1',[['1',X.vl],['p',X.vp]])}","seg('lm',lv==='p'?'p':'1',[['1',X.vl],['p',X.vp]])}"+SG)
FR="""const FRN={ar:['زخرفة مصحفي','بُسْتَان','سَمَاء','مَجْلِس'],en:['My mushaf frame','Garden','Sky','Majlis'],ur:['میرے مصحف کی سجاوٹ','باغ','آسمان','مَجْلِس']}[LG],FRK=['bst','sma','nor'],frOf=()=>{const k=kid()||{};return FRK.includes(k.fr)?k.fr:ADL(k.w)?'nor':k.w==='g'||k.w==='y'?'bst':'sma'};
"""
r("const setM=v=>",FR+"const setM=v=>")
r("[['1',X.v1],['p',X.vp]])}<b>${X.rep}</b>","[['1',X.v1],['p',X.vp]])}<b>${FRN[0]}</b>${seg('fr',frOf(),FRK.map((x,i)=>[x,`<i class=\"frs fr-${x}\"></i>${FRN[i+1]}`]))}<b>${X.rep}</b>")
r("segs(d,(k,v)=>k==='m'?setM(v):s('o:'+k,v))","segs(d,(k,v)=>k==='m'?setM(v):k==='fr'?setFr(v):s('o:'+k,v))")
r("function optSheet(f){","const setFr=v=>{K['k:'+me]={...K['k:'+me],fr:v};sv()};\nfunction optSheet(f){")
r("else if(k==='lm')setM(v);","else if(k==='lm')setM(v);else if(k==='fr')setFr(v);")
r("""v.innerHTML=`<div class="pg" dir="rtl" lang="ar" style="font-family:K${p}">""","""v.innerHTML=`<div class="pg fr-${frOf()}" data-n="${N(p)}" dir="rtl" lang="ar" style="font-family:K${p}">""")
r("const pad=F?16:28,","const BW=F?Math.round(v.clientWidth<700?Math.max(20,v.clientWidth*.062):40):0,pad=F?2*BW+10:28,")
r("H1=v.clientHeight-20,","H1=v.clientHeight-2*BW-18,")
r("(z<40*(W1-pad)/m-.5?26:0)","(z<40*(W1-pad)/m-.5?26:0)")
css=''.join('.fr-%s{--fi:url("data:image/svg+xml;base64,%s");--fp:%s;--fl:%s;--fh:%s}'%(k,base64.b64encode(F[k].encode()).decode(),*{'bst':('#fffef8','#2f7d57','#e4f3e2'),'sma':('#fbfdff','#2f5f93','#e6f0fa'),'nor':('#fffdf7','#8a3b56','#f7e6e6')}[k]) for k in F)
css+='''.wlv{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 18px;margin:4px 0;font-size:20px}.wlv span{display:inline-flex;align-items:center;gap:5px}.wlv i{color:#ddd0b8}.wlv i.d{color:var(--sun)}.wlv .i{width:20px;height:20px}.wlb{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:12px;padding:0 14px}.wlb .bt{flex:1 1 140px;margin:0}.wlr{margin:10px 0 4px}.wlc .msg,.wlc .wlv{padding:0 16px}.fs .pg[class*=fr-]{position:relative;border:0 solid transparent;border-width:clamp(20px,6.2vw,43px);border-image:var(--fi) 60 round;background:var(--fp) padding-box;border-radius:0;padding:3px 5px}@media(min-width:700px){.fs .pg[class*=fr-]{border-width:40px;padding:3px 5px}}.fs .pg[class*=fr-]:after{content:attr(data-n);position:absolute;inset-inline-start:50%;top:100%;transform:translate(50%,0);margin-top:calc(clamp(20px,6.2vw,43px)/2 - 12px);min-width:46px;height:24px;padding:0 8px;border:1.5px solid #cfa544;border-radius:12px;background:var(--fp);color:var(--fl);font:700 15px/21px "Traditional Arabic",Sch,serif;text-align:center}@media(min-width:700px){.fs .pg[class*=fr-]:after{margin-top:8px}}.fs .pg[class*=fr-] .phd{border:1.5px solid #cfa544;background:var(--fh);color:var(--fl)}.fs .pg .off{opacity:.55}.frs{display:block;width:62px;height:44px;margin:4px auto 2px;border:14px solid transparent;border-image:var(--fi) 60 round;background:var(--fp) padding-box}.wg3{grid-template-columns:repeat(3,1fr)}.kc.m{background:#f1e6d8;box-shadow:0 5px 0 #dbc7ae}.kc.f{background:#f3dfe5;box-shadow:0 5px 0 #dfbcc7}.tno.m,.hf.m{background:#f1e6d8}.tno.f,.hf.f{background:#f3dfe5}'''
i=t.index('</style></head>');t=t[:i]+css+t[i:]
open(P,'w',encoding='utf8').write(t)
# صور الأشكال للرئيسية
a=t.index('const ART=(()=>{');js=t[a:t.index('module.exports=ART')]
os.makedirs(S+'/kids/who',exist_ok=True)
subprocess.run(['node','-e',js+"\nfor(const w of ['b','y','g','m','f'])require('fs').writeFileSync(process.argv[1]+'/'+w+'.svg',ART.kid(w,'stand').replace('<svg ','<svg xmlns=\"http://www.w3.org/2000/svg\" '))",S+'/kids/who'],check=True)
g=open(D+'/gate.js',encoding='utf8').read()
for f in ('index.html','en.html','ur.html'):
    x=open(S+'/'+f,encoding='utf8').read();x=re.sub(r'<!--whogate-->.*?<!--/whogate-->','',x,flags=re.S);j=x.rindex('</body>');open(S+'/'+f,'w',encoding='utf8').write(x[:j]+g.strip()+x[j:]);print('gate',f)
