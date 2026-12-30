# -*- coding: utf-8 -*-
"""مصحف المتن (الدرة والشاطبية): matn.html يُولَّد من riwayat.html المبني، فيأخذ كل أدوات المصحف وأي تحسين يدخل عليه، وmatn/tasmi.js من tasmi/tasmi.js.
python3 _build/matn/mushaf_build.py <مجلد الموقع>   (من finish.sh بعد كل ترقيعات المصحف). لو تغيّر نص في المصحف يقف هنا بخطأ واضح، ولا يخرج ملف ناقص."""
import sys,re,os,hashlib
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))+'/page/';rd=lambda f:open(f,encoding='utf-8',newline='').read()
t=rd(S+'/riwayat.html')
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
def cut(s,a,b,r=''):
    i=s.index(a);j=s.index(b,i+len(a));return s[:i]+r+s[j:]
# ---- الرأس
t=re.sub(r'<!--og2-->.*?<!--/og2-->','',t,flags=re.S);t=sub(t,'<title>مصاحف الروايات · خادم القرآن الكريم</title>','<title>المتون · خادم القرآن الكريم</title>')
t=cut(t,"(()=>{try{const K='khadim-lang'",'</script>')
# ---- البيانات
t=cut(t,'// مصاحف الروايات: نفس مصحف حفص','</script>',rd(H+'data.js').replace('/*mcol*/\n',rd(H+'colors.js')))
t=re.sub(r'(<script type="text/plain" class="rwx" id="rw1">).*?</script>',lambda m:m[1]+rd(H+'layer.js')+rd(H+'open.js')+'</script>',t,count=1,flags=re.S)
t=re.sub(r'\n/\* ألوان الخلاف مع حفص \*/.*?(?=</style>)','',t,flags=re.S)
# ---- الصوت: لا صوت للمصحف هنا ولا خياراته. الزر يفتح listen في layer.js
t=cut(t,"const url=x=>'https://everyayah.com","function play(","const url=()=>'';\n")
t=cut(t," if('mediaSession'in navigator&&window.MediaMetadata)","\nA.onended","}")
t=cut(t,"if('mediaSession'in navigator)for(const[k,f]of","$('b-au').onclick=listen;","");t=sub(t,"$('b-au').onclick=listen;","$('b-au').onclick=()=>listen();")
t=re.sub(r"function listenQ\(i\)\{.*?\n(?=function rec)","const listenQ=()=>listen();\n",t,count=1,flags=re.S)
t=sub(t,"زر الصوت تحت الآية: الشيخ الحصري (يحتاج إلى الإنترنت).","التسجيل الصوتي للمتن قريبًا.");t=sub(t,"وضغطة مطولة = الحصري","وضغطة مطولة = الخيارات")
t=sub(t,"من زر «استماع» اختر: الصفحة، أو ربعًا، أو أكثر، أو السورة كاملة، وكم مرة تتكرر.","التسجيل الصوتي قريبًا.")
t=cut(t,"['زر الألوان يعرض المصحف بالألوان أو بدونها.'","]],","['زر «الألوان» يفتح ألوان المتن: القراء ورموزهم بالأحمر كالمطبوع، أو ألوان الشيخ، وكل لون تشغّله أو توقفه وحده.','«ألوان العلامات» من زر «المزيد» لإظهار علاماتك وأخطائك أو إخفائها.'")
# ---- زر الألوان: ألوان المتن. وعلامات الطالب من «المزيد» ثم «ألوان العلامات»
t=sub(t,"pb.setAttribute('aria-pressed',!plain);$('pbl').textContent=plain?L.c0:L.c1;","$('pbl').textContent='الألوان';");t=sub(t,"pb.onclick=()=>setPl(!plain,1);","pb.onclick=()=>khMC();mcDots();")
# ---- الصفحة
t=re.sub(r'const FO=\[\[0,40956\].*?\n(?=async function pageFont)','const FO=null;\n',t,count=1,flags=re.S)
t=sub(t,"SN=n=>'سورة '+NM[n-1];","SN=n=>MNM;")
t=sub(t,"const few=p<3,","const few=false,")
t=cut(t,"h.innerHTML=`<span>الجزء ","c[0].remove()","{const e=D.rub.reduce((m,x,i)=>x[3]===p?i:m,-1),q=r!==e&&e>=0&&D.rub[r][3]!==p&&D.pages[p][0][0][2]===D.rub[r+1]?.[1]?r+1:r,B=D.pages[p],a=B[0][0][2],z=B.at(-1)[0][2];h.innerHTML=`<span>${esc(babN(q))}</span><span class=\"mrv\">تحت المراجعة</span><span>${a===z?'البيت '+AR(a):'الأبيات '+AR(a)+' – '+AR(z)}</span>`}")
t=sub(t,"if(p>2)D.rub.forEach((x,i)=>{if(x[3]!==p||!i)return;","D.rub.forEach((x,i)=>{if(x[3]!==p)return;")
t=sub(t,"b.className='m2b'+(i%4?'':' h');b.innerHTML=(i%8?'':`<span>الجزء ${A0(i/8+1)}</span>`)+`<span>${['','ربع ','نصف ','ثلاثة أرباع '][i%4]}الحزب</span><b>${A0(Math.floor(i/4)+1)}</b>`;","b.className='m2b';b.setAttribute('aria-label',babN(i));b.innerHTML=`<span>الباب</span><b>${A0(i+1)}</b>`;")
t=sub(t,"jt='الجُزۡءُ '+JN[ju],st='سُورَةُ '+D.names[s-1];","jt=babN(ri),st=MNM;")
t=sub(t,"'🅰'","",0)
t=sub(t,"`${SN(s)}<small>الجزء ${JU[Math.floor(r/8)+1]} · الحزب ${AR(Math.floor(r/4)+1)} · صفحة ${AR(cur)}</small>`","`${SN(s)}<small>${esc(babN(r))} · صفحة ${AR(cur)}</small>`")
t=sub(t,"slot.innerHTML='<div class=\"wt\">تعذّر تحميل الصفحة '","slot.innerHTML='<div class=\"wt\">تعذّر تحميل الصفحة '")
# قائمة الضغط المطوّل
t=sub(t,"I.filter(i=>!'tqfe'.includes(i[0]))","[['r','سمّع من هنا','M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.500 21h7','✓'],['b','الباب','M5 4h14v16l-7-4-7 4z','✓']].concat(I.filter(i=>i[0]==='n'))")
t=sub(t,"<small>${i[3]||'&nbsp;'}</small></button>`).join('')}</div>`;\n M.hidden=false","<small>${'rb'.includes(i[0])?'&nbsp;':i[3]||'&nbsp;'}</small></button>`).join('')}</div>`;\n M.hidden=false")
t=sub(t,"if(g==='l')play([[s,a]],1,'');else if(g==='m')tafsir(s,a,k);","if(g==='r')khMatn.ask(a);else if(g==='b')KMrub(rubOf(s,a));")
# الفهرس
t=cut(t,"let ixT='s';function index(){","$('b-ix').onclick=index;",r"""let ixT='s';function index(){
 open_(`<h2>الفهرس</h2><div class="row" style="justify-content:center">${[['s','الأبواب'],['n','ملاحظاتي']].map(x=>`<button class="b" data-t="${x[0]}" aria-pressed="${ixT===x[0]}">${x[1]}</button>`).join('')}</div><div class="row" style="flex-wrap:nowrap"><input class="nt" id="pg" aria-label="رقم البيت أو اسم الباب" placeholder="رقم البيت أو اسم الباب"><button class="b p" id="pgo">انتقل</button></div><div id="il"></div>`);
 const S=$('sh'),nz=x=>x.replace(/[\u064b-\u065f]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي'),toN=x=>+x.replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)),now=rubOf(...firstStart(cur));
 const my=()=>{const L=[];for(const k in notes){const[s,a]=k.split(':');L.push([+s,+a,notes[k]])}for(const k in mine){const[s,a]=k.split(':');L.push([+s,+a,'خطأ'+(mine[k].n?': '+mine[k].n:'')])}
  return(L.sort((x,y)=>cmpA(x,y)).map(x=>`<button class="li" data-y="${x[1]}"><span>✎</span><span>${esc(x[2])}</span><span class="sm">البيت ${AR(x[1])}</span></button>`).join('')||'<p class="sm" style="text-align:center">لم تكتب ملاحظات بعد. من زر «القلم» اختر «ملاحظة» واضغط على أي بيت.</p>')+'<div class="row"><button class="b" id="bkp">حفظ نسخة احتياطية</button><label class="b" style="display:flex;align-items:center;cursor:pointer">استرجاع نسخة<input type="file" id="rst" accept=".json,application/json" hidden></label></div><p class="sm">ملاحظاتك محفوظة على هذا الجهاز وحده. النسخة الاحتياطية تنقلها إلى جهاز آخر.</p>'};
 const fill=f=>{if(ixT==='n'&&!f){$('il').innerHTML=my();$('bkp').onclick=backup;$('rst').onchange=e=>e.target.files[0]&&restore(e.target.files[0])}else $('il').innerHTML=D.rub.map((r,i)=>f&&!nz(r[2]).includes(nz(f))?'':`<button class="li" data-y="${r[1]}"${i===now?' aria-current="true"':''}><span>${AR(i+1)}</span><span>${esc(r[2])}${window.KMdn?KMdn(i):''}</span><span class="sm">${babR(i)}</span></button>`).join('')||'<p class="sm" style="text-align:center">لا يوجد باب بهذا الاسم.</p>';
  S.querySelectorAll('[data-y]').forEach(b=>b.onclick=()=>{shut();goA('1:'+b.dataset.y)});const c=S.querySelector('[aria-current]');if(c&&!f)setTimeout(()=>c.scrollIntoView({block:'center'}),0)};fill('');
 S.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{ixT=b.dataset.t;index()});
 $('pg').oninput=e=>fill(toN(e.target.value)>0?'':e.target.value.trim());$('pgo').onclick=()=>{const n=toN($('pg').value);if(n>=1&&n<=D.cnt[0]){shut();goA('1:'+n)}else{const f=S.querySelector('#il [data-y]');f&&f.click()}};$('pg').onkeydown=e=>{if(e.key==='Enter')$('pgo').click()}}
""")
t=sub(t,"${[...'em'].map(t=>","${[...'e'].map(t=>")
t=sub(t,"خطأ الحفظ والتجويد والوقف تظهر بتظليل خفيف وخط تحت الكلمة، والمعنى بخط أزرق فقط، ليبقى نص المصحف واضحًا كما هو.","الكلمة التي أخطأت فيها تظهر بتظليل أحمر خفيف. وألوان المتن نفسه من زر «الألوان».")
t=sub(t,"<h2>شكل المصحف</h2>","<h2>شكل الصفحة</h2>")
t=cut(t,'<p class="sm" style="text-align:center">الإطارات من طبعات',"`);\n $('sh').querySelectorAll('[data-pp]')",'<p class="sm" style="text-align:center">الإطار وحده يتغيّر، والصفحة نسخة الشيخ كما هي.</p>')
t=t.replace("'ملاحظاتي على المصحف.json'","'ملاحظاتي على '+MNM+'.json'");n=t.count('JSON.stringify({khadim:1,');assert n==2;t=t.replace('JSON.stringify({khadim:1,','JSON.stringify({khadim:1,matn:RIW,')
n=t.count('if(!o.khadim)');assert n>=1;t=t.replace('if(!o.khadim)','if(!o.khadim||o.matn!==RIW)')
t=sub(t,"واضغط على أي آية لتكتب","واضغط على أي بيت لتكتب",0);t=t.replace('اضغط على أي آية لتكتب ملاحظتك عليها','اضغط على أي بيت لتكتب ملاحظتك عليه')
# ---- الألوان وإظهار الأزرار
for a,b in(('المصحف الآن بدون ألوان. اضغط الزر نفسه لترجع الألوان','أُخفيت علاماتك. اضغط الزر نفسه لترجع'),('المصحف الآن بالألوان','ظهرت علاماتك')): t=t.replace(a,b)
t=t.replace('ولمعنى الكلمة وتفسير الآية: اضغط مطوّلًا على الآية.','ولخيارات البيت: اضغط عليه مطوّلًا.')
t=sub(t,"ar:{c1:'بالألوان',c0:'بدون ألوان',key:'شرح الألوان'","ar:{c1:'علاماتي',c0:'بلا علامات',key:'ألوان العلامات'");t=sub(t,"ky:'شرح الألوان'","ky:'ألوان العلامات'")
t=sub(t,"mc:'ألوان المصحف'","mc:'علاماتي على الصفحة'");t=t.replace('مثل ورق المصحف','مثل الورق').replace("sh:'شكل المصحف'","sh:'شكل الصفحة'")
# ---- مواضع القراءة والحفظ والمراجعة
t=sub(t,"${NM.map((x,i)=>`<option value=\"${i+1}\"${i+1===F[0]?' selected':''}>${n2(i+1)}. ${x}</option>`).join('')}","${D.rub.map((x,i)=>`<option value=\"${x[1]}\"${i===rubOf(...F)?' selected':''}>${n2(i+1)}. ${x[2]}</option>`).join('')}")
t=sub(t,"S.querySelector('#tq-s').onchange=()=>S.querySelector('#tq-a').value=n2(1);","S.querySelector('#tq-s').onchange=e=>S.querySelector('#tq-a').value=n2(e.target.value);")
t=sub(t,"const s=+S.querySelector('#tq-s').value,a=Math.max(1,","const s=1,a=Math.max(1,")
t=sub(t,"where:'أين وصلت في',s:'السورة',a:'الآية'","where:'أين وصلت في',s:'الباب',a:'البيت'")
t=sub(t,"`<h2>${T.s}</h2><h3>${T.l}</h3>${lang()}<h3>${T.f}</h3>","`<h2>${T.s}</h2><h3>${T.f}</h3>")
t=t.replace("ar:['سُمك خط القرآن'","ar:['سُمك الخط'").replace('ظل منتصف المصحف، كأنه كتاب مفتوح','ظل منتصف الصفحتين، كأنه كتاب مفتوح')
# ---- الشريط العلوي و«المزيد»
t=sub(t,'''${(me==='ar'?'<i class="rwp">رواية </i>':'')+N[R][0]}''',"${N[R][0]}");t=sub(t,"{ar:{h:'اختر الرواية'","{ar:{h:'اختر المتن'");t=t.replace('ابحث عن آية أو سورة','ابحث عن بيت أو باب')
t=sub(t,"${X.pg} ${AR(cur)} · ${X.hz} ${AR(Math.floor(r/4)+1)} · ${X.q[r%4]}</small>","${X.pg} ${AR(cur)} · ${esc(babN(r))}</small>")
t=sub(t,"ar:['علامة بداية الربع','وسام في هامش الصفحة، وشريط ذهبي عند أول كلمة','ربع','الحزب']","ar:['علامة بداية الباب','وسام في هامش الصفحة، وشريط ذهبي عند أول بيت','أول','الباب']")
t=sub(t,"if(typeof RIW!=='undefined')q.set('r',RIW);q.set('t',c);","q.set('m',RIW);q.set('t',c);")
t=sub(t,"s:SN(first(cur)[0]),r:typeof RIW!=='undefined'?(g('b-rw').querySelector('b')||{}).textContent:''","s:SN(1),r:babN(rubOf(...firstStart(cur)))")
# ---- وسام الباب: التسميع والاختبار والحفظ والخريطة
i=t.index('// وسام الربع يعمل');j=t.index('/*m2j1*/',i);r=t[i:j]
for a,b in(("rp:'مرات التكرار'","rp:'مرات التكرار'"),("tm:'سمّع الربع من حفظك'","tm:'سمّع الباب من حفظك'"),("tm2:'تُخفى الآيات، وينبهك البرنامج عند الخطأ'","tm2:'تُخفى الأبيات، وينبهك البرنامج عند الخطأ'"),("ts:'اختبر نفسك في الربع'","ts:'اختبر نفسك في الباب'"),("ts2:'اقرأ الآية، واختر التي بعدها'","ts2:'اقرأ البيت، واختر الذي بعده'"),("dn:'أتممت حفظ هذا الربع'","dn:'أتممت حفظ هذا الباب'"),("cn:'الأرباع المحفوظة:'","cn:'الأبواب المحفوظة:'"),("q:'ما الآية التي بعدها؟'","q:'ما البيت الذي بعده؟'"),("no:'هذه هي الآية التالية'","no:'هذا هو البيت التالي'"),("r1:'ما شاء الله، ربعك ثابت'","r1:'ما شاء الله، حفظك ثابت'"),("pc:'من المصحف'","pc:'من أبيات المتن'"),("hp:'اضغط على أي ربع لتفتحه، أو على رقم الجزء لتعلّمه كاملًا'","hp:'اضغط على أي باب لتفتحه، فتسمّعه أو تختبر نفسك فيه أو تعلّمه محفوظًا.'"),
 ("ttl=i=>`${X.n[i%4]} ${AR(Math.floor(i/4)+1)}`","ttl=i=>esc(babN(i))"),("h=HF?Object.values(LS.g('smch',{})):[]","h=Object.values(LS.g('smch',{}))"),
 ("<p class=\"rbf\">${nmA(r)} ${X.to} ${nmA(e)}</p>${row('ls',X.ls,X.ls2)}${HF&&window.khTasmi?","<p class=\"rbf\">${babR(i)} · ${byt(babV(i))}</p>${window.khTasmi?"),
 ("${row('ts',X.ts,X.ts2)}","${babV(i)>2?row('ts',X.ts,X.ts2):''}"),
 ("function rec(i){shut();anc=null;go(D.rub[i][3],false);paint();khTasmi.mode('t');g('smcom').click()}","function rec(i){khMatn.start([1,D.rub[i][1],babE(i)])}"),
 ("const all=ok===Q.length","const all=ok===Q.length")): r=sub(r,a,b)
