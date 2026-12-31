// استكمال القراءة: موضع كل سورة في المصحف، وآخر صفحة في كل كتاب، على هذا الجهاز وحده. المصدر _build/resume/resume.js، والشرح في resume_patch.py
(()=>{const LG=document.documentElement.lang||'ar',N=__N__,OFF=__OFF__,
T={ar:['اسْتَكْمِلْ','سُورَةُ {s} — صَفْحَة {p}','صَفْحَة {p}'],en:['Continue','Surah {s} — page {p}','Page {p}'],ur:['جاری رکھیں','سورۃ {s} — صفحہ {p}','صفحہ {p}'],fr:['Continuer','Sourate {s} — page {p}','Page {p}'],id:['Lanjutkan','Surah {s} — halaman {p}','Halaman {p}'],ne:['जारी राख्नुहोस्','{s} — पृष्ठ {p}','पृष्ठ {p}']}[LG]||['Continue','Surah {s} — page {p}','Page {p}'];
const g=(k,d)=>{try{const v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}},w=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
const dg=n=>LG==='ar'?String(n).replace(/\d/g,c=>'٠١٢٣٤٥٦٧٨٩'[c]):String(n),tx=(i,p,s)=>T[i].replace('{s}',s||'').replace('{p}',dg(p)),sn=s=>(N[LG]||N.en)[s-1]||'';
// الاسم يبدأ بـkhadim-mushaf- ليكون لكل شخص على الجهاز موضعه (KP)
const PK='khadim-mushaf-surah-pos-v1',LK='khadim-mushaf-surah-last-v1',BK='khadim-book-pos-v1';
const IC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 6l6 6-6 6M5 6l6 6-6 6"/></svg>';
const css=document.createElement('style');css.textContent=`.khrs{display:flex;align-items:center;gap:13px;box-sizing:border-box;width:100%;min-height:66px;margin:10px 0;padding:8px 14px;border:1.5px solid #d3b272;border-radius:20px;background:linear-gradient(180deg,#fffdf6,#f8efdc);color:#6a2a33!important;text-decoration:none;text-align:start;box-shadow:0 8px 16px -12px #3b1a1f99}.khrs i{flex:none;display:grid;place-items:center;width:46px;height:46px;border-radius:15px;background:linear-gradient(170deg,#84343f,#561f29);color:#f3cf7a}.khrs svg,.khrb svg{width:26px;height:26px}[dir=rtl] .khrs svg,[dir=rtl] .khrb svg{transform:scaleX(-1)}.khrs span{min-width:0}.khrs b{display:block;font:700 20px/1.5 "SheikhText","Amiri",serif}.khrs small{display:block;color:#5c3a2a;font-family:"SheikhText","Amiri",serif;font-size:16.5px;line-height:1.6}
.khrb{display:flex;align-items:center;justify-content:center;gap:7px;box-sizing:border-box;min-height:36px;padding:2px 14px;border:1.5px solid #d3b272;border-radius:18px;background:#fffaf0;color:#6a2a33;font:700 15.5px/1.5 "SheikhText","Amiri",serif;cursor:pointer}.khrb[hidden]{display:none!important}.khrb svg{flex:none;width:17px;height:17px}.khrb small{font-weight:400;font-size:14.5px;color:#5c3a2a}.khrs:focus-visible,.khrb:focus-visible{outline:3px solid #d9a93f;outline-offset:2px}
#bt>.khrb{order:9;flex:0 1 auto;margin:6px auto 0}.khrb.bkp{position:fixed;z-index:57;top:calc(68px + env(safe-area-inset-top,0px));inset-inline:0;width:fit-content;max-width:calc(100% - 130px);margin:auto;box-shadow:0 6px 16px -6px #0007}`;document.head.append(css);
const mk=()=>{const b=document.createElement('button');b.type='button';b.className='khrb';b.hidden=true;return b},say=(b,s)=>{b.innerHTML=IC+`<span>${T[0]}</span> <small>${s}</small>`;b.hidden=false};

// ---- الكتب
window.khResume={at:id=>+g(BK,{})[id]||0,book(id,go,start){let cur=start,far=this.at(id)||start,j=0,up=0;const b=mk();b.classList.add('bkp');document.body.append(b);
 const draw=()=>{if(far>1&&(j?cur!==far:cur<far))say(b,tx(2,far));else b.hidden=true};if(far!==start)j=1;
 b.onclick=()=>{const p=far;j=0;go(p)};
 const on=(p,jump)=>{const d=p-cur;if(d&&jump&&Math.abs(d)>1&&p!==far){far=j?Math.max(far,cur):cur;j=1;up=0}else if(j&&d===1&&++up>2){j=0;far=p}cur=p;if(p===far)j=0;if(!j&&p>far)far=p;const a=g(BK,{});if(a[id]!==p){a[id]=p;w(BK,a)}draw()};on(start);return on}};

// ---- الرئيسية
const app=document.getElementById('app');
if(app&&N[LG]){const put=()=>{const s=app.querySelector('.srch');if(!s||!app.querySelector('.hxw .hg')||app.querySelector('.khrs'))return;const n=g(LK,0),q=g(PK,{})[n];if(!n||!q)return;
 const e=g('khadim-mushaf-edp',0),o=e&&e.p===q&&e.ep?e.ep+(OFF[e.ed]||0):q,a=document.createElement('a');a.className='khrs';a.href=`mushaf${LG==='ar'?'':'-'+LG}.html?rs=${n}`;a.innerHTML=`<i>${IC}</i><span><b>${T[0]}</b><small>${tx(1,o,sn(n))}</small></span>`;s.before(a)};
 new MutationObserver(put).observe(app,{childList:true,subtree:true});put();addEventListener('pageshow',e=>{if(e.persisted){const a=app.querySelector('.khrs');a&&a.remove();put()}})}

// ---- المصحف (حفص): الصفحات تُحفظ برقم مصحف المدينة مهما كانت الطبعة، كالموضع القديم
if(!/\/mushaf(-\w+)?(\.html)?$/.test(location.pathname)||typeof D==='undefined'||!D.sp||/[?&](kd|ro)=/.test(location.search))return;
const u=new URLSearchParams(location.search),rs=+u.get('rs')||0;if(u.has('rs')){u.delete('rs');const z=u.toString();history.replaceState(null,'',location.pathname+(z?'?'+z:'')+location.hash)}
// صفحة الطبعة المحفوظة هي التي تقابل q نفسها، وED.ed وحدها قد تعطي التي قبلها
const md=p=>ED?ED.md(p):p,ed=q=>{if(!ED)return q;let e=ED.ed(q);while(e<ED.n&&md(e+1)<=q)e++;return e};
const bt=document.getElementById('bt'),ti=document.getElementById('ti'),b=mk();bt.append(b);let pc=0,ps=0,back=null,want=0,quiet=0;
// صفحة فيها أكثر من سورة: تبقى للسورة التي يقرؤها، وإلا فللسورة التي تبدأ فيها، فلا يضيع موضع السورة المنتهية
const suOf=(c,m,P)=>{const l=g(LK,0);if(P[l]===m)return l;const a=first(c)[0];let z=a;for(const s in D.sp)if(D.sp[s]<=c&&+s>z)z=+s;const d=P[a]?c-ed(P[a]):9;return z===a||d>=0&&d<=2?a:z};
const draw=()=>{if(back&&back.q!==md(cur))say(b,tx(1,PL(ed(back.q)),sn(back.s)));else b.hidden=true};
// أول السورة ليس موضع قراءة يُرجع إليه
const seen=()=>{const c=cur;if(c===pc&&!want)return;const P=g(PK,{}),m=md(c),s=want||suOf(c,m,P);want=0;
 if(quiet)back=null;else if(pc&&Math.abs(c-pc)>2&&pc!==D.sp[ps])back={s:ps,q:md(pc)};quiet=0;if(back&&back.q===m)back=null;
 pc=c;ps=s;P[s]=m;w(PK,P);w(LK,s);draw()};
// الرجوع إلى موضع سورة: ويصير موضع «القراءة» أيضًا، فيفتح المصحف عليه بعد ذلك
const to=(s,q,k)=>{want=s;quiet=k;anc=null;go(ed(q),false);paint();seen();setTimeout(()=>{const a=document.querySelector('#tra:not([hidden]) [data-aw=s]');if(a&&window.khTrack&&khTrack.s.c==='r')a.click()},30)};
b.onclick=()=>{if(back)to(back.s,back.q,1)};
document.addEventListener('click',e=>{const r=e.target.closest&&e.target.closest('#il [data-g]');if(!r)return;const n=+((r.firstElementChild||{}).textContent||'').replace(/\D/g,''),f=document.getElementById('pg');if(!(ixT==='s'||f&&f.value.trim())||D.sp[n]!==+r.dataset.g)return;
 const q=g(PK,{})[n];if(q&&ed(q)!==cur){e.preventDefault();e.stopImmediatePropagation();shut();to(n,q,0)}else want=n},true);
setTimeout(()=>{const P=g(PK,{}),l=g(LK,0);if(rs&&P[rs])to(rs,P[rs],1);else{if(P[l]&&P[l]!==md(cur))back={s:l,q:P[l]};/* صفحة فُتحت وحدها لا تمحو موضعًا محفوظًا في سورتها */const a=first(cur)[0];if(P[a]&&!location.hash){pc=cur;ps=a;draw()}else seen()}new MutationObserver(seen).observe(ti,{childList:true})},/^#\d+:\d+/.test(location.hash)?750:150);
})();
