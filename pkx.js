/* pkx.js — 업무 대행 AI 비서 구역 (2026-12-04). 마운트: <div id="pkx-mount" data-site="..."> */
(function(){
var CFG={"bizauto": ["말만 하면 끝까지 처리하는 업무 대행 AI 비서", "전화·예약·환불·서류 신청처럼 번거롭지만 꼭 해야 하는 일을 AI 비서가 대신 처리합니다. 대화로 답하는 데서 그치지 않고 실제로 일을 끝내되, 사람이 승인한 범위 안에서만 움직입니다.", "https://claude.ai/artifact/4gxmxYVyvyHAtTpMHmd9ey", "우리 업종용 AI 비서 구축 보기"], "agentops": ["AI 비서가 대신 일할 때 지키는 운영 원칙", "AI가 전화를 걸고 서류를 내는 시대에는 똑똑함보다 '맡긴 일만, 확인받고, 증거를 남기며' 하는 운영이 중요합니다. 에이전트옵스가 지키는 원칙을 직접 눌러 보세요.", "https://claude.ai/artifact/GGWni5NLJDhY9iN34hRkLT", "BIZAUTO 업무 대행 비서 보기"], "agentbuild": ["우리가 만들어 드리는 업무 대행 AI 비서", "업종마다 반복되는 전화·예약·환불·서류 업무를 대신 처리하는 AI 비서를 설계합니다. 일을 고르고 맡기는 정도를 정하면 처리 흐름이 바로 보입니다.", "https://claude.ai/artifact/GGWni5NLJDhY9iN34hRkLT", "BIZAUTO 업무 대행 비서 보기"], "aitx": ["중소기업 업무 대행 AI 비서 — 시범 도입", "직원 한 명이 하루에 몇 시간씩 쓰는 전화·예약·환불·서류 업무를 AI 비서가 대신 처리합니다. 사람이 승인한 범위 안에서만 움직이고, 한 일은 증거와 함께 보고합니다.", "https://claude.ai/artifact/GGWni5NLJDhY9iN34hRkLT", "BIZAUTO 업무 대행 비서 보기"], "hub": ["GIP 업무 대행 AI 비서", "말로 답하는 AI를 넘어, 전화·예약·환불·서류 신청을 대신 끝내는 AI 비서입니다. 중소기업 대표와 직원의 번거로운 일을 줄이는 방법을 직접 눌러 보세요.", "https://claude.ai/artifact/GGWni5NLJDhY9iN34hRkLT", "BIZAUTO 업무 대행 비서 보기"]};
var CSS=".pkx{--k:light-dark(#0f1b2d,#eef2f7);--b:light-dark(#ffffff,#0c121b);--s:light-dark(#f4f6f9,#121a26);--l:light-dark(#d9dfe7,#2a3547);--a:#c8102e;--g:light-dark(#0b5d63,#5cc6c9);color:var(--k);background:var(--s);border-top:1px solid var(--l);padding:clamp(28px,4vw,56px) max(5vw,16px);font:16px/1.6 system-ui,'Noto Sans KR',sans-serif}.pkx *{box-sizing:border-box;min-width:0}.pkx-in{max-width:1180px;margin:0 auto}.pkx h2{font-size:clamp(24px,3vw,34px);line-height:1.15;margin:0 0 6px;text-wrap:balance}.pkx-sub{margin:0 0 22px;opacity:.85;max-width:70ch}.pkx-top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:18px;align-items:start}@media(max-width:860px){.pkx-top{grid-template-columns:minmax(0,1fr)}}.pkx-box{background:var(--b);border:1px solid var(--l);border-radius:14px;padding:18px}.pkx-box h3{font-size:17px;margin:0 0 10px}.pkx-chips{display:flex;flex-wrap:wrap;gap:8px}.pkx-chips button,.pkx-lv button{font:inherit;font-size:15px;min-height:44px;padding:0 14px;border-radius:999px;border:1px solid var(--l);background:transparent;color:var(--k);cursor:pointer}.pkx-chips button[aria-pressed=true],.pkx-lv button[aria-pressed=true]{background:var(--k);color:var(--b);border-color:var(--k)}.pkx-chips button:focus-visible,.pkx-lv button:focus-visible{outline:3px solid var(--a);outline-offset:2px}.pkx-lv{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.pkx-flow{list-style:none;margin:0;padding:0;counter-reset:s}.pkx-flow li{counter-increment:s;display:grid;grid-template-columns:34px minmax(0,1fr);gap:10px;padding:10px 0;border-bottom:1px dashed var(--l)}.pkx-flow li:last-child{border:0}.pkx-flow li::before{content:counter(s);display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--g);color:#fff;font-weight:700;font-size:14px}.pkx-flow b{display:block;font-size:15px}.pkx-flow span{font-size:14px;opacity:.85}.pkx-flow li.hold::before{background:var(--a)}.pkx-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:12px;margin-top:18px}.pkx-c{background:var(--b);border:1px solid var(--l);border-radius:12px;padding:16px}.pkx-c b{display:block;font-size:16px;margin-bottom:4px}.pkx-c p{margin:0;font-size:14.5px}.pkx-row{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px;align-items:center}.pkx-row a{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:var(--a);color:#fff;text-decoration:none;font-weight:600}.pkx-n{font-size:13px;opacity:.75;margin-top:14px}@media(prefers-reduced-motion:no-preference){.pkx-flow li{animation:pkxin .35s both}}@keyframes pkxin{from{opacity:0;transform:translateY(4px)}}";
var SEC="<section class=\"pkx\" id=\"pkx-agent\" aria-labelledby=\"pkx-h\"><div class=\"pkx-in\">\n<h2 id=\"pkx-h\">__TITLE__</h2>\n<p class=\"pkx-sub\">__SUB__</p>\n<div class=\"pkx-top\">\n<div class=\"pkx-box\"><h3>1. 맡길 일을 고르세요</h3><div class=\"pkx-chips\" id=\"pkx-tasks\"></div>\n<h3 style=\"margin-top:16px\">2. 맡기는 정도(자율성)</h3><div class=\"pkx-lv\" id=\"pkx-lv\"></div>\n<p class=\"pkx-n\" id=\"pkx-lvn\"></p></div>\n<div class=\"pkx-box\" aria-live=\"polite\"><h3 id=\"pkx-ft\">비서가 이렇게 처리합니다</h3><ol class=\"pkx-flow\" id=\"pkx-flow\"></ol></div>\n</div>\n<div class=\"pkx-g\">\n<div class=\"pkx-c\"><b>여러 AI를 조합해 의도부터 파악</b><p>한 가지 모델에 모든 일을 맡기지 않습니다. 말뜻 이해·검색·문서 작성·음성 통화에 맞는 모델을 나눠 쓰고, 먼저 \"무엇을 원하는지\"를 확인합니다.</p></div>\n<div class=\"pkx-c\"><b>업무별 행동 매뉴얼</b><p>전화 인사, 용건 설명, 거절당했을 때, 모르는 질문을 받았을 때의 대처를 업무마다 수칙으로 정해 두어 상대에게 예의 바르고 판단이 흔들리지 않게 합니다.</p></div>\n<div class=\"pkx-c\"><b>고객마다 격리된 가상 작업실</b><p>고객사별로 분리된 가상 컴퓨터에서만 일합니다. 다른 고객의 자료와 섞이지 않고, 작업이 끝나면 작업실 기록을 정리합니다.</p></div>\n<div class=\"pkx-c\"><b>비밀번호·카드번호는 AI에 넘기지 않음</b><p>로그인 정보와 결제 정보는 사람이 직접 입력하거나 암호화 금고에 두고, AI는 그 값을 보지 못하게 설계합니다.</p></div>\n<div class=\"pkx-c\"><b>실행 전 확인, 처음에 AI임을 밝히기</b><p>전화·발송·결제처럼 되돌리기 어려운 일은 실행 직전에 한 번 더 확인받고, 통화 첫마디에 \"OO 회사의 AI 비서\"라고 밝힙니다.</p></div>\n<div class=\"pkx-c\"><b>한 일은 증거와 함께 보고</b><p>통화 요약, 접수 번호, 보낸 메일 사본처럼 확인할 수 있는 근거를 붙여 결과를 브리핑합니다. \"했다\"는 말만 남기지 않습니다.</p></div>\n<div class=\"pkx-c\"><b>한국 업무 환경에 맞춘 연결</b><p>정부24·홈택스·기업마당·지자체 공고처럼 중소기업이 매일 쓰는 곳의 서류·신청 흐름을 기준으로 설계합니다.</p></div>\n</div>\n<div class=\"pkx-row\"><a href=\"__CTA_HREF__\">__CTA__</a><span>상담: news@dailypress.co.kr · 02-783-3114</span></div>\n<p class=\"pkx-n\">시범 도입 단계의 설계 원칙입니다. 실제 연결 범위와 비용은 업무를 함께 확인한 뒤 정하며, 법적 효과가 있는 신청·결제·계약은 대표자 또는 담당자가 최종 승인합니다. 생성형 AI를 활용해 만들며, 모든 내용은 사람이 최종 확인합니다.</p>\n</div></section>";
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]});}
function mount(){var m=document.getElementById('pkx-mount');if(!m||m.dataset.done)return;m.dataset.done='1';
 var c=CFG[m.dataset.site]||CFG.hub;
 if(!document.getElementById('pkx-css')){var st=document.createElement('style');st.id='pkx-css';st.textContent=CSS;document.head.appendChild(st);}
 m.innerHTML=SEC.replace('__TITLE__',esc(c[0])).replace('__SUB__',esc(c[1])).replace('__CTA_HREF__',esc(c[2])).replace('__CTA__',esc(c[3]));
 run();}
