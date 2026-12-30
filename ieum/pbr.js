// 2028년 상장주식 평가 하한 미리 보기. 넣은 값은 보내지도 저장하지도 않는다.
(function(){var f=document.getElementById('pbrf');if(!f)return;var o=document.getElementById('pbro');
function n(i){var v=parseFloat(String(f.elements[i].value).replace(/,/g,''));return isFinite(v)?v:NaN}
function won(v){v=Math.round(v);if(v>=1e8)return (Math.round(v/1e6)/100).toLocaleString('ko-KR')+'억 원';if(v>=1e4)return Math.round(v/1e4).toLocaleString('ko-KR')+'만 원';return v.toLocaleString('ko-KR')+'원'}
function run(){var b=n('bps'),p=n('px'),q=n('qty'),e=n('eps');if(!(b>0&&p>0&&q>0)||b>1e9||p>1e9||q>1e11){o.innerHTML='<p>주당 순자산, 넉 달 평균 주가, 주식 수를 0보다 크게 적어 주세요.</p>';return}
var r=p/b,now=p*q;if(r>=0.8){o.innerHTML='<p><b>PBR '+r.toFixed(2)+'배</b></p><p>0.8배 이상이면 새 방식의 대상이 아닙니다. 지금처럼 주가로 평가합니다: '+won(now)+'</p>';return}
var fl=b*0.8,w=isFinite(e)?Math.max(fl,(Math.max(e,0)*3+b*2)/5):fl,nw=w*q;
o.innerHTML='<p><b>PBR '+r.toFixed(2)+'배, 평가액이 '+(isFinite(e)?'':'적어도 ')+(w/p).toFixed(1)+'배가 됩니다</b></p><dl><div><dt>2027년까지(주가)</dt><dd>'+won(now)+'</dd></div><div><dt>2028년부터'+(isFinite(e)?'(이익 3, 순자산 2)':'(순자산의 80%)')+'</dt><dd>'+won(nw)+'</dd></div></dl><p>예외를 인정받으면 주가 그대로 평가합니다. 세율은 구간마다 올라가므로 세금은 평가액보다 더 크게 늘 수 있습니다. 최대주주 20% 할증과 공제는 넣지 않은 셈입니다.</p>'}
f.addEventListener('input',run);f.addEventListener('submit',function(e){e.preventDefault()});run()})();
