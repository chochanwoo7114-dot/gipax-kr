(function(){var $=function(i){return document.getElementById(i)},q=$('q'),o=$('only'),L;
function e(s){return String(s).replace(/[&<>"']/g,function(c){return'&#'+c.charCodeAt(0)+';'})}
if(o){o.onchange=function(){document.body.classList.toggle('only',o.checked);document.querySelectorAll('.th').forEach(function(s){s.hidden=o.checked&&!s.querySelector('tbody tr:not(.w8)')})}}
if(!q)return;var n=0;function go(){var k=q.value.toLowerCase().replace(/\s/g,''),me=++n;if(!k){$('r').innerHTML='';return}
(L=L||fetch('/homes/list.json').then(function(r){return r.json()}).catch(function(){L=null;return null})).then(function(d){if(me!=n)return;if(!d){$('r').innerHTML='<p>목록을 불러오지 못했습니다. 잠시 뒤 다시 넣어 주세요.</p>';return}
var a=[];d.r.forEach(function(x){var t=x[0].toLowerCase().replace(/\s/g,''),i=t.indexOf(k),j=i<0?String(x[3]).toLowerCase().replace(/\s/g,'').indexOf(k):0;if(i<0&&j<0)return;a.push([(x[2]?0:1000)+(i<0?100:i)+t.length/100,x])});a.sort(function(x,y){return x[0]-y[0]});
var h=a.filter(function(x){return x[1][2]}).length;
$('r').innerHTML=a.length?'<p>'+a.length.toLocaleString()+'곳을 찾았습니다. 지금 쓸 수 있는 곳은 '+h.toLocaleString()+'곳입니다.</p><ul>'+a.slice(0,30).map(function(z){var x=z[1],w=x[1]?d.h[x[1]-1]:'대표 홈';return'<li><a '+(x[2]?'href="'+e(x[2])+'"':'class="q" href="/homes/'+x[1]+'/#n'+x[4]+'"')+'><b>'+e(x[0])+'</b><span>'+(x[2]?e(w):'준비 중, '+e(w))+'</span></a></li>'}).join('')+'</ul>'+(a.length>30?'<p>더 긴 낱말을 넣으면 좁혀집니다.</p>':''):'<p>아직 그 일을 돕는 홈이 없습니다. 02-783-3114로 알려 주시면 만들 순서에 넣겠습니다.</p>'})}
q.oninput=go;$('f').onsubmit=function(x){x.preventDefault();go();setTimeout(function(){var a=$('r').querySelector('a');if(a)a.focus();else q.focus()},300)}})();
