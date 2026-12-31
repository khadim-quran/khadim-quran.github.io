# مستوى الحفظ وتدرّج الأسئلة في الألعاب. يُشغَّل على مجلد الموقع بعد أي بناء: python3 levels_patch.py <site>
import sys,json,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));P=S+'/kids.html';t=open(P,encoding='utf8').read()
if 'مستوى الحفظ: الأسئلة من محفوظ' in t: sys.exit('already patched')
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
js=open(D+'/hifz.js',encoding='utf8').read();css=open(D+'/hifz.css',encoding='utf8').read()
i=t.index('</style></head>');t=t[:i]+css+t[i:]
r("function games(){view='games';",js+"\nfunction games(){view='games';if(!hzHas(kid()))return hz(()=>go(games));")
# الألعاب
r("${arcCards()}<button class=\"bt gh sel\" id=\"cs\">${T.gs}: <b>${sn(su)}</b></button><div class=\"gg\">",
  "<button class=\"hzb\" id=\"hz\"><span>${HFZ.my}: <b>${hzN(kid())}</b></span><u>${HFZ.ed}</u></button>${arcCards()}<button class=\"tmb tz\" id=\"tz\"><b>${HFZ.z}</b><small>${HFZ.zd}</small></button><div class=\"hzs\">${seg('hzs',g('hzs','h'),[['h',HFZ.h],['s',HFZ.s]])}</div>${g('hzs')==='s'?`<button class=\"bt gh sel\" id=\"cs\">${T.gs}: <b>${sn(su)}</b></button>`:''}<div class=\"gg\">")
r("$('#cs').onclick=()=>go(chs,x=>{s('gs',x);go(games)},T.gs,games);R.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>go(play,b.dataset.g,su));",
  "if($('#cs'))$('#cs').onclick=()=>go(chs,x=>{s('gs',x);go(games)},T.gs,games);const sr=()=>g('hzs')==='s'?su:0;$('#hz').onclick=()=>go(hz,()=>go(games));$('#tz').onclick=()=>go(play,'z',sr());segs(R,(_,v)=>{s('hzs',v);const y=scrollY;games();scrollTo(0,y)});R.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>go(play,b.dataset.g,sr()));")