r=cut(r,"<p class=\"mpn\"><b>","<span class=\"mpb\">","<p class=\"mpn\"><b>${AR(K.length)}</b><small>${X.of} ${AR(N)} بابًا</small><em>${AR(Math.round(vk*1000/D.cnt[0])/10)}% ${Y.pc}</em></p>")
r=sub(r,'style="width:${K.length*100/N}%"','style="width:${vk*100/D.cnt[0]}%"')
r=cut(r,'<div class="mpg">','<p class="mpl">','<div class="mpb2">${D.rub.map((_,i)=>sq(i)).join(\'\')}</div>')
r=sub(r,'aria-label="${esc(t)}">${i%4?\'\':AR(i/4+1)}</button>`}','aria-label="${esc(t)}"><b>${AR(i+1)}</b><span>${ttl(i)}</span><small>${k?rel(A[i]):byt(babV(i))}</small></button>`}')
r=sub(r,"let o=-1;K.forEach(","const vk=K.reduce((n,i)=>n+babV(i),0);let o=-1;K.forEach(")
r=cut(r,"// ---- الضبط: علامة السجدة","window.KMrub=sheet")
t=t[:i]+r+t[j:]
# ---- البحث
for a,b in(("t:'البحث في المصحف',ph:'آية أو سورة أو صفحة'","t:'البحث في المتن',ph:'كلمات من البيت، أو رقمه، أو اسم باب'"),("a:'آية',go:'انتقل إلى'","a:'بيت',go:'انتقل إلى'"),("eg4:'اصبروا وصابروا',c:['الكل','هذه السورة','هذا الجزء']","eg4:{durrah:'وبالسين طب',shatibiyyah:'بدأت ببسم الله',tayyibah:'بسمل بين السورتين'}[RIW],c:['الكل','هذا الباب']"),("n:n=>n===1?'في آية واحدة':n===2?'في آيتين':n<11?'في '+n+' آيات':'في '+n+' آية'","n:n=>'في '+(n===1?'بيت واحد':n===2?'بيتين':byt(n))"),("w1:'مواضع تشبه هذه الآية'","w1:'أبيات تشبه هذا البيت'"),("w0:'لا يشبهها موضع آخر","w0:'لا يشبهه بيت آخر"),
 ("const place=(s,a)=>NM[s-1]+(a?' · '+T.a+' '+a:'')","const place=(s,a)=>'البيت '+a"),
 ("c:SN(first(n)[0])})","c:babN(rubOf(...firstStart(n)))})"),
 ("const n=+m[1];P(n);Z(n,8,30,T.j);Z(n,4,60,T.h);Y(cs,n)}","const n=+m[1];Y(1,n);P(n)}"),
 ("Z(+m[2],8,30,T.j);","0;"),("Z(+m[2],4,60,T.h);","0;"),("/^(ايه|الايه|ayah|verse|ايت)\\s*(\\d+)$/","/^(بيت|البيت)\\s*(\\d+)$/"),
 ("replace(/^(سوره|surah|sura|سورت)\\s+/,'')","replace(/^(باب|سوره)\\s+/,'')"),
 ("NM.map((x,i)=>[nz(x),i+1]).filter(([x])=>x.startsWith(s)||f(x).startsWith(s)||f(x).startsWith(f(s))&&f(s).length>1);A.sort((x,y)=>(nz(NM[y[1]-1])===s)-(nz(NM[x[1]-1])===s));A.slice(0,m?3:4).forEach(([,i])=>m?Y(i,+m[2]):o.push({ay:i+':1',b:SN(i),c:T.p+' '+ap[i+':1']}))","D.rub.map((x,i)=>[nz(x[2]),i]).filter(([x])=>x.includes(s)||x.includes(f(s))&&f(s).length>2);A.slice(0,6).forEach(([,i])=>o.push({ay:'1:'+D.rub[i][1],b:babN(i),c:babR(i)}))"),
 ("<small><b>${es(NM[v.s-1])}</b> · ${T.a} ${v.a} · ${T.p} ${v.p}","<small><b>البيت ${v.a}</b> · ${es(babN(v.r))} · ${T.p} ${v.p}"),
 ("const cs=first(cur)[0],cj=Math.floor(J(cur)/8);return[()=>1,x=>x.v.s===cs,x=>Math.floor(x.v.r/8)===cj]","const cj=J(cur);return[()=>1,x=>x.v.r===cj]"),
 ("[NM[cs-1]+' '+Math.min(D.cnt[cs-1],5),T.p+' 50',T.j+' 30',T.eg4]","['بيت 50','صفحة 10',{durrah:'النساء',shatibiyyah:'الراءات',tayyibah:'الراءات'}[RIW],T.eg4]"),
 ("T.p+' '+p+' · '+T.j+' '+(Math.floor(r/8)+1)","T.p+' '+p+' · '+babN(r)")): t=sub(t,a,b)
