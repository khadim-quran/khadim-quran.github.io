// خادم القرآن: يشتغل من غير إنترنت بعد أول فتح. الشبكة أولًا دائمًا، فالتحديثات توصل على طول.
const C='khadim-v18';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','index.html','mushaf.html','mushaf/muyassar.json','fonts/kfgqpc-hafs-v2.woff2','fonts/scheherazade-400.woff2','fonts/scheherazade-700.woff2','seal.webp','seal-m.webp','seal-s.webp','tools/card.js','tools/kh.js','tools/cards.js','apple-touch-icon.png','favicon-64.png','en.html','fonts/atkinson-next.woff2','ur.html','fonts/nastaliq-urdu.woff2']).catch(()=>{})))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&!x.startsWith('khadim-mushaf')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;const u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||r.headers.get('range'))return;
 // ملف البيانات والأيقونات: من الشبكة مباشرة من غير ما عامل الخدمة يلمسهم، عشان كروم ياخد الأيقونة الحقيقية وقت التثبيت
 if(/\.webmanifest$|\.pdf$|\/icons\/|icon-[^/]*\.png$|\/login\.html$|\/tasmi\/v6\/(models|reference)\//.test(u.pathname)||/\/login$/.test(u.pathname))return;
 // Cloudflare Pages يشيل .html من العنوان: الصفحة تتحفظ وتترجع بنفس الاسم في الحالتين، والتحويل نفسه ما يتحفظش
 const nav=r.mode==='navigate',k=nav&&/\/[^\/.]+$/.test(u.pathname)?u.origin+u.pathname+'.html'+u.search:r,home=nav&&u.pathname===new URL('./',location).pathname;
 const pg=x=>x&&nav&&x.redirected?new Response(x.body,{status:x.status,statusText:x.statusText,headers:x.headers}):x;
 e.respondWith(fetch(r).then(res=>{if(res.type!=='opaqueredirect'){const cp=res.clone(),h=home&&res.ok&&res.clone();caches.open(C).then(c=>Promise.all([c.put(k,cp),h&&c.put('index.html',h)])).catch(()=>{})}return res}).catch(()=>caches.match(k,{ignoreSearch:true}).then(x=>x||(nav?caches.match('index.html'):Response.error())).then(pg)))});
// صفحة البرنامج بس هي اللي ترجع بدل أي صفحة مش موجودة؛ الصور والأيقونات ما ترجعش صفحة HTML أبدًا (ده كان ممكن يخلي كروم يعمل أيقونة بحرف «خ» بدل الأيقونة الحقيقية)
