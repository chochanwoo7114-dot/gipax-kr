/* 생활 판 (ops/pan): 상황을 읽고 고르는 짧은 게임. 날짜가 같으면 모두에게 같은 판. 기록은 이 기기에만. */
(function(){
var D=document,S=D.currentScript&&D.currentScript.src||'',B=S.replace(/pan\.js.*$/,'');
function start(el){
 var id=el.getAttribute('data-pan'),P=window.GPAN&&window.GPAN[id];if(!P||el.__p)return;el.__p=1;el.style.setProperty('--c',P.c);
 var K='gip-pan-'+id,st={},n=P.q.length,cur,me=el.querySelector('.gp-bd'),nav=el.querySelector('.gp-pr');
 try{st=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
 if(typeof st!=='object'||Array.isArray(st))st={};
 function save(){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
 function day(){var t=new Date();return Math.floor((Date.UTC(t.getFullYear(),t.getMonth(),t.getDate()))/864e5)}
 var m=location.search.match(/[?&]pan=(\d+)/),want=m&&+m[1]>=1&&+m[1]<=n?+m[1]-1:-1,sent=want>=0;
 function mk(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 function order(i){var a=[0,1,2],s=(i*7+P.s*3)%6;return [[0,1,2],[1,0,2],[1,2,0],[2,0,1],[0,2,1],[2,1,0]][s]}
 function path(){nav.textContent='';for(var i=0;i<n;i++)(function(i){var li=mk('li'),b=mk('button',(st[i]===1?'gp-ok':st[i]===0?'gp-no':'')+(i===cur?' gp-on':'')),t=mk('i',0,i+1);b.type='button';b.setAttribute('aria-label',(i+1)+'번 판'+(st[i]===1?', 맞힘':st[i]===0?', 다시 볼 것':''));if(i===cur)b.setAttribute('aria-current','step');b.appendChild(t);b.onclick=function(){show(i,1)};li.appendChild(b);nav.appendChild(li)})(i)}
 function next(){for(var k=1;k<=n;k++){var j=(cur+k)%n;if(st[j]==null)return j}for(k=1;k<=n;k++){j=(cur+k)%n;if(st[j]===0)return j}return -1}
 function show(i,f){cur=i;path();me.textContent='';var q=P.q[i],L=mk('div'),R=mk('div'),h=mk('p','gp-q',q[0]),c=mk('div','gp-ch'),done=0;h.tabIndex=-1;L.appendChild(h);
  c.setAttribute('role','group');c.setAttribute('aria-label','고르기');
  order(i).forEach(function(o){var b=mk('button','',q[o+1]);b.type='button';b.onclick=function(){if(done)return;done=1;var ok=o===0;if(ok||st[i]==null)st[i]=ok?1:0;save();path();
   [].forEach.call(c.children,function(z){z.disabled=true;if(z.textContent===q[1]){z.className='gp-r'}});if(!ok)b.className='gp-w';
   var a=mk('div','gp-an');a.setAttribute('role','status');a.appendChild(mk('b',0,ok?'맞습니다':'이쪽이 낫습니다: '+q[1]));a.appendChild(D.createTextNode(q[4]));L.appendChild(a);
   var w=mk('div','gp-bt'),x=next(),g;
   if(x>=0){g=mk('button','gp-go',st[x]===0?'놓친 판 다시':'다음 판');g.type='button';g.onclick=function(){show(x,1)};w.appendChild(g)}else L.appendChild(mk('p','gp-nt','열 판을 모두 맞혔습니다. 날이 바뀌어도 기록은 사라지지 않습니다.'));
   var u=mk('a','',P.b);u.href=P.u;w.appendChild(u);
   var s=mk('button','','같은 판 보내기');s.type='button';s.onclick=function(){share(i,s)};w.appendChild(s);R.appendChild(w)};c.appendChild(b)});
  R.appendChild(c);me.appendChild(L);me.appendChild(R);if(f)h.focus({preventScroll:true})}
 function share(i,s){var u=location.origin+location.pathname+'?pan='+(i+1)+'#pan',t='이럴 때 어떻게 하시겠어요? '+P.q[i][0];
  function ok(){s.textContent='주소를 복사했습니다'}
  if(navigator.share&&/Mobi|Android/i.test(navigator.userAgent))navigator.share({title:P.t,text:t,url:u}).catch(function(){});
  else if(navigator.clipboard)navigator.clipboard.writeText(t+' '+u).then(ok,function(){window.prompt('이 주소를 복사하세요',u)});else window.prompt('이 주소를 복사하세요',u)}
 cur=want>=0?want:(day()+P.s)%n;if(!sent&&st[cur]===1){var j=next();if(j>=0)cur=j}
 var r=el.querySelector('.gp-rs');if(r)r.onclick=function(){st={};save();r.textContent='기록을 지웠습니다';show(cur)};
 show(cur)}
function all(){[].forEach.call(D.querySelectorAll('[data-pan]'),start)}
function go(){if(window.GPAN)return all();var s=D.createElement('script');s.src=B+'d.js?v=a2f07d';s.onload=all;D.head.appendChild(s)}
D.readyState==='loading'?D.addEventListener('DOMContentLoaded',go):go();
})();
