const fs=require('fs'),D=require('docx');const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,ShadingType,ExternalHyperlink,HeadingLevel,BorderStyle,Footer,PageNumber,LevelFormat,VerticalAlign,AlignmentType}=D;
const F='Malgun Gothic',G='123A5A',BL='0A4A9E',X=JSON.parse(fs.readFileSync(__dirname+'/d.json')),KD=JSON.parse(fs.readFileSync(__dirname+'/kinds.json'));
const T=(t,o={})=>new TextRun({text:t,font:F,size:22,...o}),B=(t,o={})=>T(t,{bold:true,...o});
const P=(t,o={})=>new Paragraph({spacing:{after:110,line:300},...o,children:(Array.isArray(t)?t:[t]).map(x=>typeof x=='string'?T(x):x)});
const H=(t,o={})=>new Paragraph({heading:HeadingLevel.HEADING_1,...o,children:[new TextRun({text:t,font:F})]}),H2=t=>new Paragraph({heading:HeadingLevel.HEADING_2,children:[new TextRun({text:t,font:F})]});
const L=(t,r='b')=>new Paragraph({numbering:{reference:r,level:0},spacing:{after:70,line:290},children:(Array.isArray(t)?t:[t]).map(x=>typeof x=='string'?T(x):x)});
const no={style:BorderStyle.NONE,size:0,color:'FFFFFF'},bd={style:BorderStyle.SINGLE,size:4,color:'BFCBC4'},BD={top:bd,bottom:bd,left:no,right:no};
const pg=(x,s)=>x instanceof Paragraph?x:new Paragraph({spacing:{line:260},children:(Array.isArray(x)?x:[x]).map(y=>typeof y=='string'?T(y,{size:s}):y)});
const cell=(c,w,o={})=>new TableCell({width:{size:w,type:WidthType.DXA},borders:BD,verticalAlign:o.top?VerticalAlign.TOP:VerticalAlign.CENTER,margins:{top:60,bottom:60,left:80,right:80},shading:o.h?{type:ShadingType.CLEAR,fill:'EAF2F7',color:'auto'}:undefined,children:o.h?[new Paragraph({children:[B(c,{size:o.s})]})]:(c&&c.many?c.many:[c]).map(x=>pg(x,o.s))});
const tab=(W,hd,rows,s=20)=>new Table({width:{size:W.reduce((a,b)=>a+b),type:WidthType.DXA},columnWidths:W,rows:[...(hd?[new TableRow({tableHeader:true,cantSplit:true,children:hd.map((h,i)=>cell(h,W[i],{h:1,s}))})]:[]),...rows.map(r=>new TableRow({cantSplit:true,children:r.map((c,i)=>cell(c,W[i],{s}))}))]});
const lk=(n,u,g,s=20)=>new ExternalHyperlink({link:u,children:[new TextRun({text:n,font:F,size:s,bold:true,color:g?BL:G,underline:{}})]});
const U='https://www.gipax.kr';
const good=()=>tab([600,3300,5738],['','장점','내용'],X.good.map((a,i)=>[String(i+1),[B(a[0],{size:20})],a[1]]));
const cs=l=>tab([2500,3100,4038],['하는 일','지금','바꾼 뒤'],l.map(c=>[{many:[new Paragraph({spacing:{line:260},children:[lk(c[1],U+c[4])]})]},c[2],[B(c[3],{size:20})]]));
function build(w){const k=KD[w[0]],a=X.case.filter(c=>c[5].includes(w[0])),z=X.case.filter(c=>!c[5].includes(w[0]));const C=[
new Paragraph({spacing:{after:140},children:[B('우리 기관에 맞는 앱을 만들어 드립니다',{size:42,color:G})]}),
P(T(`받는 곳: ${w[1]} 담당자님. 제안하는 곳: 지팍스(GIPAX). 2026년 12월 28일.`,{size:19,color:'555555'})),
P(['그동안 행정 절차에서 가장 불편하고 번거롭던 일을 ',B('지팍스가 앱으로 자동화해 드립니다'),'. '+w[2]]),
P([w[3]+' 한 화면을 먼저 만들어 보여 드리고, 써 보신 뒤 계약을 정하시면 됩니다.']),
H('지금 쓰는 앱과 비어 있는 곳'),tab([2400,7238],null,k.used.map(r=>[[B(r[0],{size:20})],r[1]])),new Paragraph({spacing:{before:140,after:110,line:300},children:[T(k.gap)]}),
H('먼저 써 보실 앱 10가지'),P('이름을 누르면 바로 열립니다. 가입과 설치가 없습니다.',{keepNext:true}),tab([3000,3300,3338],['앱','줄이려는 일','하는 일'],k.ten.map(a=>[{many:[new Paragraph({spacing:{line:260},children:[lk(a.n,U+a.u)]})]},a.w,a.h])),
new Paragraph({spacing:{before:140,after:110,line:300},children:[T('이 밖에 맞춤으로 바꿔 드리는 앱 100가지는 따로 드리는 설명 자료에 적었습니다.')]}),
H('도움을 받으면 누리는 장점 10가지'),good(),
H('행정 효율화와 사무 혁신 사례 20가지'),P('이름을 누르면 지금 만들어 둔 앱이 열립니다. 우리 기관의 양식과 규정에 맞게 바꿔 드립니다.',{keepNext:true}),
H2(`${w[1]}에 먼저 권하는 ${a.length}가지`),cs(a),H2(`다른 기관에 권하는 ${z.length}가지`),cs(z),
H('만드는 순서'),...X.how.map(h=>L([B(h[0]+'. '),h[1]],'n')),
H('4주 동안 무료로 써 보기'),L([B('첫 주. '),'부서 한 곳이 앱 두 개를 고르고, 지금 걸리는 시간을 잽니다.'],'m'),L([B('둘째, 셋째 주. '),'실제 일에 쓰면서 틀린 곳과 불편한 곳을 적습니다. 저희가 고칩니다.'],'m'),L([B('넷째 주. '),'걸린 시간과 고친 것을 한 장으로 정리해 드립니다. 쓰지 않기로 하셔도 비용이 없습니다.'],'m'),
H('그다음 고르시는 방법'),tab([2500,4138,3000],['방법','들어가는 것','값(부가세 별도)'],k.opt.map(r=>[[B(r[0],{size:20})],r[1],r[2]])),new Paragraph({spacing:{before:120,after:110,line:300},children:[T('서버 이용료, 도메인 등록비, 접근성 인증 심사비는 들어 있지 않습니다. 계약 방법은 기관의 계약 부서가 정합니다.')]}),P('맞춤 개발은 하는 일과 화면 수를 들은 뒤 견적으로 알려 드립니다. 이미 만들어 둔 앱의 값은 누리집에 적어 두었습니다.'),P([lk('기관 구매 안내와 결재 서류',U+'/buy/',0,22)]),
H('미리 알려 드리는 것'),...X.line.map(t=>L(t.replace('아래 사례는','이 제안서의 사례는'))),
H('확인한 곳'),...k.src.map(t=>L(t)),L('부서 업무에 관한 설명은 저희 판단입니다. 다르게 하고 계시면 알려 주십시오.'),H('문의'),P(['가장 번거로운 일 하나만 알려 주시면 영업일 하루 안에 답을 드립니다.']),P('지팍스(GIPAX) 대표 조광진, 사업자등록번호 882-01-04477. 전화 02-783-3114, news@dailypress.co.kr'),P([lk('gipax.kr/custom',U+'/custom/',0,22)])];
return new Document({creator:'지팍스',title:w[1]+' 맞춤 앱 제안서',styles:{default:{document:{run:{font:F,size:22}},heading1:{run:{font:F,size:29,bold:true,color:G},paragraph:{spacing:{before:300,after:110},keepNext:true}},heading2:{run:{font:F,size:22,bold:true},paragraph:{spacing:{before:220,after:80},keepNext:true}}}},numbering:{config:[{reference:'b',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:360,hanging:260}}}}]},{reference:'m',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1.',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:400,hanging:400}}}}]},{reference:'n',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1.',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:400,hanging:400}}}}]}]},
sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1134,bottom:1134,left:1134,right:1134}}},footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({font:F,size:17,color:'666666',children:[PageNumber.CURRENT]})]})]})},children:C}]})}

