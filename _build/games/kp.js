<!--kp--><script>// حفظ كل شخص وملاحظاته وأسئلته باسمه: المفاتيح الجارية لصاحبها، وما لغيره محفوظ جانبًا باسمه
window.KP=(()=>{const S=localStorage,g=k=>{try{return S.getItem(k)}catch(e){return null}},P=k=>k==='baqara-review-v1'||k==='khadim-read-v1'||k.startsWith('khadim-mushaf-'),X=i=>'khadim-p:'+i+':',J='khadim-swap',keys=()=>{const o=[];for(let i=0;i<S.length;i++)o.push(S.key(i));return o},K=()=>{try{return JSON.parse(g('khadim-kids')||'{}')||{}}catch(e){return{}}},own=()=>g('khadim-own'),live=()=>g('khadim-live')||own();
// نقل مفتاح واحد: يُكتب في مكانه الجديد أولًا ثم يُحذف القديم، فلا يضيع شيء لو انقطع العمل
const mv=(a,b)=>{const v=S.getItem(a);if(v===null)return;try{S.setItem(b,v)}catch(e){S.removeItem(a);try{S.setItem(b,v)}catch(e2){S.setItem(a,v);throw e2}return}S.removeItem(a)};
const step=j=>{if(j.p===1){keys().filter(P).forEach(k=>mv(k,X(j.a)+k));j.p=2;S.setItem(J,JSON.stringify(j))}const x=X(j.b);keys().filter(k=>k.startsWith(x)).forEach(k=>mv(k,k.slice(x.length)));S.setItem('khadim-live',j.b);S.removeItem(J)};
const resume=()=>{const r=g(J);if(r)step(JSON.parse(r))};
const to=b=>{const a=live();if(!a||!b||a===b)return true;const j={a,b,p:1};S.setItem(J,JSON.stringify(j));step(j);return true};
const key=(i,k)=>i&&live()&&i!==live()?X(i)+k:k;
const first=i=>{const k=K();if(k['k:'+i]){k['k:'+i].ow=1;S.setItem('khadim-kids',JSON.stringify(k))}S.setItem('khadim-own',i);S.setItem('khadim-live',i);S.setItem('khadim-kid',i)};
const has=()=>{const o=n=>{try{const v=JSON.parse(g(n)||'null');return v&&typeof v==='object'?Object.keys(v).length:0}catch(e){return 0}};let a={};try{a=JSON.parse(g('baqara-review-v1')||'{}')||{}}catch(e){}return!!(Object.keys(a.m||{}).length||Object.keys(a.w||{}).length||a.last||['notes','hl','ul','ink','mine','hand','voice'].some(k=>o('khadim-mushaf-'+k))||o('khadim-read-v1')||(()=>{try{const t=JSON.parse(g('khadim-mushaf-trk')||'{}');return t.h||t.m||t.r&&t.r.t}catch(e){}})())};
// حذف شخص: تُحذف نسخته وحده. وصاحب الجهاز لا تُمس بياناته
const del=i=>{if(live()===i&&own()!==i)to(own());if(own()===i){to(i);S.removeItem('khadim-own');S.removeItem('khadim-live');return}const x=X(i);keys().filter(k=>k.startsWith(x)).forEach(k=>S.removeItem(k))};
const okSync=()=>!own()||live()===own();
let me=null;try{resume();if(!window.KPL){const i=g('khadim-kid');if(own()&&i&&K()['k:'+i]&&i!==live())to(i);else if(own()&&live()!==own()&&!K()['k:'+live()])to(own());me=live();
 const chk=()=>{if(live()!==me||own()&&g('khadim-kid')&&K()['k:'+g('khadim-kid')]&&g('khadim-kid')!==live())location.reload()};addEventListener('pageshow',e=>{if(e.persisted)chk()});addEventListener('storage',e=>{if(e.key==='khadim-live'&&e.newValue!==me&&me)location.reload()})}}catch(e){}
return{own,live,to,key,first,has,del,okSync}})();</script><!--/kp-->
