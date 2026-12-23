// خادم القرآن: يشتغل من غير إنترنت بعد أول فتح. الشبكة أولًا دائمًا، فالتحديثات توصل على طول.
const C='khadim-v5';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','index.html','fonts/kfgqpc-hafs-v2.woff2','fonts/scheherazade-400.woff2','fonts/scheherazade-700.woff2','seal.webp','icon-192.png','en.html','fonts/atkinson-next.woff2','ur.html','fonts/nastaliq-urdu.woff2']).catch(()=>{})))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(C).then(c=>c.put(r,cp)).catch(()=>{});return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(x=>x||caches.match('index.html'))))});