t=t.replace('﴿${W}﴾','${W}').replace("﴿${v.w.slice(0,24).map(es).join(' ')}${v.w.length>24?' …':''}﴾","${v.w.map(es).join(' ')}")
# ---- الحساب والعدّاد وشريط التقدم
t=sub(t,"khVisit(/mushaf/.test(location.pathname)?'mushaf':/kids/.test(location.pathname)?'kids':'home')","khVisit('mutun')")
t=sub(t,"PG={\"ar\":\"riwayat.html\",\"en\":\"riwayat-en.html\",\"fr\":\"riwayat-fr.html\",\"id\":\"riwayat-id.html\",\"ur\":\"riwayat-ur.html\"},CID","PG={ar:'matn.html'},CID")
t=sub(t,'["صفحة {p} من 604"','["صفحة {p} من @"');t=sub(t,"rw=/riwayat/.test(location.pathname)","rw=0");t=sub(t,"J(rw?'khadim-mushaf-'+w.r+'~trk':'khadim-mushaf-trk')","J('khadim-mushaf-'+RIW+'~trk')");t=sub(t,"let v=p/604;if(c==='h'){","let v=p/NP;if(0){");t=sub(t,"T[0].replace('{p}',p)","T[0].replace('{p}',p).replace('@',NP)")
# ---- التحميل: ملف المتن، ثم المصحف، ثم التسميع
t=sub(t,"fetch(`riwayat/${RIW}.json`)","fetch(`matn/${RIW}.json`)");t=t.replace('جارٍ فتح المصحف…','جارٍ فتح المتن…').replace('تعذّر فتح المصحف. تأكد من الإنترنت.','تعذّر فتح المتن. تأكد من الإنترنت.')
t=sub(t,'if(document.readyState==="complete")dispatchEvent(new Event("load"))','await new Promise(r=>{const x=document.createElement("script");x.src="matn/tasmi.js?v=@@";x.onload=x.onerror=r;document.body.append(x)});if(document.readyState==="complete")dispatchEvent(new Event("load"))')
# ---- تسميع المتن
k=rd(S+'/tasmi/tasmi.js')
k=re.sub(r"\nen:\{du:.*?\},T=L\[LN\]\|\|L\.ar;","\n},T=L.ar;",k,count=1,flags=re.S)
for a,b in(("h:'تسميع القرآن',pg:'هذه الصفحة',rb:'هذا الربع',su:'السورة كلها',s:'السورة',f:'من الآية',o:'إلى الآية',hd:'أخفِ الآيات، وتظهر كل كلمة عندما أقرؤها'","h:'التسميع من حفظك',hd:'أخفِ الأبيات، وتظهر كل كلمة عندما أقرؤها'"),("mk:'علّم أخطائي على المصحف'","mk:'علّم أخطائي على صفحات المتن'"),("smk:'أظهر أخطائي على المصحف'","smk:'أظهر أخطائي على صفحات المتن'"),('go2:"اقرأ من أي موضع، وسأفتحه لك"','go2:"اقرأ من أي بيت، وسأفتحه لك"'),
 ("يُحمَّل ملف التعرف على التلاوة","يُحمَّل ملف التعرف على القراءة، وهو نفسه ملف المصحف"),("التسميع يتابع الحفظ ولا يحكم على التجويد، ولا يغني عن القراءة على شيخ. ميزة تجريبية: قد تخطئ مع القراءة السريعة جدًّا أو أصوات الأطفال أو الضوضاء.","التسميع يتابع الحفظ، ولا يغني عن القراءة على شيخ. ميزة تجريبية: قد تخطئ مع القراءة السريعة جدًّا أو الإنشاد الممدود أو الضوضاء."),
 ("'آيات متروكة'","'أبيات متروكة'"),("a:'آية',sh:","a:'بيت',sh:"),("ab:'اختر آية النهاية بعد آية البداية',",""),("ac:'آيات'","ac:'أبيات'"),("cl:'المصحف',tm:'اضغط على الموضع لتراه في المصحف',md:'عُلِّمت على المصحف باللون الأحمر، وتُزال بالضغط المطوّل على الكلمة ثم «الأخطاء».'","tm:'اضغط على الموضع لتراه في صفحته',md:'عُلِّمت على الصفحة باللون الأحمر، وتُزال من أداة «خطأ» في القلم'"),
 ("ar:{in:'انتقلت إلى ',ot:'دخلت في موضع آخر. ',bk:'ارجع إلى ',sk:'تركت آية. ',nc:'لم تُكمل الآية. ',rg:'اقرأ من الآيات المختارة: '}","ar:{in:'انتقلت إلى ',ot:'دخلت في موضع آخر. ',bk:'ارجع إلى ',sk:'تركت بيتًا. ',nc:'لم تُكمل البيت. ',rg:'ابدأ من '}"),
 ("nm=(s,a)=>NM[s-1]+' '+AR(a),rng=(x,y)=>x[0]===y[0]?NM[x[0]-1]+' '+AR(x[1])+(x[1]===y[1]?'':' – '+AR(y[1])):nm(...x)+' – '+nm(...y)","nm=(s,a)=>'البيت '+AR(a),rng=(x,y)=>x[1]===y[1]?nm(...x):'الأبيات '+AR(x[1])+' – '+AR(y[1])"),
 ("let md=(V().o||{}).md||'t'","let md='t'"),("if(md==='t')return openT();","return khMatn.ask();"),("[['t',MIC,T.t,T.O[4]],['l',SPK,T.O[0],T.O[3]]].map","[['t',MIC,T.t,T.O[4]]].map"),
 ("telemetry:false,signal:A.signal","telemetry:false,reference:await REF,signal:A.signal"),
 ("const micE=","const REF=fetch(`matn/${RIW}-ref.json`).then(r=>{if(!r.ok)throw 0;return r.json()});REF.catch(()=>{});\nconst micE="),
 ("const words=()=>{if(TX)return;TX={};fetch('kids/text.json').then(r=>r.json()).then(j=>j.forEach((s,k)=>s.forEach((a,n)=>{const w=a.split(' ').filter(x=>/[\\u0621-\\u064a\\u0671]/.test(x)).map(x=>x.normalize('NFC').replace(/[^\\u0621-\\u064a\\u0671]/g,'')),f=ax(k+1,n+1);if(f!==undefined&&lastOf(k+1,n+1)-f+1===w.length)w.forEach((x,i)=>TX[f+i]=x)}))).catch(()=>{TX=null})}","const words=()=>{if(!TX)TX=WL.map(w=>WG[w[0]+':'+w[1]+':'+w[2]][0].normalize('NFC').replace(/[^\\u0621-\\u064a\\u0671]/g,''))}"),
 ("const rng_=()=>{const K=window.khKid&&khKid.rng&&khKid.rng();return","const rng_=()=>{const K=window.MTR;return"),("const G2=()=>{const K=window.khKid&&khKid.rng&&khKid.rng();return","const G2=()=>{const K=window.MTR;return"),
 ("{const K=x.cu>=0&&rng_();if(K&&","{const K=x.cu>=0&&(rng_()||[0,WL.length-1]);if(K&&"),
 ("function close(){const x=X;X=null;","function close(){const x=X;X=null;x.cu>=0&&rng_()&&x.cu>=rng_()[1]-2?khMatn.done():window.MTR=null;"),
 ("font-family:P${WL[g.i][4]};font-size:25px","font-family:RW;font-size:22px"),
 ("const pre=v=>document.body.classList.toggle('smcpre',v);","const hid=v=>{document.body.classList.toggle('mhid',!!v);if(v)document.querySelectorAll('.mib[data-b]').forEach(e=>{e.src=e.dataset.b;delete e.dataset.b})},pre=v=>{document.body.classList.toggle('smcpre',v);hid(v||X&&X.hide)};"),
 ("const redo=()=>{decoAll();","const redo=()=>{hid(X&&X.hide);decoAll();"),("if(X)dress(r)};","if(X){hid(X.hide);dress(r)}};"),("document.body.classList.remove('smc');orb","document.body.classList.remove('smc','mhid');orb"),
 ("window.khTasmi={","window.khTasmi={open:openT,")): k=sub(k,a,b)
