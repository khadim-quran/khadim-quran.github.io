// خادم القرآن: يشتغل من غير إنترنت بعد أول فتح. الشبكة أولًا دائمًا، فالتحديثات توصل على طول.
const C='khadim-v16',WAIT=2500;
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>Promise.all(['./','index.html','mushaf.html','mushaf/muyassar.json','fonts/kfgqpc-hafs-v2.woff2','fonts/scheherazade-400.woff2','fonts/scheherazade-700.woff2','seal.webp','seal-m.webp','seal-s.webp','tools/card.js','tools/kh.js','tools/tsk.js','tools/cards.js','apple-touch-icon.png','favicon-64.png','en.html','fonts/atkinson-next.woff2','ur.html','fonts/nastaliq-urdu.woff2'].map(f=>c.match(f).then(x=>x||c.add(f)).catch(()=>{})))))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&!x.startsWith('khadim-mushaf')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;const u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||r.headers.get('range'))return;
 // ملف البيانات والأيقونات: من الشبكة مباشرة من غير ما عامل الخدمة يلمسهم، عشان كروم ياخد الأيقونة الحقيقية وقت التثبيت
 if(/\.webmanifest$|\.pdf$|\/icons\/|icon-[^/]*\.png$|\/login\.html$|\/tasmi\/v6\/(models|reference)\//.test(u.pathname))return;
 // الشبكة أولًا، لكن لا ننتظرها أكثر من WAIT: إن تأخرت فُتحت النسخة المحفوظة، والجديد يُحفظ في الخلفية للمرة القادمة
 const nav=r.mode==='navigate',old=()=>caches.match(r,{ignoreSearch:true}).then(x=>x||(nav?caches.match('index.html'):Response.error()));
 const net=fetch(r).then(res=>{const cp=res.clone();const w=res.ok?caches.open(C).then(c=>c.put(r,cp)).catch(()=>{}):0;return{res,w}});
 e.waitUntil(net.then(x=>x.w).catch(()=>{}));
 const slow=new Promise(ok=>setTimeout(()=>caches.match(r,{ignoreSearch:nav}).then(x=>x&&ok(x)).catch(()=>{}),WAIT));
 e.respondWith(Promise.race([net.then(x=>x.res).catch(old),slow]))});
// صفحة البرنامج بس هي اللي ترجع بدل أي صفحة مش موجودة؛ الصور والأيقونات ما ترجعش صفحة HTML أبدًا (ده كان ممكن يخلي كروم يعمل أيقونة بحرف «خ» بدل الأيقونة الحقيقية)
