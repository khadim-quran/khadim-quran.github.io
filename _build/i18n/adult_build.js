// صفحات الكبار بالفرنسية والإندونيسية: تتولّد من en.html وmushaf-en.html وriwayat-en.html
// node _build/i18n/adult_build.js . [--missing]   آخر أداة بعد أي تعديل في الصفحات الإنجليزية. لا تُعدَّل fr.html وid.html وأخواتها باليد
// الترجمة: adult.json ثم dict.json: {النص الإنجليزي: [فرنسي، إندونيسي]}. الأسئلة في questions.json
const fs=require('fs'),path=require('path'),req=m=>{try{return require(m)}catch(e){return require('/home/claude/i18n/node_modules/'+m)}},ac=req('acorn'),wk=req('acorn-walk');
const S=process.argv[2],J=f=>JSON.parse(fs.readFileSync(path.join(__dirname,f),'utf8')),D={...J('dict.json'),...J('adult.json')};
const miss=new Map(),Q=String.fromCharCode(160);
const fine=(s,k)=>k?s:s.replace(/ ([:;?!»])/g,Q+'$1').replace(/« /g,'«'+Q);
const code=t=>/[{}=]|=>|^#|^\.[a-z]|^--|https?:|\.(html|js|css|json|webp|png|jpg|svg|webmanifest)$|^khadim-|^data:|^M[\d.]|^[a-z]+[A-Z]|^[A-Z_]+$|\bpx\b|var\(|^[a-z][\w\-.]*$/.test(t);
const NM={fr:'Français',id:'Indonesia'};
function segs(s){const o=[];const push=(a,b)=>{let t=s.slice(a,b);const l=t.match(/^[\s«»“”·:]*/)[0].length;t=t.slice(l);a+=l;t=t.replace(/\s+$/,'');if(t&&/[A-Za-z]{2}/.test(t))o.push([a,a+t.length,t])};
 if(!/[<>]/.test(s)&&!/="/.test(s)){push(0,s.length);return o}
 let i=0;const f=s.search(/[<>]/);if(f>=0&&s[f]==='>')i=f+1;else if(f<0)i=s.length;
 while(i<s.length){const j=s.indexOf('<',i);push(i,j<0?s.length:j);if(j<0)break;const k=s.indexOf('>',j);if(k<0)break;i=k+1}
 for(const m of s.matchAll(/(?:aria-label|placeholder|title|alt|content)="([^"<>]*)/g))push(m.index+m[0].length-m[1].length,m.index+m[0].length);
 return o.sort((a,b)=>a[0]-b[0])}
const low=t=>/^[a-z]+$/.test(t);
// كلمة صغيرة وحدها قد تكون أمرًا برمجيًا: تُترجم فقط وسط نص ظاهر، أو في مفاتيح معروفة
function tr(s,k,ok){let o='',p=0;for(const[a,b,t]of segs(s)){if(a<p)continue;if(low(t)&&!ok&&!(/[ >]/.test(s[a-1]||'')||/[ <]/.test(s[b]||'')))continue;const y=D[t];if(!y){if(!code(t)&&/[a-z]{2}/.test(t))miss.set(t,(miss.get(t)||0)+1);continue}
  let r=fine(y[k],k);if(!k&&s[a-1]==='«')r=Q+r;o+=s.slice(p,a)+r;p=b}return p?o+s.slice(p):s}