k=k.replace("x.cu>=rng_()[1]-2?khMatn.done():window.MTR=null;","x.cu>=rng_()[1]-2?khMatn.done():(window.MTR=null);")
k=re.sub(r",(en|ur|fr|id):\{in:.*?(?=\}\[LN\])",'',k,count=1,flags=re.S);k=k.replace("rg:'ابدأ من '}[LN]","rg:'ابدأ من '}}[LN]") if "rg:'ابدأ من '}[LN]" in k else k
k=k.replace("// التسميع بالصوت (حفص)","// مولَّد من tasmi/tasmi.js بـ _build/matn/mushaf_build.py: لا يُعدَّل بيد\n// تسميع المتن بالصوت",1)+'\n'+rd(H+'tasmi.js')
k+="if(!document.getElementById('mbd1'))document.body.insertAdjacentHTML('beforeend','<svg width=\"0\" height=\"0\" style=\"position:absolute\" aria-hidden=\"true\"><filter id=\"mbd1\"><feMorphology operator=\"erode\" radius=\".28\"/></filter><filter id=\"mbd2\"><feMorphology operator=\"erode\" radius=\".55\"/></filter></svg>');\n"
open(S+'/matn/tasmi.js','w',encoding='utf-8',newline='').write(k)
t=sub(t,'tasmi.js?v=@@','tasmi.js?v='+hashlib.md5(k.encode()).hexdigest()[:8])
# ---- شكل الكتاب الأصلي هو الافتراضي، والبداية من الصفحة اليسرى كالمطبوع، وأمامها صفحة الافتتاح (page/open.js)
t=sub(t,"paper=LS.g('paper','green')","paper=LS.g('mpaper',LS.g('paper','')==='night'?'night':'kt')");t=sub(t,"LS.s('paper',paper)","LS.s('mpaper',paper)")
t=sub(t,"big=LS.g('big',0)","big=LS.g('mbig',matchMedia('(hover:hover) and (pointer:fine)').matches?1:0)");t=sub(t,"LS.s('big',big)","LS.s('mbig',big)") # الكمبيوتر يفتح على صفحتين ولو كانت الشاشة قصيرة
t=sub(t,'<script src="riwayat/img.js','<script>window.LKM=1</script><script src="riwayat/img.js')
t=sub(t,"const i=two?Math.floor((p-1)/2)*2:p-1,w=","const i=two?Math.floor(p/2)*2:p-1,w=")
t=sub(t,"i=Math.round(-book.scrollLeft/w)+1;if(two?Math.floor((i-1)/2)!==Math.floor((cur-1)/2):i!==cur)","i=Math.round(-book.scrollLeft/w)+(two?0:1);if(two?Math.floor(i/2)!==Math.floor(cur/2):i!==cur)")
t=sub(t,"two?Math.floor((p-1)/2)===Math.floor((cur-1)/2):p===cur","two?Math.floor(p/2)===Math.floor(cur/2):p===cur",t.count("two?Math.floor((p-1)/2)===Math.floor((cur-1)/2):p===cur"))
t=sub(t,"two?[Math.floor((cur-1)/2)*2+1,Math.floor((cur-1)/2)*2+2]:[cur]","two?[Math.floor(cur/2)*2,Math.floor(cur/2)*2+1].filter(p=>p>0&&p<=NP):[cur]")
t=sub(t,"const i=two?Math.floor((cur-1)/2)*2:cur-1","const i=two?Math.floor(cur/2)*2-1:cur-1",2)
t=sub(t,"const base=p=>two?Math.floor((p-1)/2)*2+1:p;","const base=p=>two?Math.floor(p/2)*2:p,SL=p=>p>0&&p<=NP?book.children[p-1]:p===0&&two?book.lastElementChild:null;")
t=sub(t,"const s=book.children[p-1],g=s&&s.querySelector('.page');if(!g)return null;","const s=SL(p),g=s&&s.querySelector('.page');if(!g)return null;")
t=sub(t,"const p=+d.dataset.w,s=book.children[p-1]","const p=+d.dataset.w,s=SL(p)");t=sub(t,"(two&&p%2?book","(two&&p%2===0?book");t=sub(t,"const gs=p&&book.children[p-1]","const gs=SL(p)")
t=sub(t,"'pt-pb '+(p%2?'r':'l')","'pt-pb '+(p%2?'l':'r')");t=sub(t,"!two&&(cur%2?d>0&&cur<NP:d<0)","!two&&(cur%2?d<0&&cur>1:d>0&&cur<NP)")
t=sub(t,"if(n<1||n>NP)return null;","if(n<(two?0:1)||n>NP)return null;");t=sub(t,"d.className='slot '+(p%2?'r':'l')","d.className='slot '+(p%2?'l':'r')")
t=sub(t,"rt=p%2,",'rt=(p+1)%2,',2)
assert '(cur-1)/2)' not in t and '(p-1)/2)' not in t
h=hashlib.md5(open(S+'/tasmi/tasmi.css','rb').read()).hexdigest()[:8]
t=sub(t,'</body></html>',f'<link rel="stylesheet" href="tasmi/tasmi.css?v={h}"><style>{rd(H+"page.css")}</style></body></html>')
open(S+'/matn.html','w',encoding='utf-8',newline='').write(t);print('matn.html',len(t),'tasmi',len(k))
