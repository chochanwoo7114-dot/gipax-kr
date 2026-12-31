// 앱 전체 보기: 갈래, 찾기, 더 보기 (2026-12-27 대표 지시). 목록은 처음 누를 때만 받는다
(()=>{const $=i=>document.getElementById(i),L=$('al'),M=$('am'),Z=$('az'),Q=$('aq'),S=$('as');if(!L||!M)return;
const first=[...L.children],T=+document.querySelector('.ac [data-g="-1"]').textContent.replace(/\D/g,''),N=innerWidth<700?20:40;let D,W,g=-1,n=first.length,V=0;
const get=()=>W||(W=fetch('/global/all-apps.json?v='+T).then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>{D=j;j.a=[];j.g.forEach(([k,c,a],i)=>a.forEach(x=>j.a.push({n:x[0],d:x[1],u:x[2],w:x[4]||0,i:j.i[x[3]],c,g:i,z:(x[0]+x[1]+k).toLowerCase().replace(/\s/g,'')})))}).catch(e=>{W=0;throw e}));
const NS='http://www.w3.org/2000/svg',card=x=>{const l=document.createElement('li'),a=document.createElement('a'),s=document.createElementNS(NS,'svg'),u=document.createElementNS(NS,'use'),p=document.createElement('span'),b=document.createElement('b');s.setAttribute('class','ai');s.setAttribute('viewBox','0 0 24 24');s.setAttribute('aria-hidden','true');s.style.background=x.c;u.setAttribute('href','/global/app-marks.svg#'+x.i);s.append(u);b.textContent=x.n;p.append(b,x.d);if(x.w){const w=document.createElement('strong');w.style.cssText='display:block;font-size:.92em';w.textContent=x.w.toLocaleString()+'원';p.append(w)}a.href=x.u;a.append(s,p);l.append(a);return l};
const pick=()=>{const w=Q.value.toLowerCase().trim().split(/\s+/).filter(Boolean);let r=D.a.filter(x=>(g<0||x.g===g)&&w.every(k=>x.z.includes(k)));if(w.length){const k=w.join('');r=r.map((x,i)=>[x.n.toLowerCase().replace(/\s/g,'').includes(k)?0:1,i,x]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(x=>x[2])}return r};
const home=()=>g<0&&!Q.value.trim();
const say=(r)=>{const left=Math.max(0,r-n);M.hidden=!left;M.textContent='더 보기 ('+left.toLocaleString()+'개 남음)';Z.hidden=home()&&n<=first.length;Z.textContent='처음 '+first.length+'개만 보기';S.textContent=r?(home()?'':(Q.value.trim()?'찾은 앱 ':'')+r.toLocaleString()+'개'):'맞는 앱이 없습니다. 더 짧은 말로 찾아보세요.'};
const draw=async more=>{const v=++V;if(home()&&!more){n=first.length;L.replaceChildren(...first);say(T);return}
M.disabled=true;try{await get()}catch(e){if(v===V)S.textContent='목록을 불러오지 못했습니다. 인터넷 연결을 확인하고 다시 눌러 주세요.';M.disabled=false;return}M.disabled=false;if(v!==V)return;
const r=pick();if(more){const o=n;n=Math.min(r.length,n+N);const add=r.slice(o,n).map(card);L.append(...add);add[0]&&add[0].firstChild.focus({preventScroll:true})}else{n=Math.min(r.length,N);L.replaceChildren(...r.slice(0,n).map(card))}say(r.length)};
M.onclick=()=>draw(true);Z.onclick=()=>{Q.value='';g=-1;mark();draw();$('apps').scrollIntoView()};
const mark=()=>document.querySelectorAll('.ac button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.g===g));
document.querySelector('.ac').addEventListener('click',x=>{const b=x.target.closest('button');if(!b)return;g=+b.dataset.g;mark();draw()});
let t;Q.oninput=()=>{clearTimeout(t);t=setTimeout(draw,180)};say(T)})();