function hund(t,sub,cats,extra){const C=[new Paragraph({spacing:{after:120},children:[B(t,{size:40,color:G})]}),P(T(sub,{size:20,color:'555555'})),...extra.map(x=>P(x)),
...cats.flatMap(([c,l],q)=>[H(c),tab([600,3500,5538],null,l.map((a,i)=>[String(q*10+i+1),{many:[new Paragraph({spacing:{line:250},children:[a.u?lk(a.n,U+a.u):B(a.n,{size:20})]})]},a.h]))]),
H('맞춤으로 바꿔 드리는 것'),L('우리 기관의 이름과 마크, 서식, 규정에 있는 숫자'),L('담당 부서 전화와 자주 쓰는 문장'),L('여러 앱을 한 부서의 첫 화면으로 묶기'),L('목록에 없는 일도 만들 수 있습니다. 지금 하는 순서를 30분만 보여 주시면 됩니다'),
H('맡지 않는 것'),L(X.line[0]),L(X.line[1]),
H('문의'),P('지팍스(GIPAX) 대표 조광진, 사업자등록번호 882-01-04477. 전화 02-783-3114, news@dailypress.co.kr')];
return C}
function wrap(title,C){return new Document({creator:'지팍스',title,styles:{default:{document:{run:{font:F,size:22}},heading1:{run:{font:F,size:27,bold:true,color:G},paragraph:{spacing:{before:280,after:100},keepNext:true}},heading2:{run:{font:F,size:22,bold:true},paragraph:{spacing:{before:220,after:80},keepNext:true}}}},numbering:{config:[{reference:'b',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:360,hanging:260}}}}]}]},sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1134,bottom:1134,left:1134,right:1134}}},footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({font:F,size:17,color:'666666',children:[PageNumber.CURRENT]})]})]})},children:C}]})}
(async()=>{const O=__dirname+'/../../custom/files/';for(const w of X.who){const f=w[1].replace(/ /g,'_');fs.writeFileSync(O+'맞춤앱_제안서_'+f+'.docx',await Packer.toBuffer(build(w)));
fs.writeFileSync(O+'맞춤앱_100가지_설명자료_'+f+'.docx',await Packer.toBuffer(wrap(w[1]+' 맞춤 앱 100가지',hund(w[1]+' 맞춤 앱 100가지','지팍스(GIPAX). 2026년 12월 28일.',KD[w[0]].cats,['이름을 누르면 지금 만들어 둔 앱이 열립니다. 마음에 드는 것을 고르시면 우리 기관의 양식과 규정에 맞춰 바꿔 드립니다.',...(w[0]=='s'?['대학 행정을 기준으로 골랐습니다. 초·중·고등학교는 행정실과 교무실 일을 들은 뒤 목록을 다시 짜 드립니다.']:[])]))))}
const HN=JSON.parse(fs.readFileSync(__dirname+'/../laborapp/hundred.json')),m=new Map();HN.forEach(a=>m.set(a.c,[...(m.get(a.c)||[]),a]));const n=HN.filter(a=>a.u).length;
fs.writeFileSync('/home/claude/work/labor/한국공인노무사회_맞춤앱_100가지_설명자료.docx',await Packer.toBuffer(wrap('공인노무사 맞춤 앱 100가지',hund('공인노무사 맞춤 앱 100가지','한국공인노무사회 귀중. 지팍스(GIPAX). 2026년 12월 28일.',[...m],[`밑줄이 있는 ${n}가지는 지금 열립니다. 나머지 ${100-n}가지는 아직 만들지 않았습니다. 고르시면 노무사회나 회원 사무소의 양식에 맞춰 만듭니다.`]))))})();
