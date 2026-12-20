/* 지팍스 프로그램 내려받기 — 결제 완료 때 받은 상품 열쇠로 암호화 파일(pay/dl/<코드>.gpk)을 풀어 ZIP 으로 저장 */
(function(){
  var LS = 'gpx_dl_v1';
  function list(){ try { return JSON.parse(localStorage.getItem(LS) || '[]'); } catch (e) { return []; } }
  function keep(x){ try { var L = list().filter(function(y){ return y.orderId !== x.orderId; }); L.unshift(x); localStorage.setItem(LS, JSON.stringify(L.slice(0, 50))); } catch (e) {} }
  function b64(s){ var b = atob(s), a = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return a; }
  async function get(dl){
    var r = await fetch(dl.file || ('/pay/dl/' + dl.code + '.gpk'), { cache: 'no-store' });
    if (!r.ok) throw new Error('파일을 찾지 못했습니다');
    var buf = new Uint8Array(await r.arrayBuffer());
    var k = await crypto.subtle.importKey('raw', b64(dl.key), 'AES-GCM', false, ['decrypt']);
    var zip = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: buf.slice(0, 12) }, k, buf.slice(12));
    var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([zip], { type: 'application/zip' }));
    a.download = dl.code + '_프로그램.zip'; document.body.appendChild(a); a.click();
    setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 1500);
    try { if (window.gtag) gtag('event', 'gip_program_download', { item_id: dl.code }); } catch (e) {}
  }
  window.GPXDL = { list: list, keep: keep, get: get };
})();
