# حفظ واحد لكل شخص في البرنامج كله، والتبديل الظاهر، واختيار اللاعبين. بعد levels_patch ثم people_patch: python3 persons_patch.py <site>
import sys,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));kp=open(D+'/kp.js',encoding='utf8').read().strip()
SY={'ar':'الْمُزَامَنَةُ بِاسْمِ صَاحِبِ الْحِسَابِ عَلَى هَذَا الْجِهَاز','en':'Sync works for the account owner on this device','ur':'مطابقت اس آلے پر اکاؤنٹ کے مالک کے نام سے ہوتی ہے'}
for f in [a+b+'.html' for a in('mushaf','riwayat') for b in('','-en','-ur')]+['index.html','en.html','ur.html','kids.html']:
    p=S+'/'+f;x=open(p,encoding='utf8').read();x=re.sub(r'<!--kp-->.*?<!--/kp-->','',x,flags=re.S)
    a='<meta charset="utf-8">';assert x.count(a)>=1;k=kp if f!='kids.html' else kp.replace('<script>','<script>window.KPL=1;',1)
    x=x.replace(a,a+k,1)
    a='async function run(apply){const ac=acct();if(!ac)return;'
    if 'KP.okSync()' not in x.replace(k,''):
        assert x.count(a)==1,f;x=x.replace(a,a+"if(window.KP&&!KP.okSync()){state='own';ui();return true}")
        a='need:T.need,err:T.err}[state]';assert x.count(a)==1,f;L="{ar:'%s',en:'%s',ur:'%s'}"%(SY['ar'],SY['en'],SY['ur'])
        x=x.replace(a,"need:T.need,err:T.err,own:(%s)[me]}[state]"%L)
    open(p,'w',encoding='utf8').write(x)
