(function(){'use strict';var $=function(i){return document.getElementById(i)},K='gip-onetap',pos=null;
function say(t){$('ms').textContent=t}
var s={};try{s=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){}
$('sv').checked=!!s.on;if(s.on){$('ph').value=String(s.p||'');$('nm').value=String(s.n||'')}
function num(){return $('ph').value.replace(/[^\d+,;]/g,'').split(/[,;]/).filter(function(x){return/^\+?\d{8,13}$/.test(x)})}
function keep(){try{$('sv').checked?localStorage.setItem(K,JSON.stringify({on:1,p:$('ph').value,n:$('nm').value})):localStorage.removeItem(K)}catch(e){}}
['ph','nm'].forEach(function(i){$(i).addEventListener('input',function(){keep();show()})});$('sv').onchange=keep;
function msg(k){var n=$('nm').value.trim(),h=new Date(),t=h.getHours()+'시 '+('0'+h.getMinutes()).slice(-2)+'분';var x={ok:'잘 있습니다.',call:'시간 날 때 전화해 주세요.',come:'도움이 필요합니다. 전화를 먼저 해 주세요.',here:'지금 여기에 있습니다.'}[k];return(n?n+': ':'')+x+' ('+t+')'+((k=='here'||k=='come')&&pos?'\n위치 https://maps.google.com/?q='+pos[0].toFixed(5)+','+pos[1].toFixed(5)+'\n오차 약 '+Math.round(pos[2])+'m':'')}
function show(){$('pv').textContent=msg('ok')}
function send(k){var l=num();if(!l.length){say('받는 사람 번호를 먼저 적어 주세요.');return $('ph').focus()}var t=msg(k),i=/iPhone|iPad|Mac/.test(navigator.userAgent);$('pv').textContent=t;say('문자 앱이 열리면 보내기를 눌러 주세요. 눌러야 전해집니다.');location.href='sms:'+l.join(',')+(i?'&':'?')+'body='+encodeURIComponent(t)}
function where(f){pos=null;if(!navigator.geolocation){say('이 기기는 위치를 알려 주지 못합니다.');return f()}say('위치를 찾고 있습니다.');navigator.geolocation.getCurrentPosition(function(p){pos=[p.coords.latitude,p.coords.longitude,p.coords.accuracy];f()},function(){say('위치를 찾지 못했습니다.');f()},{enableHighAccuracy:true,timeout:8000,maximumAge:30000})}
document.querySelectorAll('[data-k]').forEach(function(b){b.onclick=function(){var k=this.dataset.k;if(!num().length){say('받는 사람 번호를 먼저 적어 주세요.');return $('ph').focus()}if(k=='here')where(function(){pos?send(k):say('위치를 찾지 못했습니다. 위치 사용을 켜거나 아래 전화해 주세요 단추를 쓰세요.')});else if(k=='come')where(function(){send(k)});else send(k)}});show()})();
