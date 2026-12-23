/* 한류지금 · 100 Prides of Korea (2026-12-14)
   20 sections × 5 photos, rolling slideshow under the hero video.
   Photos: Wikimedia Commons (free licenses). Image via Special:FilePath; author/license credit loaded from the Commons API. */
(function () {
  'use strict';
  var S = [
    ['Royal Palaces', '궁궐', ['Gyeonghoeru (Royal Banquet Hall) at Gyeongbokgung Palace, Seoul.jpg', 'Front view of the Imperial Throne Hall Geunjeongjeon at Gyeongbokgung Palace with blue sky in Seoul.jpg', 'Hyangwonjeong Pavilion and Chwihyanggyo Bridge at Gyeongbokgung Palace with blue sky in Seoul.jpg', 'Front view of Jibokjae Hall under blue sky at Gyeongbokgung Palace in Seoul.jpg', 'Exterior front view of Daejojeon Hall of Changdeokgung Palace with blue sky in Seoul.jpg']],
    ['World Heritage', '세계유산', ['Banya yeonji pond water reflection of bridge and trees under blue sky at Bulguksa Gyeongju South Korea.jpg', 'Geungnakjeon, Bulguksa 01.jpg', 'Hwaseong Fortress 01.jpg', 'Jongmyo Shrine 03.jpg', 'Gochang Dolmens, South Korea.jpg']],
    ['Hanok Villages', '한옥 마을', ['Bukchon-ro 11-gil street with hanok houses at blue hour in Bukchon Hanok Village Seoul.jpg', 'Traditional hanok houses at golden hour in Bukchon Hanok Village in Seoul.jpg', 'Jeonju Hanok Maeul 02.jpg', 'Jeonju Hanok Village 20230408 006.jpg', 'Bukchon-ro 11-gil street with hanok houses at sunrise in Bukchon Hanok Village Seoul.jpg']],
    ['Hanbok', '한복', ['Female Hanbok From South Korea.jpg', 'Muslim Women in Hanbok visiting the Gyeongbokgung Palace.jpg', 'Woman wearing white, Gyeongbok Palace, Korea.jpg', 'Wongwt 雲峴宮 (16942617789).jpg', 'Gatekeeper Patrol (수문장 순라의식) - panoramio - 골뱅이 (1).jpg']],
    ['Mountains', '산', ['Landscape in Seoraksan National Park 1.jpg', 'Seoraksan in the Fall 2- 설악산 단풍.jpg', 'Winter Hallasan Summit.jpg', 'Hallasan Above.jpg', 'Naejangsan Pavilion 2.jpg']],
    ['Islands', '섬', ['Seongsan Ilchulbong from the air.jpg', 'Seongsan Ilchulbong 01.jpg', 'Hydrangea macrophylla in front of Seongsan Ilchulbong volcano at blue hour in Jeju Island South Korea.jpg', 'KOCIS Ulleungdo, or Ulleung Island (4925987614).jpg', 'Ulleungdo, Ulleung-gun, South Korea (11177344706).jpg']],
    ['Seas & Coasts', '바다와 해안', ['Haeundae Beach in Busan.jpg', 'Haeundae Beach NightView.jpg', 'Gwangan Bridge and Gwangalli Beach - Gwangalli2721.jpg', 'Suncheon Ecological Bay- 순천만습지.jpg', 'Panorama of Reed fields in Suncheon bay.jpg']],
    ['Four Seasons', '사계절', ['Jinhae Cherry Blossoms.jpg', 'Jinhae(鎮海) Cherry Blossom (6930760068).jpg', 'Boseong Green Tea Field in summer 2017.jpg', 'Seoraksan National Park (187188929).jpeg', 'Hallasan slope (2025-01).jpg']],
    ['K-Pop', 'K-팝', ['KCON JEJU 2015 stadium before concert 4.jpg', 'KCON JEJU 2015, stadium concert, Shinhwa.jpg', 'KCON JEJU 2015, stadium concert, Block B.jpg', 'DFC 3545 A vibrant concert stage bathed in pink and blue lights with dancers performing in front of a large illuminated BLACKPINK sign.jpg', 'KOCIS Korean wave, hallyu in Singapore (5838660086).jpg']],
    ['K-Drama & Film Spots', 'K-드라마 촬영지', ['Marine drama filming location in Changwon.jpg', 'Marine drama filming location in Changwon 2.jpg', 'The first coffeeprince shop in restaurants of Location.JPG', 'Korea Namsan NTower 06 (13238790903).jpg', 'Suncheon City - Suncheon2996.jpg']],
    ['K-Food', 'K-푸드', ['Korean cuisine-Bibimbap-01.jpg', 'Korean cuisine-Kimchi varieties-01.jpg', 'Korean barbecue-Samgyeopsal-02.jpg', 'Korean.snacks-Tteokbokki-08.jpg', 'Korean pancakes and pan-fried foods at Gwangjang Market.jpg']],
    ['Markets & Street Food', '시장과 길거리 음식', ['Seoul, Jongno District, Gwangjang Market, Jeon.jpg', 'Myeongdong night market seoul 1.jpg', 'Myeongdong, Seoul - Myeongdong3165.jpg', 'Dongdaemun-korean-food-9.jpg', 'Korean.snacks-Tteokbokki-01.jpg']],
    ['Temples & Tea', '사찰과 차', ['Haeinsa Temple 01.jpg', 'Haeinsa Temple 08.jpg', 'Courtyard of colorful paper lanterns and shadow patterns at Bulguksa temple Gyeongju South Korea.jpg', 'Boseong Green Tea Field.jpg', 'Korea-Boseong-Green.tea-06.jpg']],
    ['Hangul', '한글', ['Hunminjeongeumhaerye.jpg', 'Hunminjeongeum Haerye 03.jpg', 'Hunminjeongeum Haerye 10.jpg', 'Statue of King Sejong.jpg', 'King sejong the great gwanghwamun square police-859145.jpg']],
    ['Modern Seoul', '오늘의 서울', ['Lotte World Tower and Namsan Tower in Seoul.jpg', 'N Seoul Tower Panorama Night.jpg', 'Dongdaemun Design Plaza at night, Seoul, Korea.jpg', 'Banpo Moonlight Rainbow Fountain.jpg', 'Seoul View 2017.jpg']],
    ['Busan', '부산', ['Colorful houses in Gamcheon Culture Village at sunset in Busan South Korea.jpg', 'Gamcheon culture village view.jpg', 'Gwangan Bridge seen Marine City at Night 01.jpg', 'Haeundae Beach and Haeundae LCT The Sharp.jpg', 'Busan Gamcheon Village 2022-10-09.jpg']],
    ['Festivals', '축제', ['Lotus Lantern Festival (Seoul) 01.jpg', 'Lotus Lantern Festival at Jogyesa, Seoul.jpg', 'Korea-Boryeong Mud Festival-01.jpg', 'Andong Mask Dance Festival 2006-02.jpg', '53rd annual Jinhae Cherry Blossom Festival 150402-N-JN652-406.jpg']],
    ['Traditional Arts', '전통 공연', ['Samul Nori Namdo.jpg', 'Korea-Samul nori-01.jpg', 'Korean.Dance-Buchaechum-01.jpg', 'Hahoe-folk-village-mask-dance.jpg', 'Korean Ka Ya Kum (Gayageum), Traditional 12-string Instrument.jpg']],
    ['Taekwondo', '태권도', ['KATUSA Friendship Week Taekwondo Demonstration (9096342).jpg', 'KATUSA Friendship Week Taekwondo Demonstration (9096353).jpg', 'KATUSA Friendship Week Taekwondo Demonstration (9096361).jpg', 'Taekwondo team performs demonstration (9774257).jpg', 'Taekwondo team performs demonstration (9774253).jpg']],
    ['Craft & Innovation', '공예와 기술', ['Goryeo celadon 12C Korean incense burner with a duck lid and lotus.jpg', 'Goryeo Dynasty celadon 121.jpg', 'KTX in Seoul.jpg', 'KTX-Sancheon.jpg', 'Incheon International Airport Terminal 1 Departure.jpg']]
  ];
  var D = document, $ = function (id) { return D.getElementById(id); };
  var E = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var U = {};
  var src = function (t, w) { var u = U[t]; if (u) return w <= 330 ? u.replace(/\/960px-/, '/250px-') : u; return 'https://commons.wikimedia.org/wiki/Special:FilePath/' + encodeURIComponent(t) + '?width=' + (w <= 330 ? 250 : 960); };
  var page = function (t) { return 'https://commons.wikimedia.org/wiki/File:' + encodeURIComponent(t.replace(/ /g, '_')); };
  var ALL = []; S.forEach(function (s, si) { s[2].forEach(function (t, pi) { ALL.push({ s: si, p: pi, t: t }); }); });
  var CR = {};

  function css() {
    var s = D.createElement('style'); s.id = 'kp100-css';
    s.textContent = '#kp100{margin-top:14px;background:#0E1630;color:#fff;border-radius:18px;padding:14px;box-shadow:0 10px 26px rgba(14,22,48,.25)}' +
      '#kp100 .kh{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin:0 0 8px}#kp100 .kh b{font:800 17px/1.2 "Noto Sans KR",system-ui,sans-serif;letter-spacing:.02em}#kp100 .kh span{font-size:12px;color:#9FB3E8}' +
      '#kp100 .stage{position:relative;aspect-ratio:16/10;border-radius:12px;overflow:hidden;background:#1B2550}' +
      '#kp100 .stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .8s}#kp100 .stage img.on{opacity:1}' +
      '#kp100 .cap{position:absolute;left:0;right:0;bottom:0;padding:26px 12px 9px;background:linear-gradient(transparent,rgba(0,0,0,.78))}#kp100 .cap em{display:block;font-style:normal;font-size:11.5px;color:#FDE68A;font-weight:800;letter-spacing:.06em}#kp100 .cap strong{display:block;font-size:15px;line-height:1.3}' +
      '#kp100 .num{position:absolute;right:10px;top:10px;background:rgba(0,0,0,.55);border-radius:999px;padding:3px 9px;font:800 12px monospace}' +
      '#kp100 .nav{position:absolute;top:50%;transform:translateY(-50%);width:36px;height:36px;border-radius:50%;border:0;background:rgba(0,0,0,.45);color:#fff;font-size:18px;cursor:pointer}#kp100 .pv{left:8px}#kp100 .nx{right:8px}' +
      '#kp100 .secs{display:flex;gap:6px;overflow-x:auto;padding:10px 0 4px;scrollbar-width:thin}#kp100 .secs button{flex:0 0 auto;min-height:32px;border-radius:999px;border:1px solid #33407A;background:transparent;color:#C9D4FF;font:700 12px "Noto Sans KR",sans-serif;padding:4px 11px;cursor:pointer}#kp100 .secs button[aria-pressed=true]{background:#FDE68A;color:#0E1630;border-color:#FDE68A}' +
      '#kp100 .roll{overflow:hidden;margin-top:6px;mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}#kp100 .roll .tr{display:flex;gap:6px;width:max-content;animation:kpRoll 160s linear infinite}#kp100 .roll:hover .tr{animation-play-state:paused}' +
      '#kp100 .roll button{flex:0 0 auto;width:92px;height:58px;padding:0;border:2px solid transparent;border-radius:8px;overflow:hidden;cursor:pointer;background:#1B2550}#kp100 .roll button.on{border-color:#FDE68A}#kp100 .roll img{width:100%;height:100%;object-fit:cover;display:block}' +
      '@keyframes kpRoll{to{transform:translateX(-50%)}}#kp100 .cr{margin:8px 0 0;font-size:10.5px;color:#8A9BCF;line-height:1.5;min-height:1.5em}#kp100 .cr a{color:#B8C6F5}' +
      '@media (prefers-reduced-motion:reduce){#kp100 .roll .tr{animation:none}#kp100 .stage img{transition:none}}';
    D.head.appendChild(s);
  }
  function mount() {
    var fig = D.querySelector('.hero.kw .kw-stage'); if (!fig || $('kp100')) return;
    css();
    var box = D.createElement('div'); box.id = 'kp100'; box.setAttribute('translate', 'yes'); box.className = '';
    box.innerHTML = '<div class="kh"><b>100 Prides of Korea</b><span>20 themes · 100 photos</span></div>' +
      '<div class="stage" id="kpSt" aria-live="polite"><img id="kpA" alt=""><img id="kpB" alt=""><span class="num" id="kpN"></span><div class="cap"><em id="kpS"></em><strong id="kpT"></strong></div>' +
      '<button type="button" class="nav pv" id="kpPv" aria-label="Previous photo">‹</button><button type="button" class="nav nx" id="kpNx" aria-label="Next photo">›</button></div>' +
      '<div class="secs" id="kpSecs" role="group" aria-label="20 themes">' + S.map(function (s, i) { return '<button type="button" data-s="' + i + '" aria-pressed="false">' + E(s[0]) + '</button>'; }).join('') + '</div>' +
      '<div class="roll" aria-hidden="true"><div class="tr" id="kpRoll"></div></div><p class="cr" id="kpCr"></p>';
    fig.appendChild(box);
    var cur = -1, flip = false, timer = null;
    function title(t) { return t.replace(/\.(jpe?g)$/i, '').replace(/\s*\(\d{5,}\)|\s*\d{6,}[\s\d-]*|-panoramio.*$| - Flickr.*$/gi, '').replace(/[_-]+/g, ' ').replace(/\s+/g, ' ').trim(); }
    function show(i) {
      i = (i + ALL.length) % ALL.length; if (i === cur) return; cur = i;
      var o = ALL[i], s = S[o.s];
      var nxt = flip ? $('kpA') : $('kpB'), now = flip ? $('kpB') : $('kpA'); flip = !flip;
      nxt.onload = function () { nxt.classList.add('on'); now.classList.remove('on'); };
      nxt.src = src(o.t, 900); nxt.alt = s[0] + ' — ' + title(o.t);
      $('kpS').textContent = (o.s + 1) + '. ' + s[0] + ' · ' + s[1];
      $('kpT').textContent = title(o.t);
      $('kpN').textContent = (i + 1) + ' / 100';
      [].forEach.call($('kpSecs').children, function (b) { b.setAttribute('aria-pressed', String(+b.dataset.s === o.s)); });
      [].forEach.call($('kpRoll').children, function (b) { b.classList.toggle('on', +b.dataset.i === i); });
      var c = CR[o.t];
      $('kpCr').innerHTML = 'Photo: ' + (c ? E(c.a) + ' · ' + E(c.l) + ' · ' : '') + '<a href="' + page(o.t) + '" target="_blank" rel="noopener">Wikimedia Commons</a>';
    }
    function play() { clearInterval(timer); timer = setInterval(function () { show(cur + 1); }, 3800); }
    $('kpPv').addEventListener('click', function () { show(cur - 1); play(); });
    $('kpNx').addEventListener('click', function () { show(cur + 1); play(); });
    $('kpSecs').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; show(+b.dataset.s * 5); play(); });
    $('kpRoll').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; show(+b.dataset.i); play(); });
    var st = $('kpSt'); st.addEventListener('mouseenter', function () { clearInterval(timer); }); st.addEventListener('mouseleave', play);
    /* 저작자·라이선스 표시 */
    function credits(list) {
      var u = 'https://commons.wikimedia.org/w/api.php?action=query&format=json&origin=*&prop=imageinfo&iiprop=extmetadata|url&iiurlwidth=960&iiextmetadatafilter=Artist|LicenseShortName&titles=' + encodeURIComponent(list.map(function (t) { return 'File:' + t; }).join('|'));
      fetch(u).then(function (r) { return r.json(); }).then(function (j) {
        var n = {}; (j.query.normalized || []).forEach(function (x) { n[x.to] = x.from; });
        Object.values(j.query.pages || {}).forEach(function (p) {
          var m = p.imageinfo && p.imageinfo[0].extmetadata; if (!m) return;
          var key = (n[p.title] || p.title).replace(/^File:/, '');
          var a = D.createElement('div'); a.innerHTML = (m.Artist && m.Artist.value) || '';
          if (p.imageinfo[0].thumburl) U[key] = p.imageinfo[0].thumburl;
          CR[key] = { a: (a.textContent || 'Unknown author').trim().slice(0, 60), l: (m.LicenseShortName && m.LicenseShortName.value) || '' };
        });
        done++; if (done === need) start();
      }).catch(function () { done++; if (done === need) start(); });
    }
    var ts = ALL.map(function (o) { return o.t; }), done = 0, need = Math.ceil(ts.length / 50), started = false;
    function start() { if (started) return; started = true;
      var th = ALL.map(function (o, i) { return '<button type="button" tabindex="-1" data-i="' + i + '" aria-label="' + (i + 1) + '번째 그림 보기"><img src="' + src(o.t, 250) + '" alt="" loading="lazy" width="92" height="58"></button>'; }).join('');
      $('kpRoll').innerHTML = th + th; show(0); play(); }
    setTimeout(start, 6000);
    for (var k = 0; k < ts.length; k += 50) credits(ts.slice(k, k + 50));
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', mount); else mount();
})();
