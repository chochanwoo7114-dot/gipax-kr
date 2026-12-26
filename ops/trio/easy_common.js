const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const cp=async(t,m)=>{try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}$(m).textContent='복사했습니다.'};
document.addEventListener('click',e=>{const b=e.target.closest('[data-cp]');if(b)cp($(b.dataset.cp).textContent,b.dataset.m);if(e.target.closest('[data-pr]'))print()});
