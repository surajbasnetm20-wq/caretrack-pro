const VERSION='6.1.4';
const PREFIX='caretrack-shell:'+self.registration.scope+':';
const CACHE=PREFIX+VERSION;
const FILES=['./','./index.html','./style.css','./app.js','./ultimate.js','./native.js','./polish.js','./smart.js','./premium.js','./scan.js','./payslip.js','./redesign.js','./payroll-sync.js','./update.js','./manifest.json','./icon-192.png','./icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(new URL(f,self.registration.scope),{cache:'reload'}))))));
self.addEventListener('message',e=>{if(e.data?.type==='VERSION')e.ports[0]?.postMessage({version:VERSION});if(e.data?.type==='ACTIVATE')e.waitUntil(self.skipWaiting());});
self.addEventListener('activate',e=>e.waitUntil((async()=>{await self.clients.claim();const keys=await caches.keys();await Promise.all(keys.filter(k=>k!==CACHE&&k.startsWith(PREFIX)).map(k=>caches.delete(k)));})()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||!u.href.startsWith(self.registration.scope))return;if(u.pathname.endsWith('/version.json')){e.respondWith(fetch(e.request,{cache:'no-store'}));return;}const known=FILES.some(f=>new URL(f,self.registration.scope).pathname===u.pathname);if(e.request.mode==='navigate'||known)e.respondWith((async()=>{const c=await caches.open(CACHE);const r=await c.match(e.request.mode==='navigate'?new URL('./index.html',self.registration.scope):e.request,{ignoreSearch:true});return r||fetch(e.request);})());});
