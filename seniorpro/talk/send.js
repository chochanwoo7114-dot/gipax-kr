/* 접수 공통: 이름과 연락처는 이 접수에만 쓴다 */
(()=>{const f=document.getElementById('fm');if(!f)return;const $=i=>document.getElementById(i),m=$('fm-m'),b=$('fm-b'),H=f.dataset.home;
const err=(t,x)=>{m.textContent=t;m.className='er';x&&x.focus()};
f.addEventListener('submit',async ev=>{ev.preventDefault();const v=i=>{const x=$(i);return x?x.value.trim():''};
if(!v('fm-n'))return err('이름을 적어 주세요.',$('fm-n'));if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v('fm-e'))&&v('fm-e').replace(/\D/g,'').length<9)return err('연락받을 전화번호나 메일을 적어 주세요.',$('fm-e'));if(!$('fm-c').checked)return err('동의에 표시해 주세요.',$('fm-c'));
const d=new Date,z=n=>String(n).padStart(2,'0'),id='V'+String(d.getFullYear()).slice(2)+z(d.getMonth()+1)+z(d.getDate())+'-'+z(d.getHours())+z(d.getMinutes())+'-'+Math.random().toString(36).slice(2,5).toUpperCase();
if(f.dataset.ok&&f.dataset.need==$('fm-k').value&&!$('fm-a').checked)return err('이야기를 이으려면 연락처 전달에 동의해 주세요.',$('fm-a'));b.disabled=true;m.className='';m.textContent='보내는 중입니다.';const w=$('fm-k').value,ad=$('fm-a');
try{const r=await fetch('https://script.google.com/macros/s/AKfycbxnUP6X57M3JTer8jl56So7u6NucBsU-rota2gJB8LC4-Cr-9x_79cWO_TGRRC6S2Kstg/exec',{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({_subject:`[GIP 접수 ${id}][담당: ${H}] ${w}`,'접수번호':id,'담당 홈':H,'구분':w,'회사 이름':v('fm-o'),'이름':v('fm-n'),'연락처':v('fm-e'),'하고 싶은 말':v('fm-x')+(f.dataset.ok?`\n[${f.dataset.ok}: ${ad.checked?'예':'아니요'}]`:''),...(ad&&!f.dataset.ok?{'소식 받기 동의':ad.checked?'예':'아니요'}:{}),'접수 페이지':location.origin+location.pathname})}),j=await r.json();if(!j.success)throw 0;f.reset();m.textContent=`접수했습니다. 접수번호는 ${id}입니다. 영업일 하루 안에 답하겠습니다.`}
catch(_){m.className='er';m.textContent='보내지 못했습니다. 잠시 뒤 다시 누르거나 02-783-3114로 전화해 주세요.'}b.disabled=false})})();
