(()=>{'use strict';
const $=i=>document.getElementById(i),e=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
/* 회원사에 나눌 무료 화면. 유료 상품은 여기에 넣지 않는다 */
const S=[['담당자책상','경리, 총무, 인사, 안전, 구매 담당자가 이번 주에 챙길 신고와 일을 날짜순으로 봅니다.','/desk/'],['다음방문','고친 집을 적어 두면 다음 점검할 때가 된 고객을 알려 줍니다. 수리와 설비 사장님께 맞습니다.','/visit/'],['복지한칸','경조사, 건강, 육아 가운데 직원에게 먼저 필요한 복지를 골라 봅니다.','/perks/'],['중소기업 앱','업종과 고민을 고르면 오늘 할 일과 계산 화면을 골라 줍니다. 무료 앱이 100개입니다.','/sme/'],['우리집 지원금 찾기','사장님과 직원이 받을 수 있는 정부 지원을 가족 상황에 맞춰 찾습니다.','https://www.bojo24.co.kr/']];
const NO=/(시청|구청|군청|도청|주민센터|세무서|노동청|국세청|공단|은행|경찰|검찰|법원|소방서|정부|부처)/,tel=t=>/^0\d{8,10}$/.test(t.replace(/\D/g,'')),name=n=>n.length>1&&n.length<31&&!NO.test(n)&&!/https?:|www\.|[<>]/i.test(n);
const q=new URLSearchParams(location.hash.slice(1)),G=(q.get('g')||'').trim();
if(G&&name(G)){const t=tel(q.get('t')||'')?q.get('t').replace(/[^\d-]/g,''):'',k=(q.get('s')||'').split(',').map(Number).filter(i=>S[i]),L=k.length?k:[0,1,2,3,4];
for(const i of['h1s','make','how','fq','nv'])$(i).hidden=true;$('mb').hidden=$('ml').hidden=false;$('mt').textContent=G+' 회원사에 전하는 무료 화면';
$('mp').textContent='국회일보사가 만들고 운영하는 화면입니다. '+(t?`단체에 물어볼 일은 ${t}로 전화해 주세요.`:'단체에 물어볼 일은 평소 연락하시던 곳으로 해 주세요.');
$('sl').innerHTML=L.map(i=>`<li><div><h3>${S[i][0]}</h3><p>${S[i][1]}</p></div><a class="b" href="${S[i][2]}">열어 보기</a></li>`).join('');
$('at').textContent='소식 받기와 물어보기';$('ap').textContent='여기에 적은 내용은 지팍스로 옵니다. 단체에는 전하지 않습니다.';$('fm-k').value='회원사로 소식 받기';$('fm-x').value='소속 단체: '+G+'\n'}
else{
$('g3').insertAdjacentHTML('beforeend',S.map((s,i)=>`<label class="ck"><input type="checkbox" value="${i}" ${i==1?'':'checked'}><span>${s[0]}</span></label>`).join(''));
const get=()=>{const n=$('g1').value.trim(),t=$('g2').value.trim(),k=[...$('g3').querySelectorAll('input:checked')].map(x=>+x.value);return{n,t,k,u:`${location.origin}/desk/group/#g=${encodeURIComponent(n)}${tel(t)?'&t='+t.replace(/[^\d-]/g,''):''}&s=${k}`}};
const draw=()=>{const d=get(),ok=name(d.n);$('pg').innerHTML=`<header><b>${e(d.n)||'단체 이름'}</b><span>회원사 안내문</span></header><h3>회사 일을 덜어 주는 무료 화면을 전합니다</h3><ul>${d.k.map(i=>`<li><b>${S[i][0]}</b><span>${S[i][1]}</span></li>`).join('')||'<li>나눌 화면을 하나 이상 골라 주세요.</li>'}</ul><div class="ft"><span id="qr"></span><p>${ok&&d.k.length?'휴대폰 사진기로 찍으면 바로 열립니다.':'단체 이름을 적으면 여기에 찍어서 여는 네모 그림이 생깁니다.'} 가입하지 않고 무료로 씁니다.${tel(d.t)?' 문의 '+e(d.t):''}<br>만든 곳 지팍스 www.gipax.kr</p></div>`;
if(ok&&d.k.length&&window.qrcode){try{qrcode.stringToBytes=qrcode.stringToBytesFuncs['UTF-8'];const r=qrcode(0,'L');r.addData(d.u);r.make();$('qr').innerHTML=r.createImgTag(6,12,'회원사 화면으로 가는 QR 코드')}catch(_){}}};
const good=()=>{const d=get(),m=$('msg');if(!name(d.n)){m.textContent=NO.test(d.n)?'관공서나 은행으로 보일 수 있는 이름은 쓸 수 없습니다.':'단체 이름을 두 글자 이상 적어 주세요.';$('g1').focus();return}if(d.t&&!tel(d.t)){m.textContent='전화번호를 다시 확인해 주세요. 없으면 비워 두셔도 됩니다.';$('g2').focus();return}if(!d.k.length){m.textContent='나눌 화면을 하나 이상 골라 주세요.';return}return d};
const copy=async t=>{try{await navigator.clipboard.writeText(t)}catch(_){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}};
$('b1').onclick=async()=>{const d=good();if(!d)return;await copy(`[${d.n}] 회사 일을 덜어 주는 무료 화면을 전합니다. ${d.k.map(i=>S[i][0]).join(', ')}. 가입하지 않고 바로 쓰실 수 있습니다.\n${d.u}`);$('msg').textContent='복사했습니다. 먼저 내 휴대폰에서 열어 보신 뒤 보내 주세요.'};
$('b2').onclick=async()=>{const d=good();if(!d)return;await copy(`회사 일을 덜어 주는 무료 화면을 전합니다\n\n작은 회사와 가게가 가입하지 않고 바로 쓸 수 있는 화면입니다. 필요한 것만 골라 써 보세요.\n\n${d.k.map(i=>S[i][0]+': '+S[i][1]).join('\n')}\n\n여는 곳: ${d.u}\n적은 내용은 쓰는 기기 안에만 남습니다. 국회일보사가 만들고 운영합니다.${tel(d.t)?`\n문의: ${d.n} ${d.t}`:''}`);$('msg').textContent='복사했습니다. 회보나 게시판에 붙여 넣으세요.'};
$('b3').onclick=()=>{if(good()){$('msg').textContent='';draw();print()}};
$('gf').addEventListener('input',draw);$('gf').addEventListener('submit',v=>v.preventDefault());draw();addEventListener('load',draw)}
addEventListener('hashchange',()=>/^#g=/.test(location.hash)&&location.reload());
})();
