// خادم القرآن: يشتغل من غير إنترنت بعد أول فتح. الشبكة أولًا دائمًا، فالتحديثات توصل على طول.
const C='khadim-v16',WAIT=2000;let lag=0;
const L=['./','index.html','mushaf.html','mushaf/muyassar.json','fonts/kfgqpc-hafs-v2.woff2','fonts/scheherazade-400.woff2','fonts/scheherazade-700.woff2','seal.webp','seal-m.webp','seal-s.webp','tools/card.js','tools/kh.js','tools/tsk.js','tools/cards.js','apple-touch-icon.png','favicon-64.png','en.html','fonts/atkinson-next.woff2','ur.html','fonts/nastaliq-urdu.woff2'];
// التثبيت لا ينتظر تحميل شيء، فيعمل الإصلاح فورًا. والملفات تُحفظ بعد فتح الصفحة، واحدًا واحدًا، ولا تُحذف النسخة القديمة إلا بعد اكتمال الجديدة
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const nap=t=>new Promise(ok=>setTimeout(ok,t)),find=async(r,o)=>(await(await caches.open(C)).match(r,o))||caches.match(r,o);
// لو فُتحت نسخة محفوظة ثم نزلت أحدث منها، تُبلَّغ الصفحة (tools/kh.js)
const tag=r=>(r.headers.get('etag')||r.headers.get('last-modified')||'').replace(/^W\//,'');
let busy=0;const warm=async()=>{if(busy)return;busy=1;try{const c=await caches.open(C);let all=1;for(const f of L)if(!await c.match(f))await c.add(f).catch(()=>{all=0});
 if(all)for(const k of await caches.keys())if(k!==C&&!k.startsWith('khadim-mushaf'))await caches.delete(k)}finally{busy=0}};
self.addEventListener('fetch',e=>{const r=e.request;const u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||r.headers.get('range'))return;
 // ملف البيانات والأيقونات: من الشبكة مباشرة من غير ما عامل الخدمة يلمسهم، عشان كروم ياخد الأيقونة الحقيقية وقت التثبيت
 if(/\.webmanifest$|\.pdf$|\/icons\/|icon-[^/]*\.png$|\/login\.html$|\/tasmi\/v6\/(models|reference)\//.test(u.pathname))return;
// الشبكة أولًا، لكن لا ننتظر الملف كاملًا أكثر من WAIT: إن تأخر فُتحت النسخة المحفوظة، والجديد يُحفظ في الخلفية للمرة القادمة. وبعد أول تأخر لا ننتظر دقيقة كاملة
 const nav=r.mode==='navigate',old=()=>find(r,{ignoreSearch:true}).then(x=>x||(nav?find('index.html'):Response.error()));
 const net=fetch(r).then(res=>{const cp=res.clone();return{res,w:res.ok?caches.open(C).then(c=>c.put(r,cp)).catch(()=>{}):0}});
 e.waitUntil(net.then(x=>x.w).catch(()=>{}));if(nav)e.waitUntil(net.then(x=>x.w).then(()=>nap(15000)).then(warm).catch(()=>{}));
 e.respondWith((async()=>{const hit=await find(r,{ignoreSearch:nav}).catch(()=>0),live=net.then(x=>x.res).catch(old);
  if(hit)return Promise.race([net.then(async x=>{await x.w;return x.res}).catch(()=>hit),nap(Date.now()-lag<6e4?250:WAIT).then(()=>{lag=Date.now();if(nav)e.waitUntil(net.then(async x=>{await x.w;if(x.res.ok&&tag(x.res)&&tag(x.res)!==tag(hit)){const w=await self.clients.get(e.resultingClientId);w&&w.postMessage({khNew:1})}}).catch(()=>{}));return hit})]);
  return nav?live:Promise.race([live,nap(Date.now()-lag<6e4?1500:4000).then(()=>find(r,{ignoreSearch:true})).then(x=>x||live)])})())});
// صفحة البرنامج بس هي اللي ترجع بدل أي صفحة مش موجودة؛ الصور والأيقونات ما ترجعش صفحة HTML أبدًا (ده كان ممكن يخلي كروم يعمل أيقونة بحرف «خ» بدل الأيقونة الحقيقية)
