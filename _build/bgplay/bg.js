// الاستماع والشاشة مقفولة: الآيات القادمة تُحمَّل مقدمًا في الذاكرة، وتُشغَّل ملفًا واحدًا متصلًا، فلا يحتاج الجهاز إلى الشبكة ولا إلى البرنامج بين آية وأخرى
(()=>{
const AHEAD=1800,PART=1500,ROOM=70e6,C=new Map();const WD=' · '+({ar:'الْآيَة',en:'Verse',ur:'آیت',fr:'Verset',id:'Ayat'}[document.documentElement.lang]||'')+' ';let seg=null,gen=0,busy=0,bad=0,obj='';
A.hidden=true;document.body.append(A);// ليعرف باقي البرنامج أن الصوت يعمل
const NX=(q,r)=>q<Q.length-1?[q+1,r]:r+1<rep?[0,r+1]:null;
// يُبقي إطارات الصوت وحدها، ويحسب المدة منها بدقة
const BR=[0,32,40,48,56,64,80,96,112,128,160,192,224,256,320],SR=[44100,48000,32000];
function cut(u){let i=0;if(u[0]===73&&u[1]===68&&u[2]===51)i=10+(u[6]<<21|u[7]<<14|u[8]<<7|u[9]);while(i<u.length-4&&!(u[i]===255&&(u[i+1]&254)===250))i++;
 const a=i,k0=u[i+2]>>2&3,mono=u[i+3]>>6===3;let n=0;while(i<u.length-3&&u[i]===255&&(u[i+1]&254)===250){const b=BR[u[i+2]>>4],s=u[i+2]>>2&3;if(!b||s!==k0)break;const l=Math.floor(144e3*b/SR[s])+(u[i+2]>>1&1);if(i+l>u.length)break;i+=l;n++}
 return n>3?{b:u.slice(a,i),d:n*1152/SR[k0],k:k0+''+mono}:null}
async function get(x){const k=url(x);if(C.has(k))return C.get(k);const c=new AbortController(),t=setTimeout(()=>c.abort(),25000);try{const r=await fetch(k,{signal:c.signal});if(!r.ok)throw 0;const o=cut(new Uint8Array(await r.arrayBuffer()));if(!o)throw 0;C.set(k,o);return o}finally{clearTimeout(t)}}
async function fill(){if(busy||bad>3||Q.length*rep<2)return;busy=1;const g=gen;let wait=0;
 try{for(;;){if(g!==gen||!Q.length)break;let p=[qi,rn],t=0,s=0;const need=[],keep=new Set();
  while(p&&t<AHEAD&&s<ROOM/2&&need.length<3){const k=url(Q[p[0]]),o=C.get(k);keep.add(k);if(o){t+=o.d;s+=o.b.length}else if(!need.some(x=>url(x)===k))need.push(Q[p[0]]);p=NX(...p)}
  if(!need.length){let all=0;C.forEach(o=>all+=o.b.length);if(all>ROOM)for(const[k,o]of C){if(keep.has(k))continue;C.delete(k);if((all-=o.b.length)<ROOM)break}bad=0;break}
  const r=await Promise.allSettled(need.map(get));if(r.every(x=>x.status==='rejected')){if(++wait>6){bad++;break}await new Promise(f=>setTimeout(f,1500*wait))}else wait=0}}
 finally{busy=0;if(g!==gen&&Q.length)fill()}}
// الآية الحالية على الصفحة وفي شاشة القفل
function view(){const x=Q[qi];ui();nowMark();const p=x[1]&&ap[x[0]+':'+x[1]];if(p&&!(two?Math.floor((p-1)/2)===Math.floor((cur-1)/2):p===cur)&&!$('sh').classList.contains('on')){go(p,!document.hidden);paint()}
 if('mediaSession'in navigator&&window.MediaMetadata){const m=navigator.mediaSession.metadata;navigator.mediaSession.metadata=new MediaMetadata({title:SN(x[0])+(x[1]?WD+AR(x[1]):''),artist:m?m.artist:'',album:m?m.album:'',artwork:[{src:'icon-192.png',sizes:'192x192',type:'image/png'}]})}}
const drop=()=>{seg=null;if(obj){const o=obj;obj='';setTimeout(()=>URL.revokeObjectURL(o),2000)}};
function whole(){if(Q.length*rep<2||bad>9)return false;const L=[],B=[];let p=[qi,rn],t=0,k=null;
 while(p&&t<PART){const o=C.get(url(Q[p[0]]));if(!o||k!==null&&o.k!==k)break;k=o.k;L.push([t,p[0],p[1]]);B.push(o.b);t+=o.d;p=NX(...p)}
 if(!L.length)return false;const last=obj;obj=URL.createObjectURL(new Blob(B,{type:'audio/mpeg'}));if(last)setTimeout(()=>URL.revokeObjectURL(last),2000);
 seg={L,i:0,next:p};if(typeof sT!=='undefined')clearTimeout(sT);A.src=obj;blocked=false;A.play().catch(e=>{if(e.name==='NotAllowedError')blocked=true});view();return true}
const _start=start;start=function(){if(!whole()){drop();_start()}gen++;fill()};
A.addEventListener('timeupdate',()=>{if(!seg||A.seeking)return;const t=A.currentTime+.04;let i=seg.i;while(i<seg.L.length-1&&t>=seg.L[i+1][0])i++;if(i===seg.i)return;seg.i=i;qi=seg.L[i][1];rn=seg.L[i][2];view();fill()});
A.onended=()=>{let n;if(seg){const l=seg.L[seg.L.length-1];qi=l[1];rn=l[2];n=seg.next}else n=NX(qi,rn);if(!n){rn=rep;return ui()}qi=n[0];rn=n[1];start()};
const _err=A.onerror;A.onerror=e=>{if(seg){bad=10;drop();_start();return}_err&&_err.call(A,e)};
const _stop=stop;stop=function(){gen++;drop();C.clear();bad=0;_stop.apply(this,arguments)};$('p-x').onclick=()=>stop();
if('mediaSession'in navigator){const M=navigator.mediaSession;for(const[k,f]of[['play',()=>{if(A.paused)tog()}],['pause',()=>A.pause()],['stop',()=>A.pause()]])try{M.setActionHandler(k,f)}catch(e){}
 A.addEventListener('play',()=>M.playbackState='playing');A.addEventListener('pause',()=>{if(!A.ended)M.playbackState='paused'})}
addEventListener('online',()=>{if(bad<9)bad=0;fill()});
window.khBg={get seg(){return seg},get n(){return C.size}};
})();
