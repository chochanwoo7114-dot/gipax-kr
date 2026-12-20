/* 중소기업 지원 포털 — 홈 화면 설치용 서비스 워커(인터넷 연결 시 항상 최신 화면, 끊겼을 때만 마지막 화면) */
var C='gip-portal-v1';
self.addEventListener('install',function(e){self.skipWaiting()});
self.addEventListener('activate',function(e){e.waitUntil(self.clients.claim())});
self.addEventListener('fetch',function(e){
  var r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin||r.mode!=='navigate')return;
  e.respondWith(fetch(r).then(function(res){var cp=res.clone();caches.open(C).then(function(c){c.put(r,cp)});return res}).catch(function(){return caches.match(r)}));
});
