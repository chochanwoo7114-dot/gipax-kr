(function(){var $=function(i){return document.getElementById('tp-'+i)},k='a',X=document.getElementById('tpx'),M=document.getElementById('tpm'),C=document.getElementById('tpc');
function v(i){return ($(i).value||'').trim()}
function day(s){var p=s.split('-');return p.length===3?+p[0]+'년 '+ +p[1]+'월 '+ +p[2]+'일':''}
function docs(){return [].map.call(document.querySelectorAll('[name=tpd]:checked'),function(e){return e.value})}
function text(){var d=docs(),a=[['보험회사와 상품',v('co')],['청구한 날',day(v('d1'))],['거절 통보를 받은 날',day(v('d2'))],['청구한 돈',v('m1')],['받은 돈',v('m2')],['병 이름과 주치의 의견',v('dx')],['보험사가 거절한 이유',v('why')],['손해사정사의 의견',v('adj')],['의료자문 결과',v('med')],['있었던 일',v('log')]];
var o=[k==='a'?'[제보] 보험금 지급 거절':'보험금 거절 사건 정리표',''],n=0;a.forEach(function(r){if(k==='b'||r[1]){n++;o.push(n+'. '+r[0]+': '+(r[1]||'(적을 것)'))}});
if(k==='a'){n++;o.push(n+'. 가지고 있는 서류: '+(d.join(', ')||'없음'));n++;o.push(n+'. 연락처: '+(v('tel')||'(적을 것)'));n++;o.push(n+'. 기사에 이름을: '+$('name').value);if(C.checked)o.push('','병과 치료 이야기가 들어 있는 자료를 취재에 쓰도록 보내는 데 동의합니다.')}
else{o.push('','붙이는 자료');if(d.length)d.forEach(function(x,i){o.push('자료 '+(i+1)+'. '+x)});else o.push('(가지고 있는 서류를 고르면 번호가 붙습니다)');o.push('','위 내용은 자료를 보고 적었습니다.','적은 날: '+day(new Date(Date.now()+324e5).toISOString().slice(0,10)))}
return o.join('\n')}
function show(){X.textContent=text();document.getElementById('tpcw').hidden=k!=='a';document.getElementById('tpsend').hidden=k!=='a'}
function say(s){M.textContent=s}
document.getElementById('tpf').addEventListener('input',function(){say('');show()});C.addEventListener('change',function(){say('');show()});
document.querySelectorAll('.tpt button').forEach(function(b){b.onclick=function(){k=b.dataset.k;document.querySelectorAll('.tpt button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});say('');show()}});
function copy(ok){var t=text();function bad(){var r=document.createRange();r.selectNodeContents(X);var s=getSelection();s.removeAllRanges();s.addRange(r);say('글을 골라 두었습니다. 길게 누르거나 Ctrl+C로 복사하세요.')}if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){say(ok)},bad);else bad()}
document.getElementById('tpcopy').onclick=function(){copy('복사했습니다. 메일이나 문서에 붙여 넣으세요.')};
document.getElementById('tpsave').onclick=function(){var a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+text().replace(/\n/g,'\r\n')],{type:'text/plain;charset=utf-8'}));a.download=k==='a'?'보험금_거절_제보.txt':'보험금_거절_사건_정리표.txt';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},2000);say('파일로 저장했습니다.')};
document.getElementById('tpsend').onclick=function(){var m=!v('co')?['co','보험회사 이름을 적어 주세요.']:!v('why')?['why','보험사가 거절한 이유를 적어 주세요.']:!v('tel')?['tel','연락받을 전화나 메일을 적어 주세요.']:0;if(m){say(m[1]);$(m[0]).focus();return}if(!C.checked){say('자료를 보내는 데 동의하는 칸에 표시해 주세요.');C.focus();return}
var t=text(),u='mailto:news@dailypress.co.kr?subject='+encodeURIComponent('[제보] 보험금 지급 거절')+'&body=',b=encodeURIComponent(t.replace(/\n/g,'\r\n'));if(b.length>1800){copy('글이 길어 복사해 두었습니다. 열린 메일 창에 붙여 넣고 서류를 함께 붙여 주세요.');b=encodeURIComponent('여기에 복사한 글을 붙여 넣어 주세요.')}else say('메일 창을 열었습니다. 서류를 붙여 보내 주세요.');location.href=u+b};
show()})()