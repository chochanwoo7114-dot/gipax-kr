// 주문받은 챗봇 만들기: node ops/chatbot/make.mjs 주문.json 나올폴더
// 주문.json {name,tel,talk,mail,color,hello,kind:'shop|hosp|…',limit:30,qa:[[묻는 말,비슷한 말,답],…]}. 손님 자료이므로 저장소에 두지 않는다
import fs from 'fs';import path from 'path';import {createRequire} from 'module';const rq=createRequire(import.meta.url),R=path.resolve(path.dirname(new URL(import.meta.url).pathname),'../..');
const B=rq(R+'/calldesk/chatbot/bot.js'),K=rq(R+'/calldesk/chatbot/pack.js'),[,,src,out]=process.argv,o=JSON.parse(fs.readFileSync(src,'utf8')),E=[];
if(!o.name||!(o.tel||o.mail))E.push('이름과 연락처가 있어야 합니다');if(!o.qa?.length)E.push('질문이 없습니다');if(o.limit&&o.qa.length>o.limit)E.push(`질문이 ${o.limit}개를 넘습니다`);
for(const[i,x]of(o.qa||[]).entries()){if(x.length!==3||!x[0]||!x[2])E.push(`${i+1}번 질문이나 답이 비었습니다`);if(/\[[^\]]+\]|\{[^}]+\}/.test(x[2]))E.push(`${i+1}번 답에 채우지 않은 칸이 있습니다: ${x[2]}`)}
const d={name:o.name,color:o.color||K.P[o.kind||'shop'][1],hello:o.hello||'안녕하세요. 무엇이 궁금하세요?',tel:o.tel||'',talk:o.talk||'',mail:o.mail||'',qa:o.qa||[],stop:K.stop[o.kind]||[]};
if(['hosp','dent'].includes(o.kind)&&!d.stop.length)E.push('병원 챗봇인데 멈춤 말이 없습니다');
d.qa.forEach((x,i)=>{const r=B.ask(x[0],d);if(r.i!==i)E.push(`${i+1}번 질문이 자기 답을 찾지 못합니다: ${x[0]}`)});
if(E.length){console.error(E.join('\n'));process.exit(1)}
fs.mkdirSync(out,{recursive:true});const J=JSON.stringify(d).replace(/</g,'\\u003c'),js=`window.GIPBOT_DATA=${J};\n`+fs.readFileSync(R+'/calldesk/chatbot/bot.js','utf8'),w=(f,s)=>fs.writeFileSync(path.join(out,f),s),e=s=>String(s).replace(/[&<>"]/g,c=>`&#${c.charCodeAt(0)};`),q=s=>'"'+String(s).replace(/^([=+\-@])/,"'$1").replace(/"/g,'""')+'"';
w('chatbot.js',js);w('미리보기.html',`<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${e(o.name)} 챗봇 미리보기</title><body style="font:17px/1.7 sans-serif;max-width:640px;margin:60px auto;padding:0 20px"><h1>${e(o.name)}</h1><p>오른쪽 아래 단추를 눌러 말을 걸어 보세요.</p><script src="chatbot.js"></script></body></html>`);
w('질문과_답.csv','\ufeff'+[['묻는 말','비슷한 말','답'],...d.qa].map(r=>r.map(q).join(',')).join('\r\n'));
w('다는_방법.txt',`${o.name} 챗봇을 다는 방법\r\n\r\n1. chatbot.js 파일을 홈페이지에 올립니다.\r\n2. 모든 화면의 맨 아래, </body> 바로 앞에 이 한 줄을 넣습니다.\r\n   <script src="/올린위치/chatbot.js" defer></script>\r\n3. 화면을 새로 열어 오른쪽 아래에 '자주 묻는 질문' 단추가 보이는지 봅니다.\r\n\r\n카페24: 디자인 편집에서 공통 레이아웃 파일 맨 아래\r\n아임웹: 환경설정의 공통 코드 삽입에서 body 끝\r\n워드프레스: 바닥글에 코드를 넣는 플러그인\r\n스마트스토어: 넣을 수 없습니다. 미리보기 화면의 주소를 공지에 적어 쓰세요.\r\n\r\n답을 고치려면 chatbot.js 첫 줄의 글을 고치거나 02-783-3114로 알려 주세요.\r\n`);console.log(`챗봇 만들었습니다: 질문 ${d.qa.length}개, ${out}`);