function run(){
const T=[
 {k:'call',n:'거래처·고객센터 전화',f:[['의도 확인','누구에게, 무엇을, 원하는 결과가 무엇인지 확인합니다'],['통화 대본 준비','행동 매뉴얼로 인사·용건·예상 질문 답변을 정리합니다'],['실행 전 확인','전화를 걸기 직전 번호와 용건을 보여 드리고 승인을 받습니다',1],['통화','첫마디에 AI 비서임을 밝히고 용건만 처리합니다'],['결과 보고','통화 요약과 다음 할 일을 남깁니다']]},
 {k:'book',n:'예약·일정 조율',f:[['조건 파악','날짜·시간·인원·장소 조건을 확인합니다'],['후보 추리기','일정표와 맞는 후보를 2~3개로 줄입니다'],['실행 전 확인','예약할 곳과 시간을 보여 드리고 승인을 받습니다',1],['예약','격리된 작업실에서 예약을 진행합니다'],['결과 보고','확정 내역과 변경·취소 방법을 남깁니다']]},
 {k:'refund',n:'환불·해지 요청',f:[['근거 모으기','구매 내역·약관·지난 메일을 찾아 정리합니다'],['요청서 작성','환불 사유와 근거를 붙인 요청 문안을 만듭니다'],['실행 전 확인','보낼 내용과 받는 곳을 보여 드리고 승인을 받습니다',1],['접수','메일·고객센터로 접수하고 접수 번호를 받습니다'],['추적','답변 기한을 기록해 두고 늦어지면 알려 드립니다']]},
 {k:'docs',n:'서류·지원금 신청',f:[['자격 확인','공고 원문과 회사 정보를 대조해 자격을 확인합니다'],['서류 준비','필요 서류 목록과 초안을 만듭니다'],['사람이 입력','로그인·공동인증서·서명은 담당자가 직접 합니다',1],['제출 보조','입력 칸 채우기와 첨부를 돕습니다'],['결과 보고','제출 확인증과 마감 일정을 정리합니다']]},
 {k:'tax',n:'세금계산서·정산',f:[['자료 수집','거래 내역과 계약서를 모읍니다'],['대조','금액·공급자·날짜가 맞는지 확인합니다'],['실행 전 확인','발행 내용을 보여 드리고 승인을 받습니다',1],['발행 보조','홈택스 입력을 돕고 사본을 보관합니다'],['결과 보고','발행 목록과 미수금 현황을 정리합니다']]},
 {k:'mail',n:'거래처 메일 회신',f:[['맥락 읽기','이전 메일 흐름과 약속 사항을 확인합니다'],['초안 작성','회사 말투에 맞춘 회신 초안을 만듭니다'],['실행 전 확인','받는 사람과 본문을 보여 드리고 승인을 받습니다',1],['발송','승인된 내용만 보냅니다'],['결과 보고','보낸 사본과 회신 기한을 남깁니다']]}];
const L=[['알림만','비서는 찾고 정리만 합니다. 실행은 모두 사람이 합니다.'],['확인 후 실행','되돌리기 어려운 단계마다 승인을 받고 실행합니다. 기본값입니다.'],['정해 둔 일은 자동','미리 허락한 반복 업무만 자동 처리하고, 그 밖의 일은 확인을 받습니다.']];
let t=0,lv=1;const $=id=>document.getElementById(id);
function draw(){
 $('pkx-tasks').innerHTML=T.map((x,i)=>'<button type="button" data-i="'+i+'" aria-pressed="'+(i===t)+'">'+x.n+'</button>').join('');
 $('pkx-lv').innerHTML=L.map((x,i)=>'<button type="button" data-l="'+i+'" aria-pressed="'+(i===lv)+'">'+(i+1)+'단계 · '+x[0]+'</button>').join('');
 $('pkx-lvn').textContent=L[lv][1];
 $('pkx-ft').textContent=T[t].n+' — 비서가 이렇게 처리합니다';
 $('pkx-flow').innerHTML=T[t].f.map(s=>{let h=s[2];let d=s[1];if(h&&lv===0)d='여기서 멈추고 담당자에게 넘깁니다';if(h&&lv===2&&t!==3)d='미리 허락한 범위면 바로 실행하고, 벗어나면 승인을 받습니다';return '<li'+(h?' class="hold"':'')+'><div><b>'+s[0]+'</b><span>'+d+'</span></div></li>'}).join('');
}
document.addEventListener('click',e=>{const b=e.target.closest('#pkx-tasks button,#pkx-lv button');if(!b)return;if(b.dataset.i!==undefined)t=+b.dataset.i;else lv=+b.dataset.l;draw();});
if(document.getElementById('pkx-tasks'))draw();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
})();