r("const gname=t=>T.g[t]||X.gm[t][0]","const gname=t=>t==='z'?HFZ.z:T.g[t]||X.gm[t][0]")
r("async function play(t,su){view='play';if(!await need(text))return;","async function play(t,su){view='play';if(!await need(async()=>{await text();await hzMK()}))return;")
r("if(t==='m')return mem(su);if(t==='b')return ball(su);let i=0,st=0;const pic=t==='p',NQ=pic?6:5;","if(t==='m')return mem(su);if(t==='b')return ball(su);let i=0,st=0;const pic=t==='p',NQ=t==='z'?10:pic?6:5;")
r("const q=tryQ(su,(a,b)=>pic?mix(su,a,b):mk(t,su,a,b));","const q=hzQ(pic||t==='z'?'*':t,su)||tryQ(su||hzSu(hzMe(),()=>1),(a,b)=>mix(su||1,a,b));")
r("function ball(su){let rd=0","function ball(s0){const su=s0||hzSu(hzMe(),hzBl);let rd=0");r("return end('b',su,","return end('b',s0,")
m=re.search(r"function mem\(su\)\{.*?\n",t).group(0);n=m.replace("function mem(su){","function mem(s0){const su=s0||hzSu(hzMe(),hzDk);").replace("end('m',su,","end('m',s0,");assert "end('m',s0," in n or print('mem end?',m[:600]);t=t.replace(m,n)
# السؤال: تسجيل النتيجة، وتنبيه المتشابه بعد الإجابة
r("const win=()=>{if(me)inc(miss?'q0':'q1');","const win=()=>{hzR(q,miss);if(q.nt)el.insertAdjacentHTML('beforeend',`<p class=\"hnt\">${q.nt}</p>`);if(me)inc(miss?'q0':'q1');")
r("setTimeout(()=>el.isConnected&&ok(miss),1500)}","setTimeout(()=>el.isConnected&&ok(miss),q.nt?4200:1500)}")
r("class=\"opts${q.t==='w'||q.pl?' sm':''}\"","class=\"opts${q.t==='w'||q.sm||q.pl&&q.t!=='hm'?' sm':''}\"")
r("if(q.pl){rdQ(q,el);","if(q.pl&&q.qq){rdQ(q,el);")
# الألعاب الخفيفة
r("async function arc(t){view='arc';if(!await need(text))return;","async function arc(t){view='arc';if(!await need(async()=>{await text();await hzMK()}))return;")
r("const q=dOn?dNext():tryQ(g('gs')||112,(a,b)=>mix(g('gs')||112,a,b));","const q=(kid().hm==='0'&&Math.random()<.5?null:hzQ('*',0))||dNext();")
# اللعب مع الإخوة: لكل لاعب محفوظه
r("${dOn&&g('tq')==='d'?'':`<button class=\"bt gh\" id=\"cs\">${T.gs}: <b>${sn(su)}</b></button>`}","${dOn&&g('tq')==='d'?'':`<p class=\"msg\">${HFZ.each}</p><div class=\"hzp\">${[...on].map(i=>`<button class=\"hzb\" data-h=\"${i}\"><span>${esc(P[i].n)}: <b>${hzN(hzK(P[i]))}</b></span><u>${HFZ.ed}</u></button>`).join('')}</div>`}")
r("if($('#cs'))$('#cs').onclick=()=>go(chs,x=>{s('gs',x);go(team)},T.gs,team);\n","R.querySelectorAll('[data-h]').forEach(b=>b.onclick=()=>go(hz,()=>{nav++;view='team';dr()},P[+b.dataset.h]));\n")
r("async function tplay(t,su,S){view='tplay';if(!await need(text))return;","async function tplay(t,su,S){view='tplay';if(!await need(async()=>{await text();await hzMK()}))return;const HC=S.map(p=>hzP(hzK(p),p.id)).reduce((a,b)=>hzAnd(a,b));")
r("const C=deck(su,S.length>2?10:8);","const C=deck(hzSu(HC,hzDk),S.length>2?10:8);")
r("for(let i=0;i<5&&!q;i++)q=tryQ(su,(a,b)=>sh(fq(a,b)));q=q||tryQ(su,fq);","if(!q)q=hzQ('*',0,{H:HC},z=>z.o&&z.t!=='hm'&&sh({...z,h:z.h||''}))||hzQ('w',0,{H:HC},z=>1);")
r("dNext():tryQ(su,(a,b)=>mix(su,a,b));if(!q){toast(T.few);return go(team)}R.innerHTML","dNext():hzQ('*',0,S[c]);if(!q){toast(T.few);return go(team)}R.innerHTML")
# الاسم إجباري، والعائلة اختيارية، والعمر حتى 18 فأكثر
r("const n=$('#nn').value.trim(),w=f.w.value,","const n=$('#nn').value.trim();if(!n){toast(HFZ.nm);$('#nn').focus();return}const w=f.w.value,")
r("placeholder=\"${T.name}\" aria-label=\"${T.name}\"><select id=\"na\"","placeholder=\"${HFZ.np}\" aria-label=\"${HFZ.np}\"><select id=\"na\"")
r("Array.from({length:14},(_,i)=>i+4)","Array.from({length:15},(_,i)=>i+4)",2);r("${N(a)} ${X.yrs}</option>","${N(a)}${a===18?'+':''} ${X.yrs}</option>",2)
r("if(b.value){o.ps=+b.value;","if(b.value){o.hm='s';o.ps=+b.value;");r("else{delete o.ps;delete o.pa;pa.value=''","else{if(o.hm==='s')delete o.hm;delete o.ps;delete o.pa;pa.value=''")
r("[P.s1,P.s2,X.s6,P.s3,P.s4,Z.s7,P.s5].map(","[P.s1,P.s2,X.s6,P.s3,P.s4,Z.s7,HFZ.src,P.s5].filter(Boolean).map(")
open(P,'w',encoding='utf8').write(t)
# الدليل
A='بَعْدَ كُلِّ مَرْحَلَةٍ سُؤَالٌ فِي الدِّين.';B='بَعْدَ كُلِّ مَرْحَلَةٍ سُؤَالٌ مِنْ حِفْظِك.\',\'مُسْتَوَى الْحِفْظ: عِنْدَ دُخُولِ الْأَلْعَابِ اخْتَرْ كَمْ جُزْءًا تَحْفَظ، أَوْ حَتَّى أَيِّ سُورَة. تَأْتِي الْأَسْئِلَةُ مِنْ حِفْظِك، وَتَصْعُبُ كُلَّمَا أَحْسَنْت. وَفِي اللَّعِبِ مَعَ الْإِخْوَةِ يُسْأَلُ كُلُّ لَاعِبٍ مِنْ حِفْظِه.'
for f in os.listdir(S):
    if f.endswith('.html'):
        x=open(S+'/'+f,encoding='utf8').read()
        if A in x: open(S+'/'+f,'w',encoding='utf8').write(x.replace(A,B));print('guide',f)
# معاني مخلوف: من بيانات المصحف نفسه [سورة، آية، أول كلمة، عدد الكلمات، المعنى]
h=open(S+'/mushaf.html',encoding='utf8').read();i=h.index('<script id="data" type="application/json">')+42;mk=json.loads(h[i:h.index('</script>',i)])['mk']
TX=json.load(open(S+'/kids/text.json',encoding='utf8'));out=[]
bare=lambda s:re.sub('[\u064b-\u065f\u0670\u06d6-\u06ed\u0640\u08f0-\u08f2 ]','',s)
def words(x):
    o=[]
    for w in re.sub('[۞۩]\\s*','',x).strip().split(' '): o.append(w)
    return o
bad=0
for k,L in mk.items():
    q,a=map(int,k.split(':'));w=words(TX[q-1][a-1])
    for x in L:
        ix,tx,me=x[0],x[1],re.sub(r'^﴿[^﴾]*﴾\s*:\s*','',x[2]).strip()
        n=len(ix)
        if ix!=list(range(ix[0],ix[0]+n)) or '﴿' in me or not 5<=len(me)<=60 or n>4: continue
        c=[ix[0]-1]+[j for j in range(len(w)-n+1)]
        j=next((j for j in c if 0<=j and bare(''.join(w[j:j+n]))==bare(tx)),None)
        if j is None: bad+=1;continue
        out.append([q,a,j,n,re.sub(r'\s+([.،])',r'\1',me).rstrip(' .')])
out=[m for m in out if m[:2]!=[108,2]]
json.dump(out,open(S+'/kids/mk.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));print('mk',len(out),'unmatched',bad)
