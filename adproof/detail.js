/* 상세페이지 빠진 것 찾기. 글은 이 기기에서만 본다. 기준은 build.py 머리말 */
(function(){'use strict';var D=document,R=D.getElementById('dtl');if(!R)return;
var N=[['누구에게 맞는지',/분께|분들께|분에게|분이라면|위한\s|필요하신|추천(합니다|드)/,'이런 분께 맞습니다: '],
['누구는 사지 말아야 하는지',/맞지 않|사지 마|피해 ?주|권하지|어울리지 않|적합하지 않/,'이런 분께는 맞지 않습니다: '],
['크기와 무게, 수량',/\d\s?(cm|mm|센티|㎝|㎜|kg|g\b|그램|킬로|ml|mL|L\b|리터|매|장|개입|인치|호)/,'크기와 무게: 가로 __cm, 세로 __cm, 높이 __cm, __g'],
['재료나 성분',/소재|재질|성분|원재료|재료|원단|면 ?\d|폴리/,'재료: '],
['상자에 들어 있는 것',/구성품|구성[:은 ]|포함|들어 있|동봉/,'들어 있는 것: 본품 1개, '],
['쓰는 법과 보관',/사용법|사용 방법|쓰는 법|쓰는 방법|보관|세탁|관리법|조립/,'쓰는 법: \n보관과 관리: '],
['배송에 걸리는 날',/배송|출고|발송|도착|택배/,'배송: 결제한 날부터 __일 안에 보냅니다. 배송비 __원'],
['반품과 환불',/반품|환불|교환|청약철회/,'반품: 받은 날부터 7일 안에 알려 주세요. 돌려보내는 배송비는 __원입니다'],
['만든 곳과 물어볼 곳',/제조(사|자|국|원)|원산지|수입(사|자|원)|고객센터|문의|A\/S|에이에스|연락처/,'만든 곳: __ / 파는 곳: __ / 물어볼 곳: 전화 __'],
['말을 뒷받침하는 증거',/시험 ?성적|인증|특허|검사 결과|후기|실측|측정/,'증거: 시험 성적서, 인증 번호, 직접 잰 사진 가운데 하나']];
var M={'스마트스토어':860,'쿠팡':780,'옥션과 G마켓':860,'11번가':831,'카카오 톡스토어':750};
function look(t){return N.map(function(x){var m=t.match(x[1]),s='';if(m){var a=Math.max(t.lastIndexOf('. ',m.index)+1,t.lastIndexOf('\n',m.index)+1,0),b=t.slice(m.index).search(/[.\n]/);s=t.slice(a,b<0?t.length:m.index+b).replace(/\s+/g,' ').trim();if(s.length>40)s=s.slice(0,38)+' …'}return [x[0],!!m,s,x[2]]})}
if(typeof module!=='undefined')module.exports={look:look,N:N,M:M};
var $=function(i){return D.getElementById(i)},K='gipax-detail';
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function run(){var t=$('dt-t').value,r=look(t),miss=r.filter(function(x){return !x[1]}),b=$('dt-l');b.textContent='';
if(!t.trim()){$('dt-h').textContent='상세페이지 글을 붙여 넣어 주세요';$('dt-s').textContent='';$('dt-d').textContent='';return}
$('dt-h').textContent=miss.length?'열 가지 가운데 '+miss.length+'가지가 보이지 않습니다':'열 가지가 모두 들어 있습니다';
$('dt-s').textContent=miss.length?'빠진 것부터 채우세요. 그림 안에 적은 글은 여기서 보지 못합니다.':'낱말이 있는지만 봅니다. 내용이 맞는지는 직접 읽어 확인하세요.';
r.sort(function(a,c){return a[1]-c[1]}).forEach(function(x){var d=el('div'),q=el('dd','',x[1]?x[2]:'빠짐');if(!x[1])q.className='no';d.append(el('dt','',x[0]),q);b.append(d)});
var w=$('dt-m').value;$('dt-d').textContent='['+w+'에 올릴 그림 너비: '+M[w]+'픽셀]\n\n'+(miss.length?'아래 빈칸을 채워 상세페이지에 더하세요.\n\n'+miss.map(function(x){return x[3]}).join('\n\n'):'빠진 칸이 없습니다.');
try{localStorage.setItem(K,JSON.stringify([t,w]))}catch(e){}}
try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s&&M[s[1]]){$('dt-t').value=s[0];$('dt-m').value=s[1]}}catch(e){}
$('dt-f').addEventListener('input',run);$('dt-f').addEventListener('change',run);$('dt-f').addEventListener('submit',function(e){e.preventDefault()});
$('dt-c').onclick=function(){navigator.clipboard.writeText($('dt-d').textContent).then(function(){$('dt-o').textContent='복사했습니다.'},function(){$('dt-o').textContent='복사하지 못했습니다. 글을 길게 눌러 복사해 주세요.'})};run()})();
