# 마침표 설문: AI 강사와 실제 강사의 값. 값(1.5배, 2배)과 보기 순서는 무작위. 이름과 연락처는 받지 않는다.
exec(open('ops/done/build.py').read().split('v0=V[0]')[0])
CSS+='''.sv{max-width:760px;margin-inline:auto;padding-top:20px}.sv h1{font-size:clamp(28px,4.4vw,44px)}.bar{height:6px;background:var(--p);margin:26px 0 8px}.bar i{display:block;height:100%;width:0;background:var(--g)}fieldset{border:0;padding:0;margin:22px 0 0}legend{font-size:24px;font-weight:900;line-height:1.4;letter-spacing:-.03em;padding:0;margin-bottom:6px}.o1{display:flex;gap:14px;align-items:flex-start;font-weight:500;border:1.5px solid #5d6d84;border-radius:4px;padding:14px 16px;margin-top:10px;cursor:pointer;min-height:54px}.o1 input{width:22px;min-height:22px;height:22px;margin:2px 0 0;flex:none;accent-color:#0B192C}.o1:has(input:checked){background:#fbf5e0;border-color:#7a5c00}.o1:has(input:focus-visible){outline:3px solid var(--g);outline-offset:2px}.o1 b{display:block;font-size:19px}.o1 strong{display:block;font-size:22px;margin-top:4px}.o1 span{min-width:0}.nav{display:flex;gap:10px;margin-top:24px}legend:focus,.sv h1:focus{outline:0}#e{color:#a3200d;font-weight:700;min-height:28px}'''
b='''<div class="sv"><div id="in"><h1>AI 강사와 실제 강사,<br>어느 쪽을 고르시겠어요?</h1><p>회사와 기관의 교육을 준비하면서 의견을 듣습니다. 3분쯤 걸리는 질문 10개입니다. 정답은 없습니다.</p><p class="s">이름과 연락처는 묻지 않습니다. 답은 강의 상품과 값을 정하는 데만 쓰고 1년 안에 지웁니다. 조사하는 곳은 지팍스(GIPAX)입니다.</p><p style="margin-top:22px"><button class="b" id="st" type="button">시작하기</button></p></div>
<form id="f" hidden><div class="bar" aria-hidden="true"><i id="pb"></i></div><p id="pn" class="s" style="margin:0"></p><div id="q"></div><input id="hn" name="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px"><p id="e" role="alert"></p><div class="nav"><button class="b o" id="bk" type="button">이전</button><button class="b" id="nx" type="submit">다음</button></div></form>
<div id="ok" hidden><h1 tabindex="-1">답을 받았습니다</h1><p>고맙습니다. 들려주신 답으로 강의를 어떻게 만들지 정하겠습니다.</p><p><a class="b" href="/doneclass/">견본 강의 보기</a></p></div></div>'''
js=r'''(function(){var $=function(i){return document.getElementById(i)},A={},n=0,B=4900000,R=Math.random()<.5?1.5:2,F=Math.random()<.5,ref=(new URLSearchParams(location.search).get('r')||'화면').replace(/[^가-힣a-zA-Z0-9_-]/g,'').slice(0,20),w=function(x){return Math.round(x).toLocaleString('ko-KR')+'원'};
function sh(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
var ai=['AI','AI 강사','실제 사람과 거의 같아 보이는 가상 인물이 가르칩니다. 화면에 AI라고 표시합니다.',B],hu=function(r){return['사람','실제 강사','그 일을 3년 이상 한 사람이 직접 나와 가르칩니다.',B*r]};
function card(x){return[x[0],'<b>'+x[1]+'</b>'+x[2]+'<strong>1년 '+w(x[3])+'</strong>']}
var imp=sh(['우리 업무에 맞는 내용','값','강사의 경력','질문하고 답을 들을 수 있음','짧고 알기 쉬움','영상과 목소리의 품질']),why=sh(['값이 맞아서','더 믿을 수 있어서','더 집중될 것 같아서','내용만 같으면 누가 가르치든 괜찮아서','윗분에게 설명하기 쉬워서']),more=sh(['질문에 직접 답해 주는 것','그 분야에서 일한 경력','얼굴과 이름을 알고 믿는 것','우리 기관 사정에 맞춰 말하는 것']);
var Q=[{k:'일하는 곳',t:'어디에서 일하세요?',o:['회사','협동조합·협회·단체','자치단체·공공기관','학교·교육기관','혼자 일하거나 쉬는 중']},
{k:'하는 일',t:'외부 교육을 살 때 어떤 일을 하세요?',o:['살지 말지 정합니다','알아보고 추천합니다','배우기만 합니다']},
{k:'인원',t:'일하는 곳의 인원은 몇 명인가요?',h:'협회와 조합은 회원사 수로 답해 주세요.',o:['1~10','11~50','51~300','301 이상']},
{k:'지난 교육비',t:'지난 1년 동안 외부 교육에 쓴 돈은 얼마쯤인가요?',o:['없음','100만 원 안쪽','100만~500만 원','500만~2,000만 원','2,000만 원 넘음','모름']},
{k:'중요한 것',t:'영상 강의를 고를 때 중요한 것을 두 개 골라 주세요.',o:imp,m:2},
{k:'첫 선택',t:'두 강의 가운데 어느 쪽을 사시겠어요?',h:'우리 부서에 맞춘 영상 강의 13개입니다. 100명까지 1년 동안 봅니다. 내용과 길이, 연습 파일은 같습니다.',o:function(){var a=[card(ai),card(hu(R))];if(F)a.reverse();return a.concat([['둘 다 안 삼','<b>둘 다 사지 않겠습니다</b>']])}},
{k:'값을 바꾼 선택',t:function(){return '실제 강사의 값이 '+w(B*nr())+'이라면요?'},h:function(){return 'AI 강사는 그대로 '+w(B)+'입니다.'},o:['실제 강사를 삼','AI 강사를 삼','둘 다 안 삼']},
{k:'이유',t:'그렇게 고르신 가장 큰 이유는 무엇인가요?',o:why.concat(['다른 이유'])},
{k:'더 낼 만한 것',t:'실제 강사에게 돈을 더 낸다면 무엇 때문인가요?',o:more.concat(['더 낼 까닭이 없음'])},
{k:'섞은 상품',t:'AI 강사 영상에 실제 강사와 하는 화상 질문 2시간을 더하면 사시겠어요?',h:function(){return '값은 1년 '+w(6400000)+'입니다.'},o:['삼','안 삼','잘 모르겠음']}];
function nr(){return A['첫 선택']==='사람'?(R===2?2.5:2):(R===2?1.5:1.2)}
function v(x){return typeof x==='function'?x():x}
function show(){var q=Q[n],o=v(q.o),h=v(q.h),s=document.createElement('fieldset'),l=document.createElement('legend');l.textContent=v(q.t);l.tabIndex=-1;s.append(l);if(h){var p=document.createElement('p');p.textContent=h;s.append(p)}
o.forEach(function(x){var c=typeof x==='string'?[x,x]:x,a=document.createElement('label'),i=document.createElement('input'),t=document.createElement('span');a.className='o1';i.type=q.m?'checkbox':'radio';i.name='a';i.value=c[0];i.checked=q.m?(A[q.k]||[]).indexOf(c[0])>=0:A[q.k]===c[0];t.innerHTML=c[1];a.append(i,t);s.append(a)});
$('q').replaceChildren(s);$('pn').textContent=(n+1)+' / '+Q.length;$('pb').style.width=(n+1)/Q.length*100+'%';$('bk').hidden=!n;$('nx').textContent=n===Q.length-1?'보내기':'다음';$('e').textContent='';l.focus({preventScroll:true});window.scrollTo(0,0)}
$('st').onclick=function(){$('in').hidden=true;$('f').hidden=false;show()};$('bk').onclick=function(){n--;show()};
$('f').addEventListener('submit',function(ev){ev.preventDefault();var q=Q[n],c=[].map.call(document.querySelectorAll('#q input:checked'),function(i){return i.value});if(q.m?c.length!==q.m:!c.length){$('e').textContent=q.m?'두 개를 골라 주세요.':'하나를 골라 주세요.';return}
if(q.k==='첫 선택'&&A[q.k]!==c[0])delete A['값을 바꾼 선택'];A[q.k]=q.m?c:c[0];if(n<Q.length-1){n++;show();return}
var b=$('nx'),d={_subject:'[마침표 설문] '+A['일하는 곳']+', '+A['하는 일'],_honey:$('hn').value,'담당 홈':'마침표 설문','처음 보여 준 배수':R,'먼저 보여 준 것':F?'사람':'AI'};Q.forEach(function(x){d[x.k]=x.m?A[x.k].join(' + '):A[x.k]});d['바꾼 배수']=nr();d['온 길']=ref;d['접수 페이지']='gipax.kr/doneclass/survey/';b.disabled=true;$('e').textContent='보내는 중입니다.';
fetch('https://script.google.com/macros/s/AKfycbxnUP6X57M3JTer8jl56So7u6NucBsU-rota2gJB8LC4-Cr-9x_79cWO_TGRRC6S2Kstg/exec',{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(d)}).then(function(r){return r.json()}).then(function(j){if(!j.success)throw 0;try{localStorage.setItem('dc-sv','1')}catch(e){}$('f').hidden=true;$('ok').hidden=false;$('ok').querySelector('h1').focus()}).catch(function(){b.disabled=false;$('e').textContent='보내지 못했습니다. 답은 그대로 있으니 잠시 뒤 보내기를 다시 눌러 주세요.'})});
try{if(localStorage.getItem('dc-sv')){$('in').hidden=true;$('ok').hidden=false}}catch(e){}})();'''
page('survey/','AI 강사와 실제 강사, 어느 쪽을 고르시겠어요? | 마침표 DONE CLASS','회사와 기관의 영상 교육에 대한 3분 설문입니다. AI 강사와 실제 강사 가운데 고르고 이유를 알려 주세요. 이름과 연락처는 묻지 않습니다.',b,js,'<meta name="robots" content="noindex">')