P=S+'/kids.html';t=open(P,encoding='utf8').read()
if '/*persons1*/' in t: sys.exit('kids already patched')
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
r("T.bravo[w]","(ADL(w)?PWT.br[FEM(w)?1:0]:T.bravo[w]||T.bravo.b)")
PW="""/*persons1*/const PWT={ar:{who:'مَنْ مَعَنَا الْآن؟',add:'إِضَافَةُ اسْم',cnt:'كَمْ لَاعِبًا؟',pick:'اخْتَرْ لَاعِبًا',from:'مِنَ الْأَسْمَاءِ الْمَحْفُوظَة',nw:'اسْمٌ جَدِيد',ed:'تَعْدِيلُ حِفْظِه',one:'وَاحِدٌ حِفْظُهُ أَقَلّ؟ أَسْئِلَتُهُ تَأْتِي أَسْهَلَ وَحْدَه.',ms:'حِفْظُكَ فِي الْمُصْحَفِ وَصَلَ إِلَى صَفْحَة',mo:'افْتَحْ فِي الْمُصْحَفِ الْكَبِير',br:['بَارَكَ اللهُ فِيك، أَتْمَمْتَ هَدَفَك!','بَارَكَ اللهُ فِيكِ، أَتْمَمْتِ هَدَفَكِ!']},en:{who:'Who is with us now?',add:'Add a name',cnt:'How many players?',pick:'Choose a player',from:'Saved names',nw:'New name',ed:'Change what they know',one:'Each player gets questions at their own level.',ms:'In the mushaf you reached page',mo:'Open in the main mushaf',br:['May Allah bless you, goal completed!','May Allah bless you, goal completed!']},ur:{who:'اس وقت کون ہے؟',add:'نام شامل کریں',cnt:'کتنے کھلاڑی؟',pick:'کھلاڑی چنیں',from:'محفوظ نام',nw:'نیا نام',ed:'اس کا حفظ بدلیں',one:'ہر کھلاڑی کے سوال اس کے اپنے درجے کے ہوتے ہیں۔',ms:'مصحف میں آپ کا حفظ اس صفحے تک ہے:',mo:'بڑے مصحف میں کھولیں',br:['بارک اللہ فیک، ہدف پورا ہوا!','بارک اللہ فیکِ، ہدف پورا ہوا!']}}[LG];
// التبديل: صف ظاهر، والضغط على الشكل يبدّل فورًا
const pSet=()=>{const k=kid();if(!k)return;thSet();if(MB)Object.assign(T,FEM(k.w)?FM:MB);if(XF)Object.assign(X,FEM(k.w)?XF:XB);adSet()};
const whoRow=()=>`<div class="whr" role="group" aria-label="${PWT.who}">${kids().map(k=>`<button data-wh="${k.id}" class="${k.w}" aria-pressed="${k.id===me}">${ART.kid(k.w,k.id===me?'wave':'stand')}<b>${esc(k.n)}</b></button>`).join('')}<button data-wh="+" class="ad">${IC.plus}<b>${PWT.add}</b></button></div>`;
const whoWire=f=>{R.querySelectorAll('[data-wh]').forEach(b=>b.onclick=()=>{const i=b.dataset.wh;if(i==='+')return go(newP,id=>{setMe(id);pSet();wel=f===home?'':id;go(f)},f);if(i===me)return;setMe(i);pSet();if(f===home)wel='';go(f)});const c=R.querySelector('.whr [aria-pressed=true]');if(c)c.parentNode.scrollLeft+=c.getBoundingClientRect().left-c.parentNode.getBoundingClientRect().left-c.parentNode.clientWidth/2+c.offsetWidth/2};
// موضع الحفظ واحد هنا وفي المصحف الكبير
const TK0='khadim-mushaf-trk',pgLd=async()=>{if(!PG)PG=await jget('kids/pages.json')},trk=()=>{try{return JSON.parse(localStorage.getItem(window.KP.key(me,TK0))||'{}')||{}}catch(e){return{}}};
const trkH=async(su,a)=>{const id=me;try{await pgLd();const k=window.KP.key(id,TK0),o=JSON.parse(localStorage.getItem(k)||'{}')||{};o.h={p:pageOf(su,a),s:LG==='en'?sn(su):'سُورَة '+sn(su),l:LG,t:Date.now(),k:1};localStorage.setItem(k,JSON.stringify(o))}catch(e){}};
const trkN=z=>{const h=trk().h;if(!h||h.k||!h.t||!PG||z&&z.t>h.t)return null;const l=plines(h.p).find(Array.isArray);if(!l)return null;let[q,a]=l[0].k.split(':').map(Number);for(;q<=114;q++,a=1)for(;a<=CNT[q-1];a++)if(!hD(q,a)){if(pageOf(q,a)>h.p+1)return null;return{s:q,a,b:grow(q,a),p:h.p}}return null};
"""
r("function team(){view='team';",PW+"function team0(){view='team';")
# لوحة اللاعبين
a=t.index("function team0(){");b=t.index("const tbar=(S,c)=>",a)
TM="""let tmS=null,tmA=0;function team(){view='team';const ids=kids().map(k=>k.id);let n=g('tn',2);tmS=(tmS||[me,...ids.filter(i=>i!==me)]).map(i=>ids.includes(i)?i:null);if(!tmS.includes(me))tmS[0]=me;while(tmS.length<4)tmS.push(null);
 const rec=i=>i&&K['k:'+i]?{id:i,n:K['k:'+i].n,w:K['k:'+i].w}:null,qr=()=>!(dOn&&g('tq')==='d');
 const put=(i,id)=>{const j=tmS.indexOf(id);if(j>=0)tmS[j]=tmS[i];tmS[i]=id};
 const choose=(i,then)=>{const c=tmS[i],F=kids().filter(k=>!tmS.slice(0,n).includes(k.id)),d=sheet(`<h2>${PWT.pick}</h2>${F.length?`<b>${PWT.from}</b><div class="whr in">${F.map(k=>`<button data-c="${k.id}" class="${k.w}">${ART.kid(k.w,'stand')}<b>${esc(k.n)}</b></button>`).join('')}</div>`:''}<button class="bt pr" data-c="+">${PWT.nw}</button>${c?`<button class="bt gh" data-c="e">${PWT.ed}</button>`:''}<button class="lk" data-c="x">${X.ltr}</button>`);
  d.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{const v=b.dataset.c;d.remove();if(v==='x')return;if(v==='+')return go(newP,id=>{if(id&&id!==true)put(i,id);go(team)});if(v==='e')return go(hz,()=>go(team),rec(c));put(i,v);dr();then&&then()})};
 const dr=()=>{R.innerHTML=top(X.team)+`<main class="pad"><div class="oq tq"><b>${PWT.cnt}</b>${seg('tn',n,[2,3,4].map(x=>[x,N(x)]))}</div><div class="kl tp sl">${tmS.slice(0,n).map((i,j)=>{const p=rec(i);return p?`<button class="kc ${p.w}" data-sl="${j}">${ART.kid(p.w,'cheer')}<b>${esc(p.n)}</b>${qr()?`<small>${hzN(hzK(p))}</small>`:''}</button>`:`<button class="kc add" data-sl="${j}">${IC.plus}<b>${PWT.pick}</b></button>`}).join('')}</div>${dOn?`<div class="oq tq"><b>${X.th}</b>${seg('tq',g('tq','q'),[['q',X.qr],['d',X.din]])}</div>`:''}${qr()?`<p class="msg">${HFZ.each}</p>`:''}<div class="gg tg">${['r','f','c','m'].map((t,i)=>`<button class="t${[2,0,1,3][i]}" data-t="${t}"><span>${t==='r'?ART.kid('b','wave'):t==='f'?ART.kid('g','point'):t==='c'?`<i class="pcs">${ART.scene(5)}</i>`:ART.kid('b','read')}</span><b>${X.tm[t][0]}</b><small>${X.tm[t][1]}</small></button>`).join('')}</div></main>`;$('#bk').onclick=()=>go(home);
  segs(R,(k,v)=>{s(k,v);if(k==='tn')n=v;dr()});R.querySelectorAll('[data-sl]').forEach(b=>b.onclick=()=>choose(+b.dataset.sl));
  R.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{const t=b.dataset.t,e=tmS.slice(0,n).findIndex(i=>!rec(i));if(e>=0)return choose(e);const S=tmS.slice(0,n).map(i=>({...rec(i),sc:0})),nh=S.find(p=>!hzHas(K['k:'+p.id]));if(nh&&qr())return go(hz,()=>go(team),nh);if(t==='f'&&n!==2)return toast(X.only2);go(tplay,t,0,S)})};dr()}
"""
t=t[:a]+TM+t[b:]
r("function newP(){view='newp';","function newP(ret,bk){const RT=ret||(()=>go(team));view='newp';")
r("$('#bk').onclick=()=>go(team);$('#na').hidden=true;","$('#bk').onclick=()=>go(bk||team);$('#na').hidden=true;")
r("go(hz,()=>go(team),{id,n,w})}}","go(hz,()=>RT(id),{id,n,w})}}")
# الصف في الرئيسية والألعاب
r("<button class=\"lkb\" id=\"lkb\">","${whoRow()}<button class=\"lkb\" id=\"lkb\">")
r("<button class=\"lk\" id=\"sw\">${ART.kid(OTH(k.w),'stand')}${T.who}</button></main>`;","</main>`;whoWire(home);")
r("$('#sw').onclick=$('#bk').onclick=()=>{wel='';go(who)};","$('#bk').onclick=()=>{location.href=H};")
r("<main class=\"pad\"><button class=\"tmb\" id=\"tm\">","<main class=\"pad\">${whoRow()}<button class=\"tmb\" id=\"tm\">")
# تحدي الحفظ واللعب مع الغير أولًا، ثم الألعاب الخفيفة
i0=t.index('<main class="pad">${whoRow()}<button class="tmb" id="tm">');i1=t.index('${arcCards()}',i0);i2=t.index('<div class="hzs">',i1)
TMB=t[t.index('<button class="tmb" id="tm">',i0):t.index('<button class="hzb" id="hz">',i0)];HZBR=t[t.index('<button class="hzb" id="hz">',i0):i1];TZ=t[i1+len('${arcCards()}'):i2]
t=t[:i0]+'<main class="pad">${whoRow()}'+HZBR+TZ+TMB+'${arcCards()}'+t[i2:]
r("$('#tm').onclick=()=>go(team);","whoWire(games);$('#tm').onclick=()=>go(team);")
# الحفظ المشترك مع المصحف
r("if(nw){G.i++;s('goal',{...G});","if(nw){trkH(G.s,cur);G.i++;s('goal',{...G});")
r("if(z){const r=from(z.s);if(r)return r}","const tn=trkN(z);if(tn)return tn;if(z){const r=from(z.s);if(r)return r}")
r("text().then(()=>{const e=$('#sg'),z=upNext()","Promise.all([text(),pgLd().catch(()=>{})]).then(()=>{const e=$('#sg'),z=upNext()")
r("async function qhome(){view='qhome';if(!await need(text))return;","async function qhome(){view='qhome';if(!await need(async()=>{await text();await pgLd().catch(()=>{})}))return;")
r("<small>${hR(x.g?x.i:x.a,x.b)}</small></span>","<small>${hR(x.g?x.i:x.a,x.b)}</small>${x.p?`<small>${PWT.ms} ${N(x.p)}</small>`:''}</span>")
# من صفحة الحفظ إلى الآية نفسها في المصحف الكبير
MB="<a class=\"bt gh\" href=\"${H.replace(/index|en|ur/,m=>({index:'mushaf',en:'mushaf-en',ur:'mushaf-ur'}[m]))}${MHH()}\">${PWT.mo}</a>"
r("<button class=\"bt pr\">${X.ok}</button>`);segs(d,(k,v)=>k==='m'?","<button class=\"bt pr\">${X.ok}</button>"+MB+"`);segs(d,(k,v)=>k==='m'?")
r("function optSheet(f){","const MHH=()=>{const G=g('goal');return G?`?t=h#${G.s}:${Math.min(G.i,G.b)}`:'?t=h'};\nfunction optSheet(f){")
# الحذف: بيانات الشخص وحده
r("const i=b.dataset.x;Object.keys(K).forEach(","const i=b.dataset.x;try{window.KP.del(i)}catch(e){}Object.keys(K).forEach(")
css='.whr{display:flex;gap:10px;overflow-x:auto;padding:6px 4px 10px;margin:0 0 8px;scrollbar-width:none;justify-content:safe center}.whr button{flex:none;width:92px;padding:6px 4px 4px;border:3px solid transparent;border-radius:22px;background:var(--paper);box-shadow:0 3px 0 #0001;font-size:17px;color:inherit}.whr .kid{display:block;width:52px;height:68px;margin:0 auto}.whr b{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:700}.whr [aria-pressed=true]{border-color:var(--wine);background:#fff}.whr .ad{display:grid;place-items:center;align-content:center;gap:4px;border:2px dashed var(--line);background:none;box-shadow:none}.whr .ad .i{width:30px;height:30px}.whr.in{flex-wrap:wrap;overflow:visible;justify-content:center}.sl small{display:block;font-size:15px;font-weight:400}.sht a.bt{display:block;text-align:center;text-decoration:none;margin-top:8px}'
i=t.index('</style></head>');t=t[:i]+css+t[i:]
open(P,'w',encoding='utf8').write(t);print('ok')