// بيانات الأسئلة: العناوين والمواضع وأنواع الأسئلة
const LB=J('labels.json'),SURF=[["From quarter ﴿","Du quart ﴿"],["to quarter ﴿","au quart ﴿"],["Al-Baqarah","Al-Baqara"],["Al 'Imran","Al Imran"],["Quarter ﴿","Quart ﴿"],["Set ","Série "],["Session ","Séance "],["Lesson ","Leçon "],["(completion)","(suite)"],["Memorization slips","Erreurs"],["Tajweed & stopping","Tajwid et arrêts"],["Benefits","Remarques"],["Sheikh's questions","Questions du Cheikh"],["End of Juz","Fin du juz’"],["Random test across the surah","Test au hasard sur toute la sourate"],["exam","examen"]],SURI=[["From quarter ﴿","Dari rubu‘ ﴿"],["to quarter ﴿","sampai rubu‘ ﴿"],["Al 'Imran","Ali Imran"],["Quarter ﴿","Rubu‘ ﴿"],["Set ","Paket "],["Session ","Sesi "],["Lesson ","Pelajaran "],["(completion)","(lanjutan)"],["Memorization slips","Kesalahan hafalan"],["Tajweed & stopping","Tajwid dan waqaf"],["Benefits","Faedah"],["Sheikh's questions","Pertanyaan Syekh"],["End of Juz","Akhir Juz"],["Random test across the surah","Ujian acak seluruh surah"],["exam","ujian"]];
// نص الأسئلة وشرحها من questions.json. كل نص عربي (آية أو كلمة) يتحول إلى علامة {1} قبل البحث ويرجع كما هو، فلا تُمس آية
const QX=J('questions.json'),AR=/﴿[^﴾]*﴾|«[^»A-Za-z]*[\u0600-\u06ff][^»A-Za-z]*»|[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\u200c-\u200f][\u0600-\u06ff\u0750-\u077f\ufb50-\ufdfe\u200c-\u200f\u25cc\s⟦⟧]*[\u0600-\u06ff\ufb50-\ufdfe]|[\u0600-\u06ff]/g,QM=new Set();
const qt=(x,k)=>{if(!/[A-Za-z]{2}/.test(x))return x;const a=[],m=x.replace(AR,y=>{a.push(y);return'{'+a.length+'}'}),y=QX[m];if(!y){QM.add(m);return x}return fine(y[k],k).replace(/\{(\d+)\}/g,(z,i)=>a[i-1])};
const QS=new Set(['id','ref','rb','loc','kd','u','sec','k','ids','w']);
const qwalk=(x,k,up)=>{if(Array.isArray(x)){x.forEach((y,i)=>{if(typeof y==='string')x[i]=qt(y,k);else qwalk(y,k,up)});return}if(!x||typeof x!=='object')return;for(const q in x){if(QS.has(q)||q==='r'&&up!=='tb')continue;if(q==='t'&&up==='sh')continue;const v=x[q];if(typeof v==='string')x[q]=qt(v,k);else qwalk(v,k,q)}};
function data(j,k){const o=JSON.parse(j),lab=x=>{if(LB[x])return fine(LB[x][k],k);for(const[a,b]of k?SURI:SURF)x=x.split(a).join(b);return x.replace(/\((\d) of (\d)\)/,k?'($1 dari $2)':'($1 sur $2)')};
 const w=(x,key,pk)=>{if(Array.isArray(x)){x.forEach(y=>w(y,'',key));return}if(!x||typeof x!=='object')return;for(const q in x){const v=x[q];if(typeof v==='string'){if(q==='kd'||q==='rb'||q==='loc'||q==='ref'||pk!=='q'&&(q==='n'||q==='r'||q==='h'||q==='s'||q==='t')||q==='t'&&key==='sh')x[q]=lab(v)}else w(v,q,Array.isArray(v)?q:pk)}};
 if(o.v)w(o.v,'v','v');if(o.ai&&o.ai.v)w(o.ai.v,'v','v');for(const Q of[o.q,o.ai&&o.ai.q])if(Q)for(const i in Q){const q=Q[i];if(q&&typeof q==='object'){for(const z of['kd','loc'])if(q[z])q[z]=lab(q[z]);if(q.sh&&q.sh.t)q.sh.t=lab(q.sh.t);for(const z of[q.stem,q.cmp,...(q.rev||[])])if(z&&typeof z==='object'){if(z.ref)z.ref=lab(z.ref);if(z.rb)z.rb=lab(z.rb)}}}
 for(const Q of[o.q,o.ai&&o.ai.q])if(Q)for(const i in Q)if(Q[i]&&typeof Q[i]==='object')qwalk(Q[i],k,'');if(o.g)qwalk(o.g,k,'');
 for(const Q of[o.q,o.ai&&o.ai.q])if(Q)for(const i in Q){const q=Q[i];if(q&&q.all)for(const t of q.all)for(const z of t.s||[])for(const y of['ref','rb'])if(z[y])z[y]=lab(z[y]);if(q&&q.gap)for(const z of[].concat(q.gap))if(z&&z.ref)z.ref=lab(z.ref);if(q&&q.o&&new Set(q.o).size!==q.o.length){console.log('!! خياران متطابقان',q.id||i);process.exitCode=1}}
 if(o.gv)for(const i in o.gv)for(const z of[].concat(o.gv[i]))if(z)for(const y of['ref','rb'])if(z[y])z[y]=lab(z[y]);
 return JSON.stringify(o).replace(/<\//g,'<\\/')}
const prop=n=>n.key&&(n.key.name||n.key.value);
function script(c,k){const t=ac.parse(c,{ecmaVersion:'latest',allowReturnOutsideFunction:true}),no=[],E=[],keys=new Set(),vis=new Set(),KEY=new Set(['mDrills','mExam','secs','qs','nr','nm']);
 wk.full(t,n=>{if(n.type==='ObjectExpression'){const P=Object.fromEntries(n.properties.filter(p=>p.key).map(p=>[prop(p),p]));if(P.ar&&P.en&&P.ur)for(const l of['ar','ur','fr','id'])if(P[l])no.push([P[l].start,P[l].end])}if(n.type==='Property'&&!n.computed){keys.add(n.key.start);const x=n.value,q=prop(n);if(KEY.has(q)||q==='p'&&x.value==='page'||q==='a'&&x.value==='ayah')vis.add(x.start);if(q==='plural')wk.full(x,y=>{if(y.type==='Literal')vis.add(y.start)})}if(n.type==='ConditionalExpression'&&n.consequent.value==='places')vis.add(n.consequent.start).add(n.alternate.start);if(n.type==='MemberExpression'&&n.computed&&n.property.type==='Literal')keys.add(n.property.start)});
 wk.full(t,n=>{const L=n.type==='Literal'&&typeof n.value==='string',T=n.type==='TemplateElement';if(!L&&!T||keys.has(n.start)||no.some(([a,b])=>n.start>=a&&n.end<=b))return;const v=L?n.value:n.value.cooked,y=tr(v,k,vis.has(n.start));if(y!==v)E.push([n.start,n.end,L?JSON.stringify(y).replace(/<\/script/g,'<\\/script'):y.replace(/[`\\]/g,'\\$&').replace(/\$\{/g,'\\${').replace(/<\/script/g,'<\\/script')])});
 E.sort((a,b)=>b[0]-a[0]);let last=1e12;for(const[a,b,r]of E){if(b>last)continue;last=a;c=c.slice(0,a)+r+c.slice(b)}return c}
const TRS={fr:'[["french_rashid","Rachid Maach","1.0.6"],["french_montada","Nabil Rudwan · Noor International Center","1.0.0"]]',id:'[["indonesian_affairs","Kementerian Agama Republik Indonesia","1.0.1"],["indonesian_sabiq","Sabiq Company","1.1.3"]]'};
const must=(h,a,b,n,all)=>{const c=h.split(a).length-1;if(c<1||(n&&c!==n)){console.log('!! '+c+' × '+a.slice(0,80));process.exitCode=1}return h.split(a).join(b)};
for(const base of['index','mushaf','riwayat'])['fr','id'].forEach((lg,k)=>{
 const f=l=>base==='index'?l+'.html':base+'-'+l+'.html';let h=fs.readFileSync(path.join(S,f('en')),'utf8');
 const keep=[];const hold=x=>{keep.push(x);return'\u0001'+(keep.length-1)+'\u0002'};
 // خرائط اللغات تبقى كما هي، وباقي الروابط الإنجليزية تصير روابط هذه اللغة
 h=h.replace(/\{"ar": ?"[^"]+", ?"en": ?"[^"]+","fr"[^}]*\}/g,hold).replace(/\['en','[^']*en\.html','English'\]/g,hold).replace(/\['en\.html','English'\]/g,hold).replace(/<link rel="alternate" hreflang="en"[^>]*>/g,hold).replace(/<script[^>]*json[^>]*>[\s\S]*?<\/script>/g,hold);
 h=h.replace(/(<script(?![^>]*(?:src=|json))[^>]*>)([\s\S]*?)(<\/script>)/g,(m,a,c,z)=>{if(c.includes('\u0001')){c=c.replace(/\u0001(\d+)\u0002/g,'__K$1__')}return a+script(c,k).replace(/__K(\d+)__/g,'\u0001$1\u0002')+z});
 h=h.replace(/(<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>|<!--[\s\S]*?-->)|([\s\S]+?)(?=<script|<style|<!--|$)/g,(m,a,b)=>a||tr(b,k));
 h=h.replace(/(?<![a-z])en\.html/g,lg+'.html').replace(/manifest-en\./g,'manifest-'+lg+'.').replace(/og:locale" content="en_US/,'og:locale" content="'+(k?'id_ID':'fr_FR')).replace(/'en-GB'/g,k?"'id-ID'":"'fr-FR'");
 h=must(h,'<html lang="en"','<html lang="'+lg+'"',1).replace(/document\.documentElement\.lang(?!\s*=[^=])/g,"'en'").replace(/'\?lg='\+LG/g,"'?lg="+lg+"'");
 // التحويل بين الصفحات: هذه الصفحة هي لغة lg
 h=must(h,"me='en',v=localStorage.getItem(K)","me='"+lg+"',v=localStorage.getItem(K)",1);h=must(h,'aria-pressed="${k===me}"','aria-pressed="${k===\''+lg+'\'}"',1);h=must(h,'x.dataset.lg===me',"x.dataset.lg==='"+lg+"'",1);h=must(h,'l.dataset.lg===me',"l.dataset.lg==='"+lg+"'",1);
 if(base==='index'){h=must(h,"const TRK='english_saheeh'","const TRK='"+(k?'indonesian_affairs':'french_rashid')+"'",1);h=must(h,'translations/list/en','translations/list/'+lg);h=h.split('qe-ver-en').join('qe-ver-'+lg).split('quranenc.com/en/browse/english_saheeh').join('quranenc.com/'+lg+'/browse/'+(k?'indonesian_affairs':'french_rashid')).split("'1.1.2'").join(k?"'1.0.1'":"'1.0.6'")}
 if(base==='index')h=must(h,'.filter(x=>x[0]!==LG);ln.outerHTML',".filter(x=>x[0]!=='"+lg+"');ln.outerHTML",1);
 else{h=must(h,'aria-pressed="${x[0]===LG}"','aria-pressed="${x[0]===\''+lg+'\'}"',1);h=h.replace(/const TRS=\[\[.*?\]\];/,'const TRS='+TRS[lg]+';');h=must(h,"translations/list/'+LG","translations/list/"+lg+"'",1);
  if(k){h=must(h,"'?words=true&language='+LG","'?words=true&language=id'",1);h=must(h,"(LG==='ur'?'urdu':'english')","'indonesian'",1)}else h=must(h,'<div class="sm">Quran.com</div>','<div class="sm">Quran.com (en anglais)</div>');
  // التفسير: «المختصر في التفسير» (مركز تفسير) بلغة الصفحة من QuranEnc، بدل ابن كثير بالإنجليزية
  h=must(h,'Tafsir Ibn Kathir (abridged)',k?'Tafsir Al-Mukhtashar':'Tafsir al-Moukhtasar',1);
  h=must(h,'async function kFill(b){',"async function kFill(b){const X=$('ik'),[S0,A0_]=b.dataset.ik.split(':');b.remove();X.innerHTML='<p>"+(k?'Memuat…':'Chargement…')+"</p>';try{const t=(await qApi('https://quranenc.com/api/v1/translation/aya/"+(k?'indonesian':'french')+"_mokhtasar/'+S0+'/'+A0_)).result;if(!t||!t.translation)throw 0;X.innerHTML=`<div class=\"cd\" style=\"--c:var(--t)\"><span class=\"tg\">${TKS[1]}</span><p class=\"tx\">${pf(t.translation)}</p><div class=\"sm\">QuranEnc.com</div></div>`}catch(x){X.innerHTML='<p>"+(k?'Tidak dapat memuat. Periksa koneksi internetmu.':'Chargement impossible. Vérifie ta connexion internet.')+"</p>'}}async function kFill0(b){",1)}
 h=h.replace(/html\[lang=en\]/g,'html[lang='+lg+']').replace(/\[lang=en\] \.hrc/g,'[lang='+lg+'] .hrc').replace('<\/style>','/*LCSS*/.hxd b{font-size:18px!important}.hxp .ch a{font-size:13.5px!important;white-space:normal!important}.hxp .t{font-size:32px!important}<\/style>');
 h=h.replace(/\u0001(\d+)\u0002/g,(m,i)=>{const x=keep[+i],d=x.match(/^(<script[^>]*id="data"[^>]*>)([\s\S]*)(<\/script>)$/);return d&&base!=='riwayat'?d[1]+data(d[2],k)+d[3]:x});
 if(!k)h=h.replace(/“([^”“«»<>]{2,400}?)[ \u00a0]»/g,'«\u00a0$1\u00a0»').replace(/«(?=[A-Za-zÀ-ÿ])/g,'«\u00a0');// علامات التنصيص الفرنسية
 h=h.split("'privacy.html#'+me").join("'privacy.html#"+lg+"'").split('privacy.html#${me}').join('privacy.html#'+lg);//privacy.html#'+lg
 fs.writeFileSync(path.join(S,f(lg)),h);
 if(base==='index'){const m=JSON.parse(fs.readFileSync(path.join(S,'manifest-en.webmanifest'),'utf8').replace(/en\.html/g,lg+'.html').replace(/manifest-en/g,'manifest-'+lg));m.lang=lg;m.id='khadim-quran-'+lg;m.description=k?'Melayani Kitab Allah dan ilmu-ilmunya, dari sesi bersama Syekh Mustafa Fathi Saqr':'Au service du Livre d’Allah et de ses sciences, issu des séances avec le Cheikh Mustafa Fathi Saqr';fs.writeFileSync(path.join(S,'manifest-'+lg+'.webmanifest'),JSON.stringify(m,null,1))}
 console.log(f(lg),h.length)});
console.log('missing',miss.size,'أسئلة بلا ترجمة',QM.size);if(process.argv[3])for(const m of QM)console.log('Q|'+m);if(process.argv[3])for(const[t,n]of miss)console.log(n+'|'+t.replace(/\n/g,'⏎').slice(0,200));
