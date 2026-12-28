(()=>{'use strict';
const $=i=>document.getElementById(i),A=window.ADF,D=window.ADT,cv=$('cv'),cx=cv.getContext('2d');
const MN=['쿵 떨어지기','회전 무대','전과 후','큰 글자','셋 둘 하나','돋보기','쏟아지기','체크 카드','대화창','예고편'],LN=['화장품','먹거리','카페','패션','전자제품','반려동물','생활용품','책과 강의','지역 특산','앱과 서비스'];
const NL={ko:'한국어',en:'영어',ja:'일본어',vi:'베트남어',id:'인도네시아어',hi:'힌디어',th:'태국어','zh-Hans':'중국어(간체)','zh-Hant':'중국어(번체)',de:'독일어',fr:'프랑스어',it:'이탈리아어',es:'스페인어',pt:'포르투갈어',ar:'아랍어'};
const Z={v:[1080,1920],s:[1080,1080],l:[1920,1080]},I=['hk','nm','p1','p2','p3','pc','ca','bd'];
let m=0,l=0,raw=null,img=null,cut=false,t0=0,busy=false,ac=null,stop=null,snd=false,stopAll=false,edited=new Set;
const lang=()=>$('ln').value;
function sample(){const g=lang(),d=D.L[g];if(g==='ko'){const k=D.K[l];return{hk:k[0],nm:d.n[l],p1:k[1][0],p2:k[1][1],p3:k[1][2],pc:k[2],ca:d.c[0],bd:'가게 이름 www.주소'}}return{hk:d.h[m],nm:d.n[l],p1:d.p[0],p2:d.p[1],p3:d.p[2],pc:'',ca:d.c[0],bd:'www.example.com'}}
function put(){const s=sample();I.forEach(i=>{if(!edited.has(i))$(i).value=s[i]})}
const spec=(M=m,L=l,o)=>({moveN:M,lookN:L,hook:$('hk').value,name:$('nm').value,pts:[$('p1').value,$('p2').value,$('p3').value],price:$('pc').value,cta:$('ca').value,brand:$('bd').value,lang:lang(),tag:D.L[lang()].t,img,cut,...o});
function spG(M,L){const s=spec(M,L);const g=lang(),d=D.L[g],e=i=>!edited.has(i);if(g==='ko'){const k=D.K[L];if(e('hk'))s.hook=k[0];s.pts=['p1','p2','p3'].map((i,j)=>e(i)?k[1][j]:$(i).value);if(e('pc'))s.price=k[2]}else if(e('hk'))s.hook=d.h[M];if(e('nm'))s.name=d.n[L];return s}
function size(){const[w,h]=Z[$('fr').value],k=+$('sz').value;cv.width=Math.round(w*k/2)*2;cv.height=Math.round(h*k/2)*2}
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;let play=!still;
function loop(){if(!busy){const t=play?((performance.now()-t0)/1000):9;if(play&&t>A.T+.8){t0=performance.now();if(snd)tune()}A.draw(cx,cv.width,cv.height,Math.min(t,A.T),spec())}requestAnimationFrame(loop)}
function tune(){if(stop)stop();if(!snd||!ac)return;stop=A.music(ac,ac.destination,m,ac.currentTime+.03)}
function restart(){t0=performance.now();play=true;tune()}
// 100개 보기
let fil=-1;const cells=[];
for(let L=0;L<10;L++)for(let M=0;M<10;M++){const b=document.createElement('button'),c=document.createElement('canvas'),s=document.createElement('span');b.type='button';c.width=180;c.height=320;s.textContent=MN[M];b.append(c,s);b.setAttribute('aria-label',LN[L]+' '+MN[M]);b.onclick=()=>{m=M;l=L;put();mark();restart();$('f').scrollIntoView?document.querySelector('.mk').scrollIntoView({behavior:still?'auto':'smooth',block:'start'}):0};$('gl').append(b);cells.push({b,c,M,L,seen:false,dirty:true})}
const mark=()=>cells.forEach(x=>x.b.setAttribute('aria-current',x.M===m&&x.L===l));
const TT=[1.5,1.6,3.6,.9,3.2,3.4,1.6,5.4,5.2,3];
const io=new IntersectionObserver(e=>e.forEach(x=>{const c=cells.find(k=>k.b===x.target);c.seen=x.isIntersecting;if(c.seen)queue()}),{rootMargin:'200px'});cells.forEach(x=>io.observe(x.b));
let q=0;function queue(){if(q)return;q=requestAnimationFrame(function go(){q=0;if(busy)return setTimeout(queue,800);let n=0;for(const x of cells){if(x.seen&&x.dirty&&!x.b.hidden){A.draw(x.c.getContext('2d'),180,320,TT[x.M],spG(x.M,x.L));x.dirty=false;if(++n>5)break}}if(cells.some(x=>x.seen&&x.dirty&&!x.b.hidden))queue()})}
const dirty=()=>{cells.forEach(x=>x.dirty=true);queue()};
[['모두',-1],...LN.map((n,i)=>[n,i])].forEach(([n,i])=>{const b=document.createElement('button');b.type='button';b.className='b';b.textContent=n;b.setAttribute('aria-pressed',i===-1);b.onclick=()=>{fil=i;[...$('fl').children].forEach(x=>x.setAttribute('aria-pressed',x===b));cells.forEach(x=>x.b.hidden=fil>=0&&x.L!==fil);queue()};$('fl').append(b)});
let ho=null;$('gl').addEventListener('pointerover',e=>{const b=e.target.closest('button');const x=cells.find(k=>k.b===b);if(!x||x===ho||still||busy)return;ho=x;const s=performance.now();(function f(){if(ho!==x||busy)return;A.draw(x.c.getContext('2d'),180,320,((performance.now()-s)/1000)%A.T,spG(x.M,x.L));requestAnimationFrame(f)})()});$('gl').addEventListener('pointerleave',()=>{if(ho){ho.dirty=true;ho=null;queue()}});
// 나라와 말
D.C.forEach(c=>$('cc').add(new Option(c[1],c[0])));
function langs(){const c=D.C.find(x=>x[0]===$('cc').value);$('ln').replaceChildren(...c.slice(2).map(x=>new Option(NL[x],x)));note()}
function note(){const g=lang(),n=$('ln-m');n.hidden=g==='ko';if(g!=='ko')n.textContent='견본 문구와 광고 표시가 '+NL[g]+'로 바뀌었습니다. 직접 고친 칸은 그대로 둡니다. 내 상품 이름과 자랑은 그 나라 말로 적어 주세요.'}
$('cc').onchange=()=>{langs();put();dirty();restart()};$('ln').onchange=()=>{note();put();dirty();restart()};
let dt=0;I.forEach(i=>$(i).addEventListener('input',()=>{edited.add(i);clearTimeout(dt);dt=setTimeout(dirty,350)}));
$('rs').onclick=()=>{edited.clear();put();dirty();restart()};$('fr').onchange=$('sz').onchange=()=>{size();restart()};
$('pl').onclick=restart;$('sn').onclick=async()=>{snd=!snd;if(snd){ac=ac||new(window.AudioContext||window.webkitAudioContext);await ac.resume();restart()}else if(stop){stop();stop=null}$('sn').setAttribute('aria-pressed',snd);$('sn').textContent=snd?'소리 끄기':'소리 켜기'};
// 사진
function pic(){if(!raw){img=null;cut=false}else{const c=$('ct').checked?A.cutout(raw):null;img=c||raw;cut=!!c;$('ph-m').textContent=c?'배경을 지웠습니다. 상품까지 지워졌으면 위 표시를 끄세요.':$('ct').checked?'배경이 여러 색이라 사진을 그대로 씁니다.':'사진을 그대로 씁니다.'}$('px').hidden=!raw;dirty();restart()}
$('ph').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;try{const b=await createImageBitmap(f,{imageOrientation:'from-image'}),k=Math.min(1,1400/Math.max(b.width,b.height)),c=document.createElement('canvas');c.width=Math.max(1,b.width*k|0);c.height=Math.max(1,b.height*k|0);c.getContext('2d').drawImage(b,0,0,c.width,c.height);raw=c;pic()}catch(_){$('ph-m').textContent='이 사진은 열 수 없습니다. JPG나 PNG로 바꿔 넣어 주세요.'}};
$('ct').onchange=()=>raw&&pic();$('px').onclick=()=>{raw=null;$('ph-m').textContent='견본 그림으로 돌아왔습니다.';pic()};
// 영상 파일
const say=(t,e)=>{$('mg').textContent=t};
const mime=()=>['video/mp4;codecs=avc1.640028,mp4a.40.2','video/mp4;codecs=avc1.42E01E,mp4a.40.2','video/mp4','video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm'].find(x=>{try{return MediaRecorder.isTypeSupported(x)}catch(_){return false}});
async function rec(M,cb){const mt=mime();ac=ac||new(window.AudioContext||window.webkitAudioContext);await ac.resume();const ds=ac.createMediaStreamDestination(),st=cv.captureStream(30);ds.stream.getAudioTracks().forEach(x=>st.addTrack(x));const r=new MediaRecorder(st,{mimeType:mt,videoBitsPerSecond:9e6}),ch=[];r.ondataavailable=e=>e.data.size&&ch.push(e.data);const s=spec(M),e=!edited.has('hk')&&lang()!=='ko';if(e)s.hook=D.L[lang()].h[M];A.draw(cx,cv.width,cv.height,0,s);const off=A.music(ac,ds,M,ac.currentTime+.05),done=new Promise(z=>r.onstop=z),b=performance.now();let bad=false;r.start(500);await new Promise(z=>{(function f(){const t=(performance.now()-b)/1000;if(document.hidden){bad=true}A.draw(cx,cv.width,cv.height,Math.min(t,A.T),s);cb(Math.min(1,t/A.T));t<A.T+.15&&!stopAll&&!bad?requestAnimationFrame(f):z()})();document.addEventListener('visibilitychange',()=>{if(document.hidden){bad=true;z()}},{once:true})});r.stop();await done;off();st.getTracks().forEach(x=>x.stop());if(bad)throw Error('hidden');if(stopAll)return null;return{b:new Blob(ch,{type:mt.split(';')[0]}),x:mt.includes('mp4')?'mp4':'webm'}}
function add(o,M){$('out').hidden=false;const u=URL.createObjectURL(o.b),d=document.createElement('div'),v=document.createElement('video'),a=document.createElement('a');v.src=u;v.controls=true;v.playsInline=true;v.loop=true;v.setAttribute('aria-label',MN[M]+' 광고 영상');a.className='b p';a.href=u;a.download=('광고_'+($('nm').value||'상품')+'_'+MN[M]).replace(/[^\p{L}\p{N}_-]+/gu,'_')+'.'+o.x;a.textContent=MN[M]+' 받기';d.append(v,a);$('rl').append(d);return a}
async function make(list){if(busy){stopAll=true;return}if(!mime()||!cv.captureStream){say('이 브라우저는 영상 저장을 지원하지 않습니다. 크롬이나 엣지에서 열어 주세요.');return}if(stop){stop();stop=null}busy=true;stopAll=false;const bt=[$('rc'),$('rt')],tx=bt.map(x=>x.textContent);bt[0].textContent='멈추기';bt[1].disabled=true;let n=0,last;try{for(const M of list){const o=await rec(M,k=>say(`${list.length>1?(n+1)+'/'+list.length+'편, ':''}만드는 중 ${Math.round(k*100)}%. 이 화면을 켜 두세요.`));if(!o)break;last=add(o,M);n++}say(stopAll?`멈췄습니다. ${n}편을 만들었습니다.`:`${n}편을 만들었습니다. 아래에서 받으세요.`);if(list.length===1&&last)last.click();if(n)$('out').scrollIntoView({behavior:still?'auto':'smooth',block:'nearest'})}catch(e){say(e.message==='hidden'?`다른 화면으로 옮겨서 멈췄습니다. ${n}편은 아래에 있습니다. 이 화면을 켜 둔 채 다시 눌러 주세요.`:'영상을 만들지 못했습니다. 화면을 새로 열고 다시 눌러 주세요.')}bt.forEach((x,i)=>{x.textContent=tx[i];x.disabled=false});busy=false;restart();queue()}
$('rc').onclick=()=>make([m]);$('rt').onclick=()=>make([0,1,2,3,4,5,6,7,8,9]);
// 제안 글
const V=i=>$(i).value.trim(),li=s=>s.split('\n').map(x=>x.trim()).filter(Boolean),el=(t,x)=>{const e=document.createElement(t);e.textContent=x;return e},ul=a=>{const u=document.createElement('ul');a.forEach(x=>u.append(el('li',x)));return u};
function doc(){const d=$('dc');d.replaceChildren(el('h3',`${V('o2')}께 드리는 제안`),el('p',V('o3')),el('p','먼저 견본 광고 한 편을 만들어 함께 보냅니다. 보시고 정하세요.'),el('h4','해 드리는 일'),ul(li(V('o4'))),el('h4','안 되는 일'),ul(li(V('o5'))),el('h4','값과 날짜'),el('p',`값: ${V('o6')}`),el('p',`걸리는 날: ${V('o7')}`),el('h4','마음에 들지 않으면'),el('p',V('o8')+'.'),el('h4','시작하려면'),el('p','상품 사진 세 장과 꼭 넣을 말 한 줄을 보내 주세요. 궁금한 점은 답장으로 물어보셔도 됩니다.'),el('p',`${V('o1')} ${V('o9')}`));
const M=[['먼저 물어 오신 분께',`안녕하세요, ${V('o1')}입니다. 문의해 주셔서 고맙습니다.\n말씀하신 상품으로 10초 견본 광고를 한 편 만들었습니다. 함께 보낸 글에 하는 일, 안 되는 일, 값을 모두 적었습니다. 편하실 때 보시고 궁금한 점만 답장 주세요.`],['이틀 뒤 답이 없을 때, 한 번만',`안녕하세요, ${V('o1')}입니다. 보내 드린 견본 광고를 보셨는지 여쭙니다.\n고치고 싶은 장면이 있으면 한 줄로 알려 주세요. 지금 필요하지 않으시면 답하지 않으셔도 됩니다. 다시 연락드리지 않겠습니다.`],['하지 않기로 하셨을 때',`알려 주셔서 고맙습니다. 견본 광고는 그대로 쓰셔도 됩니다.\n나중에 필요하시면 이 대화에 답장 주세요. ${V('o1')} 드림`]];
$('ms').replaceChildren(...M.map(([a,b])=>{const w=document.createElement('div'),p=el('p',b),c=el('button','복사');p.className='ms';c.type='button';c.className='b o';c.style.marginBottom='22px';c.onclick=()=>copy(b,c);const h=el('h4',a);h.style.margin='0 0 6px';w.append(h,p,c);return w}))}
async function copy(t,b){const o=b.textContent;try{await navigator.clipboard.writeText(t);b.textContent='복사했습니다'}catch(_){b.textContent='글을 끌어서 복사해 주세요'}setTimeout(()=>b.textContent=o,1800)}
for(let i=1;i<10;i++)$('o'+i).addEventListener('input',doc);$('dcp').onclick=()=>copy($('dc').innerText,$('dcp'));$('dpr').onclick=()=>{document.body.classList.add('pr');print()};addEventListener('afterprint',()=>document.body.classList.remove('pr'));
langs();put();size();mark();doc();t0=performance.now();loop();document.fonts&&document.fonts.load('900 60px "Black Han Sans"','가').then(dirty).catch(()=>{});
})();
