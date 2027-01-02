/* 심부름 초대장(2027-01-02). 만드는 곳: ops/invite/build.py. 이름이나 전화번호를 받지 않고, 보내기는 손님이 직접 누른다.
   주소 뒤 #t=도구 는 받은 분 화면, #s=도구 는 보내는 분 화면. 표에 있는 도구만 연다 */
(function(){var D=document,$=function(i){return D.getElementById(i)},P=JSON.parse($('iv').textContent),O='https://www.gipax.kr',all=null,cur=null,mode='s';
function ev(a,k){try{if(typeof window.gtag==='function')window.gtag('event','invite',{iv_act:a,iv_tool:k||''})}catch(e){}}
function key(u){return u.replace('https://baroapp.kr/apps/','b:').replace(/^https:\/\/www\.gipax\.kr/,'')}
function load(){return all?Promise.resolve(all):fetch('/global/all-apps.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){all=[];d.g.forEach(function(g){g[2].forEach(function(x){all.push({k:key(x[2]),n:x[0],d:x[1],u:x[2],g:g[0]})})});return all})}
function find(k){var x=P.filter(function(p){return p.k===k})[0];if(x)return Promise.resolve(x);return load().then(function(a){return a.filter(function(p){return p.k===k})[0]||null},function(){return null})}
function link(x){return O+'/invite/#t='+encodeURIComponent(x.k).replace(/%2F/g,'/').replace(/%3A/g,':')}
function text(x){return x.n+' 써 보세요. '+x.d.replace(/\.$/,'')+'. 설치나 가입 없이 바로 열립니다.'}
function full(u){return u[0]==='/'?O+u:u}
function show(x,m){cur=x;mode=m||'s';var t=mode==='t';D.body.classList.toggle('got',t);$('h').textContent=t?'아는 분이 이 도구를 보냈습니다':'이 일, 이걸로 하면 끝나요';$('l').textContent=t?'아래 단추를 누르면 바로 열립니다. 설치도 가입도 없습니다.':'지금 그 일로 애쓰는 분이 떠오르면 도구 하나를 골라 보내세요. 받는 분은 설치나 가입 없이 바로 엽니다.';
$('tn').textContent=x.n;$('td').textContent=x.d;var o=$('go');o.href=full(x.u);o.textContent=t?'바로 열기':'먼저 열어 보기';$('sd').textContent=t?'나도 필요한 분께 보내기':'이 초대장 보내기';$('st').textContent='';$('ms').hidden=true;
D.querySelectorAll('[data-k]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.k===x.k))})}
function copy(){var t=text(cur)+'\n'+link(cur);function no(){var a=$('ms');a.hidden=false;a.value=t;a.focus();a.select();$('st').textContent='아래 글을 길게 눌러 복사하세요.'}if(!navigator.clipboard)return no();navigator.clipboard.writeText(t).then(function(){$('st').textContent='복사했습니다. 보낼 분과의 대화창에 붙여 넣으세요.';ev('copy',cur.k)},no)}
$('sd').addEventListener('click',function(){if(!cur)return;if(mode==='t'){history.replaceState(null,'','#s='+cur.k);show(cur,'s');$('pick').scrollIntoView();ev('again',cur.k);return}ev('send',cur.k);if(navigator.share)navigator.share({title:cur.n,text:text(cur),url:link(cur)}).then(function(){$('st').textContent='보냈습니다.';ev('sent',cur.k)},function(e){if(!e||e.name!=='AbortError')copy()});else copy()});
$('cp').addEventListener('click',function(){if(cur)copy()});
$('go').addEventListener('click',function(){if(cur)ev(mode==='t'?'open':'try',cur.k)});
function choose(x){history.replaceState(null,'','#s='+x.k);show(x,'s');$('ticket').scrollIntoView({block:'center'});$('tn').focus({preventScroll:true})}
D.querySelectorAll('[data-k]').forEach(function(b){b.addEventListener('click',function(){choose(P.filter(function(p){return p.k===b.dataset.k})[0])})});
var q=$('q'),tm;q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(function(){var w=q.value.trim().toLowerCase().split(/\s+/).filter(Boolean),r=$('r'),s=$('n');r.textContent='';if(!w.length){s.textContent='';return}s.textContent='찾는 중입니다.';load().then(function(a){var z=[];a.forEach(function(x){var n=x.n.toLowerCase(),d=x.d.toLowerCase(),c=0,h=0;w.forEach(function(y){if(n.indexOf(y)>=0){c+=3;h++}else if(d.indexOf(y)>=0){c++;h++}});if(h===w.length||(h&&w.length>1&&c>2))z.push([c,x])});z.sort(function(m,n){return n[0]-m[0]});z=z.slice(0,8);s.textContent=z.length?'가까운 것 '+z.length+'가지입니다. 누르면 초대장이 됩니다.':'맞는 도구가 없습니다. 더 짧은 말로 적어 보세요. 예: 계약, 연차';z.forEach(function(y){var b=D.createElement('button'),e=D.createElement('b'),p=D.createElement('span'),l=D.createElement('li');b.type='button';e.textContent=y[1].n;p.textContent=y[1].d;b.append(e,p);b.addEventListener('click',function(){choose(y[1])});l.append(b);r.append(l)})},function(){s.textContent='목록을 불러오지 못했습니다. 아래에서 골라 주세요.'})},220)});
function start(){var m=/^#([ts])=(.+)$/.exec(location.hash),k='';if(!m)return show(P[0],'s');try{k=decodeURIComponent(m[2]);if(!/\/$/.test(k))k+='/'}catch(e){}find(k).then(function(x){if(x){show(x,m[1]);if(m[1]==='t')ev('seen',x.k)}else{show(P[0],'s');$('st').textContent='보내신 도구를 찾지 못했습니다. 아래에서 골라 주세요.'}})}
addEventListener('hashchange',start);start()})();