/* pkx v2 (2026-12-04) — 신뢰·보안 설계 구역: 피클 공식 사이트 벤치마킹(원칙 5·열람 범위·3구역 격리·승인 카드·사용 기록·실패 규칙·FAQ) */
(function(){
var CSS2=".pkt{--k:light-dark(#0f1b2d,#eef2f7);--b:light-dark(#ffffff,#0c121b);--s:light-dark(#ffffff,#0a1018);--l:light-dark(#d9dfe7,#2a3547);--a:#c8102e;--g:light-dark(#0b5d63,#5cc6c9);color:var(--k);background:var(--s);border-top:1px solid var(--l);padding:clamp(28px,4vw,56px) max(5vw,16px);font:16px/1.6 system-ui,'Noto Sans KR',sans-serif}"+
".pkt *{box-sizing:border-box;min-width:0}.pkt-in{max-width:1180px;margin:0 auto}.pkt h2{font-size:clamp(24px,3vw,34px);line-height:1.15;margin:0 0 6px;text-wrap:balance}.pkt h3{font-size:18px;margin:30px 0 12px}.pkt-sub{margin:0 0 18px;opacity:.85;max-width:72ch}"+
".pkt-mq{overflow:hidden;border:1px solid var(--l);border-radius:999px;padding:10px 0;margin:0 0 22px;mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}.pkt-mq div{display:flex;gap:28px;width:max-content;animation:pktm 40s linear infinite;white-space:nowrap;font-size:15px}@keyframes pktm{to{transform:translateX(-50%)}}@media(prefers-reduced-motion:reduce){.pkt-mq div{animation:none;flex-wrap:wrap;width:auto;white-space:normal;padding:0 16px}}"+
".pkt-p{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}@media(max-width:900px){.pkt-p{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:520px){.pkt-p{grid-template-columns:minmax(0,1fr)}}.pkt-c{background:var(--b);border:1px solid var(--l);border-radius:14px;padding:16px}.pkt-c b{display:block;font-size:16px;margin-bottom:4px;color:var(--g)}.pkt-c p{margin:0;font-size:14px;opacity:.9}"+
".pkt-t{width:100%;border-collapse:collapse;background:var(--b);border:1px solid var(--l);border-radius:14px;overflow:hidden;font-size:15px}.pkt-t th,.pkt-t td{text-align:left;vertical-align:top;padding:12px 14px;border-bottom:1px solid var(--l)}.pkt-t th{width:9.5em;white-space:nowrap}.pkt-t tr:last-child>*{border-bottom:0}"+
".pkt-z{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}@media(max-width:820px){.pkt-z{grid-template-columns:minmax(0,1fr)}}.pkt-z .pkt-c{border-top:4px solid var(--g)}.pkt-z .pkt-c:first-child{border-top-color:var(--a)}"+
".pkt-two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;align-items:start}@media(max-width:820px){.pkt-two{grid-template-columns:minmax(0,1fr)}}"+
".pkt-card{background:var(--b);border:2px solid var(--k);border-radius:16px;padding:16px}.pkt-card .row{display:flex;justify-content:space-between;gap:10px;padding:6px 0;border-bottom:1px dashed var(--l);font-size:15px}.pkt-card .row b{font-variant-numeric:tabular-nums}.pkt-card .up{color:var(--a);font-weight:700}.pkt-btns{display:flex;gap:8px;margin-top:12px}.pkt-btns button{font:inherit;min-height:44px;flex:1;border-radius:10px;border:1px solid var(--l);background:transparent;color:var(--k);cursor:pointer}.pkt-btns button.ok{background:var(--k);color:var(--b)}.pkt-btns button:focus-visible,.pkt summary:focus-visible{outline:3px solid var(--a);outline-offset:2px}.pkt-out{min-height:1.6em;margin:10px 0 0;font-size:14px}"+
".pkt ul.r{margin:0;padding-left:1.2em}.pkt ul.r li{margin:4px 0}.pkt details{background:var(--b);border:1px solid var(--l);border-radius:12px;padding:0 16px;margin:0 0 8px}.pkt summary{cursor:pointer;font-weight:700;padding:14px 0;min-height:44px}.pkt details p{margin:0 0 14px;opacity:.9}.pkt-note{font-size:13px;opacity:.75;margin-top:18px}";
var JOBS=['📞 거래처에 대신 전화해요','📅 미팅 일정을 맞춰요','↩️ 환불·해지를 요청해요','📄 지원금 서류를 준비해요','🧾 세금계산서 발행을 도와요','✉️ 거래처 메일 회신 초안을 써요','🔎 공고·입찰 마감을 챙겨요'];
var H='<section class="pkt" id="pkx-trust" aria-labelledby="pkt-h"><div class="pkt-in">'+
'<h2 id="pkt-h">회사 정보를 맡겨도 되는 이유 — 신뢰 설계</h2>'+
'<p class="pkt-sub">업무 대행 비서는 메일·일정·거래처·계좌처럼 회사에서 가장 민감한 정보를 다룹니다. 그래서 "얼마나 똑똑한가"보다 "어디까지 보고, 누가 볼 수 있고, 무엇을 남기는가"를 먼저 정했습니다.</p>'+
'<div class="pkt-mq" aria-label="맡길 수 있는 일 예시"><div>'+JOBS.concat(JOBS).map(function(x,i){return '<span'+(i>=JOBS.length?' aria-hidden="true"':'')+'>'+x+'</span>'}).join('')+'</div></div>'+
'<h3>다섯 가지 설계 원칙</h3><div class="pkt-p">'+
[['소유권','회사 정보의 주인은 회사입니다. 쓰임도 회사가 정합니다.'],['최소 권한','각 업무에는 그 일에 꼭 필요한 권한과 정보만 줍니다.'],['투명성','언제, 어떤 정보가 어디에 쓰였는지 기록으로 보여 드립니다.'],['통제','맡기는 기간과 공개 범위, 자동화 단계를 회사가 직접 정합니다.'],['검증 가능성','말로만 안전하다고 하지 않고, 확인할 수 있는 방식을 지향합니다.']].map(function(x){return '<div class="pkt-c"><b>'+x[0]+'</b><p>'+x[1]+'</p></div>'}).join('')+'</div>'+
'<h3>누가 무엇을 볼 수 있나요?</h3><table class="pkt-t"><tbody>'+
'<tr><th scope="row">우리 회사 AI 비서</th><td>맡긴 업무에 필요한 대화·메일·일정 내용을 봅니다. 비밀번호·카드번호·공동인증서는 갖고 있지 않습니다.</td></tr>'+
'<tr><th scope="row">AI 모델 제공사</th><td>요청마다 답을 만드는 데 필요한 부분만 전달합니다. 고객 정보를 외부에 판매하거나 광고에 쓰지 않습니다.</td></tr>'+
'<tr><th scope="row">GIP 운영팀</th><td>회사가 요청한 문제 해결이나 안전 대응처럼 필요한 경우에만, 인증을 거쳐 열람합니다. 열람할 때마다 기록이 남고, 계좌·카드 번호는 가려집니다.</td></tr>'+
'<tr><th scope="row">거래처·외부인</th><td>회사가 허락한 범위 안에서 비서가 전한 말만 듣습니다. 밖에서 응대하는 비서는 읽고 말하기만 하며 결제·예약·파일 변경 권한이 없습니다.</td></tr>'+
'</tbody></table>'+
'<h3>세 구역으로 나눠 일합니다</h3><div class="pkt-z">'+
'<div class="pkt-c"><b>① 잠긴 금고</b><p>계정·카드·인증 정보는 별도 금고에 암호화해 두고, AI는 직접 꺼내지 못합니다. 쓸 때마다 기록이 남습니다.</p></div>'+
'<div class="pkt-c"><b>② 회사 전용 작업 브라우저</b><p>회사마다 따로 쓰는 브라우저에서 웹 업무를 처리합니다. 직원 PC의 방문 기록·저장된 비밀번호에는 접근하지 않습니다.</p></div>'+
'<div class="pkt-c"><b>③ 파일 작업실</b><p>문서를 만들고 고치는 일은 그 회사 파일만 보이는 격리된 공간에서 합니다. 문제가 생겨도 금고나 다른 회사로 번지지 않습니다.</p></div></div>'+
'<div class="pkt-two"><div><h3>돈이 나가는 일은 카드로 먼저 묻습니다</h3><div class="pkt-card" role="group" aria-label="승인 카드 예시">'+
'<div class="row"><span>업무</span><b>세금계산서 발행 (예시)</b></div><div class="row"><span>거래처</span><b>○○상사</b></div><div class="row"><span>승인한 금액</span><b>1,100,000원</b></div><div class="row"><span>발행 직전 금액</span><b id="pkt-amt">1,100,000원</b></div>'+
'<div class="pkt-btns"><button type="button" id="pkt-sim">금액 변경 상황 보기</button></div><div class="pkt-btns"><button type="button" class="ok" id="pkt-ok">승인</button><button type="button" id="pkt-no">거절</button></div><p class="pkt-out" id="pkt-out" aria-live="polite">승인 전에는 아무것도 실행하지 않습니다.</p></div></div>'+
'<div><h3>멈추고 알리는 규칙</h3><ul class="r">'+
'<li>승인한 금액보다 많아지면, 늘어난 만큼을 먼저 보여 주고 다시 묻습니다. 금액이 작아도 같습니다.</li>'+
'<li>상품·날짜·거래처가 바뀌면 무엇이 달라졌는지 알리고 다시 확인합니다.</li>'+
'<li>화면이 끊기면 바로 다시 실행하지 않고, 이미 처리됐는지부터 확인합니다.</li>'+
'<li>같은 오류로 두 번 실패하면 그 방법을 멈추고 무엇이 막혔는지 보고합니다.</li>'+
'<li>처리 뒤에는 확인 번호·발행 번호를 받아 보고서에 남깁니다.</li>'+
'<li>건강·급여·개인 사생활처럼 민감한 내용은 기본적으로 누구에게도 말하지 않습니다.</li>'+
'<li>정해 둔 기간 동안 쓰지 않으면 계정 접근이 저절로 꺼집니다.</li></ul></div></div>'+
'<h3>자주 묻는 질문</h3>'+
[['AI가 우리 회사 비밀번호나 카드 번호를 보나요?','보지 않도록 설계합니다. 비밀번호·카드번호·인증 정보는 금고에 암호화해 두고, 로그인이나 결제 순간에만 필요한 값이 해당 사이트 입력란에 들어갑니다. AI가 받는 결과에서는 값이 가려집니다. 공동인증서와 전자서명은 담당자가 직접 합니다.'],['GIP 직원이 우리 대화를 볼 수 있나요?','문제 해결·안전 대응·법적 의무처럼 필요한 경우에만, 인증을 거친 담당자가 볼 수 있고 볼 때마다 기록이 남습니다. 열람 기록은 회사가 요청하면 보여 드립니다.'],['비서가 멋대로 결제하거나 메일을 보낼 위험은 없나요?','되돌리기 어려운 일은 무엇을, 누구에게, 얼마에 하는지 먼저 보여 주고 승인한 범위 안에서만 진행합니다. 범위가 분명하지 않으면 먼저 묻습니다.'],['무엇을 했는지 나중에 확인할 수 있나요?','네. 계정·카드가 쓰인 시각과 장소, 비서가 한 일과 결과 증빙을 사용 기록으로 남깁니다. 기록은 회사가 지정한 사람만 볼 수 있습니다.']].map(function(x){return '<details><summary>'+x[0]+'</summary><p>'+x[1]+'</p></details>'}).join('')+
'<p class="pkt-note">이 구역은 GIP 업무 대행 비서의 시범 도입 단계 설계 원칙입니다. 세부 보안 구현과 보관 기간은 도입 계약 시 문서로 확인해 드립니다. 문의 news@dailypress.co.kr · 02-783-3114</p>'+
'</div></section>';
function go(){var a=document.getElementById('pkx-agent');if(!a){return false}if(document.getElementById('pkx-trust'))return true;
 var st=document.createElement('style');st.id='pkt-css';st.textContent=CSS2;document.head.appendChild(st);
 a.insertAdjacentHTML('afterend',H);
 var o=document.getElementById('pkt-out'),amt=document.getElementById('pkt-amt'),up=false;
 document.getElementById('pkt-sim').onclick=function(){up=!up;amt.innerHTML=up?'1,155,000원 <span class="up">(+55,000원)</span>':'1,100,000원';o.textContent=up?'발행 직전 금액이 55,000원 늘었습니다. 늘어난 이유(부가 항목 추가)를 보여 드리고 다시 승인을 받습니다.':'금액이 승인한 범위 안입니다.';};
 document.getElementById('pkt-ok').onclick=function(){o.textContent=up?'늘어난 금액까지 승인했습니다. 발행 후 발행 번호를 보고서에 남깁니다. (예시 화면)':'승인한 범위 그대로 발행합니다. 발행 번호를 보고서에 남깁니다. (예시 화면)';};
 document.getElementById('pkt-no').onclick=function(){o.textContent='거절했습니다. 아무것도 실행하지 않고 담당자에게 넘깁니다.';};
 return true;}
var n=0;(function tick(){if(go()||++n>40)return;setTimeout(tick,150)})();
})();
