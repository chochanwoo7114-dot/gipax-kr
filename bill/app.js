(()=>{const $=i=>document.getElementById(i),k=new Date(Date.now()+9*36e5).toISOString().slice(0,10),left=d=>Math.round((Date.parse(d)-Date.parse(k))/864e5),dl=d=>{const n=left(d);return n>0?n+'일 남음':n?'시행 중':'오늘부터'};
const kd=(e,d)=>{e.title=e.textContent;e.textContent=dl(d);if(left(d)<0)e.classList.add('on')};
document.querySelectorAll('.dd[data-d]').forEach(e=>kd(e,e.dataset.d));
document.querySelectorAll('.bd .dl li').forEach(l=>{const e=l.querySelector('[data-d]');if(left(e.dataset.d)<0)l.remove()});
const cp=$('cp');if(cp)cp.onclick=async()=>{const a=document.querySelector('.act'),t=document.querySelector('h1').textContent+'\n\n'+[...a.querySelectorAll('h2,li')].map(e=>e.tagName=='H2'?'\n['+e.textContent+']':'- '+e.textContent).join('\n').trim()+'\n\n'+location.href;try{await navigator.clipboard.writeText(t);$('cm').textContent='할 일을 복사했습니다. 문자나 메일에 붙여 넣으세요.'}catch(e){$('cm').textContent='복사하지 못했습니다. 글을 길게 눌러 직접 복사해 주세요.'}};
const j=$('dt');if(j){const A=JSON.parse(j.textContent),g=$('g'),m=$('m');
try{const s=JSON.parse(localStorage.getItem('gip-bill')||'{}');if([...g.options].some(o=>o.value==s.g))g.value=s.g;if([...m.options].some(o=>o.value==s.m))m.value=s.m}catch(e){}
const mk=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;e.textContent=x;return e};
const go=()=>{const n=+m.value,L=A.filter(x=>x.s>3&&(x.g.includes(g.value)||x.g.includes('all'))&&n>=x.m).sort((a,b)=>{const k=x=>(x.d||'9999')+(x.f.includes('원 이하')?0:1);return k(a)<k(b)?-1:1}),W=A.filter(x=>x.s<4&&x.g.includes(g.value)&&n>=x.m).length;
$('mc').textContent=(L.length?`정해진 법 ${L.length}건이 해당됩니다.`:'지금 올린 해설 가운데 정해진 법은 없습니다.')+(W?` 심사 중인 법안도 ${W}건 있습니다.`:'');
$('ml').replaceChildren(...L.map(x=>{const l=document.createElement('li'),a=document.createElement('a'),d=mk('b','dd'+(x.d?'':' no'),x.d||'확정');a.href='/bill/b/'+x.i+'/';if(x.d)kd(d,x.d);a.append(d,mk('span','n',x.t),mk('span','f',x.f),mk('span','','먼저 할 일: '+x.b));l.append(a);return l}))};
const sv=()=>{go();try{localStorage.setItem('gip-bill',JSON.stringify({g:g.value,m:m.value}))}catch(e){}};g.onchange=m.onchange=sv;go();
const q=$('q');q.oninput=()=>{const v=q.value.trim().toLowerCase();let c=0;document.querySelectorAll('#ls .it').forEach(e=>{const h=v&&!e.textContent.toLowerCase().includes(v);e.hidden=h;h||c++});$('qn').textContent=v?(c?c+'편 찾았습니다.':'찾는 해설이 없습니다. 아래에서 다뤄 달라고 알려 주세요.'):''};
const w=new URLSearchParams(location.search).get('law'),z=A.find(x=>x.i==w);if(z)$('fm-x').value='['+z.t+'] 우리 업종에서 준비할 일을 알고 싶습니다.'}
})();
