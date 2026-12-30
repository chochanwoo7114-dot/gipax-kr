/* 요청서를 보낸 뒤 다시 연락할 날. 고른 날짜는 이 기기에만 남긴다 */
(function(){
var $=function(i){return document.getElementById(i)},d=$('ag-d'),n=$('ag-n'),o=$('ag-o'),b=$('ag-b'),K='teum124again';if(!d)return;
var p=function(x){return String(x).padStart(2,'0')},iso=function(t){return t.getFullYear()+'-'+p(t.getMonth()+1)+'-'+p(t.getDate())};
try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s){d.value=s.d||'';n.value=s.n||'7'}}catch(e){}
function when(){if(!d.value)return null;var a=d.value.split('-').map(Number);return new Date(a[0],a[1]-1,a[2]+Number(n.value))}
function show(){var t=when();b.hidden=!t;if(!t){o.textContent='보낸 날을 고르면 다시 연락할 날이 나옵니다.';return}
var c=new Date();c.setHours(0,0,0,0);var k=Math.round((t-c)/864e5);
o.textContent=t.getFullYear()+'년 '+(t.getMonth()+1)+'월 '+t.getDate()+'일('+'일월화수목금토'[t.getDay()]+'). '+(k>0?k+'일 남았습니다.':k?'지난 날짜입니다. 답이 없었다면 오늘 연락하세요.':'오늘입니다.')}
function keep(){try{localStorage.setItem(K,JSON.stringify({d:d.value,n:n.value}))}catch(e){}show()}
d.addEventListener('input',keep);n.addEventListener('change',keep);
b.addEventListener('click',function(){var t=when();if(!t)return;var z=iso(t).replace(/-/g,''),e=new Date(t.getFullYear(),t.getMonth(),t.getDate()+1);
var v=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//GIP//teum//KO','BEGIN:VEVENT','UID:124-again-'+z+'@gipax.kr','DTSTAMP:'+iso(new Date()).replace(/-/g,'')+'T000000Z','DTSTART;VALUE=DATE:'+z,'DTEND;VALUE=DATE:'+iso(e).replace(/-/g,''),'SUMMARY:보증금 요청서 답 확인하고 다시 연락하기','END:VEVENT','END:VCALENDAR'].join('\r\n');
var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([v],{type:'text/calendar'}));a.download='gip-again.ics';a.click();$('say').textContent='내려받은 파일을 열면 달력에 들어갑니다.';setTimeout(function(){$('say').textContent=''},4000)});
show();
})();
