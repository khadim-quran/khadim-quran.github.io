// خادم القرآن: يشتغل من غير إنترنت بعد أول فتح. الشبكة أولًا دائمًا، فالتحديثات توصل على طول.
const C='khadim-v16',WAIT=2000;let lag=0;
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>Promise.all(['./','index.html','mushaf.html','mushaf/muyassar.json','fonts/kfgqpc-hafs-v2.woff2','fonts/scheherazade-400.woff2','fonts/scheherazade-700.woff2','seal.webp','seal-m.webp','seal-s.webp','tools/card.js','tools/kh.js','tools/tsk.js','tools/cards.js','apple-touch-icon.png','favicon-64.png','en.html','fonts/atkinson-next.woff2','ur.html','fonts/nastaliq-urdu.woff2'].map(f=>c.match(f).then(x=>x||c.add(f)).catch(()=>{})))))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&!x.startsWith('khadim-mushaf')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;const u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||r.headers.get('range'))return;
 // ملف البيانات والأيقونات: من الشبكة مباشرة من غير ما عامل الخدمة يلمسهم، عشان كروم ياخد الأيقونة الحقيقية وقت التثبيت
 if(/\.webmanifest$|\.pdf$|\/icons\/|icon-[^/]*\.png$|\/login\.html$|\/tasmi\/v6\/(models|reference)\//.test(u.pathname))return;
// الشبكة أولًا، لكن لا ننتظر الملف كاملًا أكثر من WAIT: إن تأخر فُتحت النسخة المحفوظة، والجديد يُحفظ في الخلفية للمرة القادمة. وبعد أول تأخر لا ننتظر دقيقة كاملة
 const nav=r.mode==='navigate',old=()=>caches.match(r,{ignoreSearch:true}).then(x=>x||(nav?caches.match('index.html'):Response.error()));
 const net=fetch(r).then(res=>{const cp=res.clone();return{res,w:res.ok?caches.open(C).then(c=>c.put(r,cp)).catch(()=>{}):0}}),nap=t=>new Promise(ok=>setTimeout(ok,t));
 e.waitUntil(net.then(x=>x.w).catch(()=>{}));
 e.respondWith((async()=>{const hit=await caches.match(r,{ignoreSearch:nav}).catch(()=>0),live=net.then(x=>x.res).catch(old);
  if(hit)return Promise.race([net.then(async x=>{await x.w;return x.res}).catch(()=>hit),nap(Date.now()-lag<6e4?250:WAIT).then(()=>{lag=Date.now();return hit})]);
  return nav?live:Promise.race([live,nap(4000).then(()=>caches.match(r,{ignoreSearch:true})).then(x=>x||live)])})())});
// صفحة البرنامج بس هي اللي ترجع بدل أي صفحة مش موجودة؛ الصور والأيقونات ما ترجعش صفحة HTML أبدًا (ده كان ممكن يخلي كروم يعمل أيقونة بحرف «خ» بدل الأيقونة الحقيقية)
