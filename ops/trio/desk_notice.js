(()=>{'use strict';
const $=i=>document.getElementById(i),e=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),R=['경리','총무','인사','안전','구매','조합 사무국'],w=n=>n.toLocaleString('ko-KR')+'원';
/* 값: 읽은 분 한 명 2,000원, 한 번에 최대 200,000원, 부가세 따로 (2026-12-25 승인) */
$('st').innerHTML='<i></i>'.repeat(100);const S=[...$('st').children];
const bill=()=>{const n=+$('rg').value,s=Math.min(n*2000,200000),v=Math.round(s/10);S.forEach((x,i)=>x.className=i<n?'y':'');$('n1').textContent=n;$('q1').textContent=n>100?'한 번에 최대':`${n}명 × 2,000원`;$('q2').textContent=w(s);$('q3').textContent=w(v);$('q4').textContent=w(s+v);$('q5').textContent=n>100?`100명을 넘긴 ${n-100}명은 더 받지 않습니다.`:n?'100명이 모여 유료로 바뀐 뒤의 값입니다. 지금은 0원입니다.':'아무도 읽지 않으면 내지 않습니다.'};$('rg').oninput=bill;bill();
const seat=a=>{$('seat').innerHTML=[0,1,2].map(i=>`<li class="${a[i]?'y':''}"><b>${i+1}</b>${a[i]?e(a[i]):'비어 있음'}</li>`).join('')};seat([]);fetch('/desk/notice/list.json?d='+new Date().toISOString().slice(0,10)).then(x=>x.json()).then(x=>seat(x.trial||[])).catch(()=>{});

$('a2').innerHTML=R.map((x,i)=>`<option${i==4?' selected':''}>${x}</option>`).join('');const BAD=/최초|최고|유일|1위|100\s*%|무조건|보장|완벽|기적|반드시|업계 ?제일|평생/g;
const ad=()=>{const v=i=>$(i).value.trim(),all=[v('a1'),v('a3'),v('a4')].join(' '),bad=[...new Set(all.match(BAD)||[])];$('card').innerHTML=`<span class="ad">광고</span><h3>${e(v('a3')||'담당자의 어려움을 적어 주세요')}</h3><p>${e(v('a4')||'덜어 주는 일을 적어 주세요')}</p><p style="font-size:15px;margin:0">${e(v('a1')||'회사 이름')}, ${e($('a2').value)} 담당자께${v('a5')?'<br>근거: '+e(v('a5')):''}</p>`;const C=[[v('a3').length>=8&&v('a3').length<=50,'담당자의 어려움으로 시작한다'],[v('a4').length>=20&&v('a4').length<=240,`덜어 주는 일이 20자에서 240자 사이다(지금 ${v('a4').length}자)`],[!bad.length,bad.length?`과장으로 보일 말을 뺀다: ${bad.map(e).join(', ')}`:'과장으로 보일 말이 없다'],[v('a5').length>=5,'확인할 수 있는 근거가 있다']];$('chk').innerHTML=C.map(x=>`<li class="${x[0]?'y':''}">${x[1]}</li>`).join('');$('ago').disabled=!C.every(x=>x[0])};
$('af').addEventListener('input',ad);$('ago').onclick=()=>{$('fm-k').selectedIndex=0;$('fm-o').value=$('a1').value;$('fm-x').value=`받는 분: ${$('a2').value} 담당자\n어려움: ${$('a3').value}\n덜어 주는 일: ${$('a4').value}\n근거: ${$('a5').value}\n연결할 주소: ${$('a6').value}`;$('ask').scrollIntoView();$('fm-n').focus({preventScroll:true})};
ad();
})();
