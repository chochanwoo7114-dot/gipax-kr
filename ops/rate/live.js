/* 금융감독원 금융상품한눈에에서 그때그때 불러온다. 받은 금리는 이 화면이 열려 있는 동안만 쓰고 어디에도 저장하지 않는다.
   안 되면 rate.json(조회한 날짜가 적힌 자료)을 그대로 쓴다. 사업자대출(b)과 신협은 분류가 달라 불러오지 않는다. */
window.RL=(function(){'use strict';var U='https://rate-live-production.up.railway.app/r?',LV={},T={},F={},GN={B:'은행',S:'저축은행',I:'보험',C:'카드와 캐피탈',U:'신협'};
var A=[['케이비','kb'],['디비','db'],['엔에이치','nh'],['아이엠','im'],['비엔케이','bnk'],['제이비','jb'],['비씨','bc'],['오케이','ok'],['에이비엘','abl'],['화재해상보험','화재'],['해상화재보험','해상'],['생명보험','생명']],X={'한국스탠다드차타드은행':'sc제일은행','중소기업은행':'ibk기업은행','농협은행':'nh농협은행','수협은행':'sh수협은행'};
function bare(s){return String(s).replace(/주식회사|\(주\)|㈜/g,'').trim()}
function nz(s){s=bare(s).replace(/\s/g,'').toLowerCase();A.forEach(function(a){s=s.replace(a[0],a[1])});return X[s]||s}
function row(k,i,x){var n=x[2];if(k=='d')return[i,n,x[3],x[4],x[5]||'제한없음'];if(k=='s')return[i,n,x[3],x[4],String(x[6]).replace('적립식',''),x[5]||'제한없음'];if(k=='c')return[i,x[5]||n,x[3].join('/'),x[4]];return[i,n,x[3],x[4],x[5]]}
function one(D,id){if(T[id]&&Date.now()-T[id]<6e5)return Promise.resolve(false);if(F[id])return F[id];var k=id[0],g=id[1],c=window.AbortController?new AbortController():null,tm=setTimeout(function(){c&&c.abort()},25000);
return F[id]=fetch(U+'k='+k+'&g='+g,c?{signal:c.signal}:{}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){var old=(D.p[id]||[]).length;if(!j.r||!j.r.length||j.r.length<old*.6)throw 0;var m={};D.co.forEach(function(c,i){if(c[1]==g)m[nz(c[0])]=i});
D.p[id]=j.r.map(function(x){var n=nz(x[1]);if(m[n]==null){m[n]=D.co.length;D.co.push([bare(x[1]).replace('생명보험','생명'),g,'',''])}return row(k,m[n],x)});LV[id]=j.at;return true}).catch(function(){return false}).then(function(v){clearTimeout(tm);T[id]=Date.now();delete F[id];return v})}
function day(s){return String(s).slice(0,10).replace(/-/g,'.')}
return{ids:function(k,gs){return'dshjc'.indexOf(k)<0?[]:gs.filter(function(g){return g!='U'&&!(g=='I'&&(k=='d'||k=='s'))&&!(g=='C'&&k!='c')}).map(function(g){return k+g})},
load:function(D,ids,done){Promise.all(ids.map(function(i){return one(D,i)})).then(function(v){if(v.some(Boolean))done()})},
has:function(i){return!!LV[i]},
/* 언제 금리인지 한 줄로 */
when:function(D,k,gs){var a=[],b=[],t='';gs.forEach(function(g){var v=LV[k+g];if(v){a.push(GN[g]);if(!t||v<t)t=v}else if(g=='U'||(D.p[k+g]||[]).length)b.push(GN[g])});var o=Math.floor((Date.now()-new Date(D.at+'T00:00+09:00'))/864e5),l=day(D.at)+'에 조회한 금리입니다'+(o>10?'('+o+'일 전)':'')+'.';if(!a.length)return b.length?l:'';var h=day(t)+' '+t.slice(11)+'에 금융감독원에서 바로 불러온 금리입니다.';return b.length?a.join(', ')+': '+h+' '+b.join(', ')+': '+l:h}}})();
