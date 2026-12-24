const V='rezin-v18',SHELL=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','fonts/noto-serif-hebrew-hebrew-wght-normal.woff2','fonts/noto-serif-hebrew-latin-wght-normal.woff2','fonts/assistant-hebrew-wght-normal.woff2','fonts/assistant-latin-wght-normal.woff2','fonts/ruhl-he-900.woff2','img/art/gate.webp','img/art/figures.webp'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
 const r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==location.origin||/\.m4a$/.test(u.pathname)||r.headers.has('range'))return;
 if(/\.json$/.test(u.pathname)||r.mode==='navigate'){e.respondWith((r.mode==='navigate'?fetch(r.url,{cache:'no-cache'}).then(x=>x.redirected?fetch(r):x):fetch(r)).then(x=>{const c=x.clone();caches.open(V).then(k=>k.put(r,c));return x}).catch(()=>caches.match(r).then(m=>m||caches.match('index.html'))));return}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>{const c=x.clone();caches.open(V).then(k=>k.put(r,c));return x})));
});
