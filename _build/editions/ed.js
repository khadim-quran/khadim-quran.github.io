// طبعات مصحف حفص: نفس كلمات مصحف المدينة وخطه، موزعة على صفحات الطبعة وسطورها كما في المطبوع. الشرح في ed_patch.py
const ED=(()=>{const T=JSON.parse($('edd').textContent),off=/[?&](kd|ro)=/.test(location.search),u=new URLSearchParams(location.search).get('ed');
if(!off&&u!==null)try{const k=T[u]?u:'md';localStorage.setItem('khadim-mushaf-ed',JSON.stringify(k));localStorage.setItem('khadim-mushaf-edn',JSON.stringify(k));localStorage.setItem('khadim-mushaf-edc','1');window.KHEDU=1}catch(e){} // رابط ?ed= (من «مكتبة المصاحف»): اختيار محفوظ، ولا شاشة «اختر مصحفك»، وقد يُحذف الرابط من العنوان قبل tools/ed.js فتبقى العلامة KHEDU
const id=off?'md':LS.g('ed','md'),t=T[id];if(!t)return null;
const E={id,off:t.o,n:t.l.length,Q:{},MP:{},EP:{}},one=Array.isArray,U=[];
// وحدات المصحف بالترتيب: كلمة، أو علامة آية. والعنصر السادس صفحة الخط
for(const p in D.pages)for(const l of D.pages[p])if(one(l))for(const w of l){if(w[0]){U.push([w[0],w[1],w[2],w[3],'',+p]);E.Q[w[1]+':'+w[2]+':'+w[3]]=+p}if(w[4])U.push(['',w[1],w[2],0,w[4],+p])}
// المدينة 1405 بخطها هي: رموز كل صفحة متتابعة في خط الصفحة، والاستثناء ما كان رمزين أو ثلاثة
if(t.g){const N=new Uint8Array(U.length).fill(1);t.g.forEach((r,k)=>{let q=0;r.split(',').forEach(d=>{q+=parseInt(d,36);N[q]=k+2})});let q=0;t.l.forEach((r,z)=>{let c=0xfb51;for(const k of r.split(' '))if(+k)for(let n=+k;n--;q++){let x='';for(let j=N[q];j--;c=c===0xfbb1?0xfbd3:c+1)x+=String.fromCharCode(c);const w=U[q];w[w[0]?0:4]=x;w[5]='a'+(z+1)}})}
const P={},SP={},AY={};let i=0,s=1;E.hd={};
t.l.forEach((r,z)=>{const p=z+1;P[p]=r.split(' ').map(k=>{if(k==='S'){SP[s]=p;return s++}if(k==='b')return'b';const L=[];for(let n=+k;n--;){const w=U[i++],a=L.at(-1);if(!w)continue;const k=w[1]+':'+w[2];if(!(k in AY))AY[k]=p;if(!w[0]&&a&&a[1]===w[1]&&a[2]===w[2]&&!a[4])a[4]=w[4];else L.push(w)}return L})});
if(i!==U.length){console.error('edition',id,i,U.length);return null}
// تحويل الصفحات بين الطبعة ومصحف المدينة: موضع القارئ محفوظ دائمًا برقم المدينة، فيبقى مكانه إن بدّل الطبعة
const f1=(X,p)=>{for(const l of X[p]||[])if(one(l))for(const w of l)if(w[0])return w[1]+':'+w[2]+':'+w[3]},W2={};for(const p in P)for(const l of P[p])if(one(l))for(const w of l)if(w[0])W2[w[1]+':'+w[2]+':'+w[3]]=+p;
const M0=D.pages;E.md=p=>E.Q[f1(P,p)]||1;E.ed=q=>W2[f1(M0,q)]||1;
D.pages=P;D.sp=SP;D.rub.forEach(x=>{x[3]=AY[x[0]+':'+x[1]]||x[3]});
const g=LS.g,sv=LS.s,to=x=>x&&x.p?{...x,p:x.ed===id&&E.md(x.ep)===x.p?x.ep:E.ed(x.p)}:x,fr=x=>x&&x.p?{...x,p:E.md(x.p),ed:id,ep:x.p}:x;
LS.g=(k,d)=>{if(k==='page'){const v=g(k,d),e=g('edp',0);return e&&e.ed===id&&e.p===v?e.ep:E.ed(v)}if(k==='trk'){const v=g(k,d),o={...v};for(const c of['r','h','m'])if(o[c])o[c]=to(o[c]);return o}return g(k==='ink'?id+'~ink':k,d)};
LS.s=(k,v)=>{if(k==='page'){sv('edp',{ed:id,p:E.md(v),ep:v});return sv(k,E.md(v))}if(k==='trk'){const o={...v};for(const c of['r','h','m'])if(o[c])o[c]=fr(o[c]);return sv(k,o)}return sv(k==='ink'?id+'~ink':k,v)};
E.fonts=p=>[...new Set(P[p].flatMap(l=>one(l)?l.map(w=>w[5]):[]))];
// عرض الخط: من عرض أغلب سطور الصفحة، والسطر الأطول يُصغَّر قليلًا، والأقصر يُفرَد
const C=document.createElement('canvas').getContext('2d'),Wd={};E.w=(p,j)=>(Wd[p]=Wd[p]||P[p].map(l=>{if(!one(l))return 0;let s=0;for(const w of l){C.font='100px P'+w[5];s+=C.measureText(w[0]+w[4]).width/100}return s}))[j];
E.em=p=>{const L=P[p].map((_,j)=>E.w(p,j)).filter(Boolean).sort((a,b)=>a-b);return Math.max(12.5,L[Math.floor((L.length-1)*.8)]+.35,L.at(-1)*.88+.12)};
E.ln=(p,j,em)=>{const l=P[p][j];if(typeof l==='number')return' class="ln s2"';if(!one(l))return' class="ln"';const w=E.w(p,j),n=P[p][j+1],last=typeof n==='number'||n===undefined&&!!l.at(-1)[4]&&l.at(-1)[2]===D.cnt[l.at(-1)[1]-1],m=em-.12,full=p<3||!(last&&w<m*.8),q=p<3?1:w>m*.99?m*.99/w:full?Math.min(1.12,m*.965/w):1;return` class="ln${full&&p>2?' j':''}"${Math.abs(q-1)>.004?` style="font-size:${q.toFixed(3)}em"`:''}`};
E.ff=w=>` style="font-family:P${w[5]}"`;return E})();
// الرقم المطبوع على صفحة الطبعة
const PL=p=>ED?p+ED.off:p,PU=n=>ED?n-ED.off:n;
