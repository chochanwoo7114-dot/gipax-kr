(()=>{'use strict';
const $=i=>document.getElementById(i),I=[...document.querySelectorAll('.gr input')],nm=x=>x.parentNode.querySelector('b').textContent,url=x=>new URL(x.closest('li').querySelector('a').getAttribute('href'),location.origin).href;
const on=()=>I.filter(x=>x.checked),draw=()=>{const n=on().length;$('ct').textContent=n?`${n}가지를 골랐습니다`:'아직 고르지 않았습니다';for(let k=0;k<10;k++){const c=I.slice(k*10,k*10+10).filter(x=>x.checked).length;$('n'+k).textContent=c||'';document.querySelector(`[data-k="${k}"]`).textContent=c==10?'모두 지우기':'열 가지 모두 고르기'}};
document.addEventListener('change',e=>{if(e.target.closest('.gr'))draw()});
document.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{const g=I.slice(b.dataset.k*10,b.dataset.k*10+10),f=!g.every(x=>x.checked);g.forEach(x=>x.checked=f);draw()});
$('c1').onclick=async()=>{const L=on();if(!L.length){$('ct').textContent='먼저 하나 이상 골라 주세요';return}const t=`회원사에서 바로 쓸 수 있는 무료 서비스입니다. 가입하지 않고 열어 보실 수 있습니다.\n\n${L.map(x=>nm(x)+'\n'+url(x)).join('\n\n')}\n\n국회일보사가 만들고 운영합니다. 문의 02-783-3114`;try{await navigator.clipboard.writeText(t)}catch(_){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}$('ct').textContent=`${L.length}가지를 담은 글을 복사했습니다`};
$('c2').onclick=()=>{const L=on();$('fm-x').value=L.length?`고른 서비스 ${L.length}가지: ${L.map(nm).join(', ')}\n바라는 점: `:'바라는 점: ';$('fm-k').selectedIndex=0;$('ask').scrollIntoView();$('fm-o').focus({preventScroll:true})};
draw();addEventListener('pageshow',draw);
})();
