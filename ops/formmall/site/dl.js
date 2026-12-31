(function(){
  var LS = 'gpx_dl_v1';
  function list(){ try { return JSON.parse(localStorage.getItem(LS) || '[]'); } catch (e) { return []; } }
  function keep(x){ try { var L = list().filter(function(y){ return y.orderId !== x.orderId; }); L.unshift(x); localStorage.setItem(LS, JSON.stringify(L.slice(0, 50))); } catch (e) {} }
  function b64(s){ var b = atob(s), a = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return a; }
  function ev(n, p){ try { if (window.gtag) gtag('event', n, p); } catch (e) {} }
  var TB; function crc(u){ if (!TB) { TB = []; for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; TB[n] = c >>> 0; } } var r = -1; for (var i = 0; i < u.length; i++) r = TB[(r ^ u[i]) & 255] ^ (r >>> 8); return (r ^ -1) >>> 0; }
  function dir(z){ // ZIP 목차 읽기
    var v = new DataView(z.buffer, z.byteOffset, z.byteLength), e = z.length - 22; while (e >= 0 && v.getUint32(e, true) !== 0x06054b50) e--;
    if (e < 0) throw new Error('ZIP 형식이 아닙니다');
    var n = v.getUint16(e + 10, true), at = v.getUint32(e + 16, true), size = v.getUint32(e + 12, true), p = at, L = [];
    for (var i = 0; i < n; i++) { if (v.getUint32(p, true) !== 0x02014b50) throw new Error('목차가 손상됐습니다');
      var nl = v.getUint16(p + 28, true); L.push({ m: v.getUint16(p + 10, true), crc: v.getUint32(p + 16, true), cs: v.getUint32(p + 20, true), us: v.getUint32(p + 24, true), off: v.getUint32(p + 42, true), name: new TextDecoder().decode(z.subarray(p + 46, p + 46 + nl)) });
      p += 46 + nl + v.getUint16(p + 30, true) + v.getUint16(p + 32, true); }
    return { L: L, n: n, at: at, size: size, end: e };
  }
  async function verify(z){ // 모든 파일을 풀어 손상 여부 확인
    var d = dir(z), v = new DataView(z.buffer, z.byteOffset, z.byteLength); if (!d.n) throw new Error('빈 파일입니다');
    for (var i = 0; i < d.L.length; i++) { var f = d.L[i]; if (/\/$/.test(f.name)) continue; if (/(^|\/)\.\.(\/|$)|^\//.test(f.name)) throw new Error('잘못된 파일 이름');
      var s = f.off + 30 + v.getUint16(f.off + 26, true) + v.getUint16(f.off + 28, true), b = z.slice(s, s + f.cs);
      if (f.m === 8) { if (typeof DecompressionStream === 'undefined') continue; try { b = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()); } catch (e) { throw new Error('손상된 파일: ' + f.name); } }
      else if (f.m) continue;
      if (b.length !== f.us || crc(b) !== f.crc) throw new Error('손상된 파일: ' + f.name); }
    return d;
  }
  function add(z, d, files){ // 압축하지 않은 파일을 ZIP 끝에 덧붙임
    var P = [z.subarray(0, d.at)], C = [z.subarray(d.at, d.at + d.size)], off = d.at, cs = d.size, T = new TextEncoder(), t = new Date(), tm = t.getHours() << 11 | t.getMinutes() << 5, dt = (t.getFullYear() - 1980) << 9 | (t.getMonth() + 1) << 5 | t.getDate(), n = d.n;
    files.forEach(function(f){ if (d.L.some(function(x){ return x.name === f.name; })) return; var nm = T.encode(f.name), k = crc(f.data), h = new DataView(new ArrayBuffer(30)), c = new DataView(new ArrayBuffer(46));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x800, true); h.setUint16(10, tm, true); h.setUint16(12, dt, true); h.setUint32(14, k, true); h.setUint32(18, f.data.length, true); h.setUint32(22, f.data.length, true); h.setUint16(26, nm.length, true);
      c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x800, true); c.setUint16(12, tm, true); c.setUint16(14, dt, true); c.setUint32(16, k, true); c.setUint32(20, f.data.length, true); c.setUint32(24, f.data.length, true); c.setUint16(28, nm.length, true); c.setUint32(42, off, true);
      P.push(new Uint8Array(h.buffer), nm, f.data); off += 30 + nm.length + f.data.length; C.push(new Uint8Array(c.buffer), nm); cs += 46 + nm.length; n++; });
    var e = new DataView(new ArrayBuffer(22)); e.setUint32(0, 0x06054b50, true); e.setUint16(8, n, true); e.setUint16(10, n, true); e.setUint32(12, cs, true); e.setUint32(16, off, true);
    return new Blob(P.concat(C, [new Uint8Array(e.buffer)]), { type: 'application/zip' });
  }
  async function pack(z){
    var d = await verify(z), F = [];
    return F.length ? add(z, d, F) : new Blob([z], { type: 'application/zip' });
  }
  async function get(dl){
    try {
      var r = await fetch(dl.file || ('/dl/' + dl.code + '.gpk'), { cache: 'no-store' });
      if (!r.ok) throw new Error('파일을 찾지 못했습니다');
      var buf = new Uint8Array(await r.arrayBuffer());
      var k = await crypto.subtle.importKey('raw', b64(dl.key), 'AES-GCM', false, ['decrypt']);
      var zip = new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: buf.slice(0, 12) }, k, buf.slice(12)));
      var out = await pack(zip);
    } catch (e) { ev('gip_dl_blocked', { item_id: dl.code }); throw e; }
    var a = document.createElement('a'); a.href = URL.createObjectURL(out);
    a.download = dl.code + '_서식.zip'; document.body.appendChild(a); a.click();
    setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 1500);
    ev('gip_program_download', { item_id: dl.code });
  }
  window.GPXDL = { list: list, keep: keep, get: get, pack: pack };
})();
