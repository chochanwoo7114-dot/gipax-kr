/* 버그 파멸 앱 — 인터넷이 없어도 열리게 보관. 파일을 바꾸면 V 를 올림 */
var V='bugzero-3',A=['./','data.js','check.html','mark.png','mark-192.png','manifest.webmanifest'];
self.addEventListener('install',function(e){e.waitUntil(caches.open(V).then(function(c){return c.addAll(A)}).then(function(){return self.skipWaiting()}))});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.filter(function(x){return x.indexOf('bugzero-')===0&&x!==V}).map(function(x){return caches.delete(x)}))}).then(function(){return self.clients.claim()}))});
self.addEventListener('fetch',function(e){var u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||u.pathname.indexOf('/bugzero/')!==0||/\.zip$/.test(u.pathname))return;
e.respondWith(fetch(e.request).then(function(r){if(r.ok){var c=r.clone();caches.open(V).then(function(x){x.put(u.pathname,c)})}return r}).catch(function(){return caches.match(u.pathname).then(function(m){return m||(e.request.mode==='navigate'?caches.match('/bugzero/'):Response.error())})}))});
