const fs=require('fs'),D=require('docx');const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,ShadingType,ExternalHyperlink,HeadingLevel,BorderStyle,Footer,PageNumber,LevelFormat,VerticalAlign,AlignmentType}=D;
const F='Malgun Gothic',G='123A5A',BL='0A4A9E',X=JSON.parse(fs.readFileSync(__dirname+'/d.json'));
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
function build(w){const a=X.case.filter(c=>c[5].includes(w[0])),z=X.case.filter(c=>!c[5].includes(w[0]));const C=[
new Paragraph({spacing:{after:140},children:[B('우리 기관에 맞는 앱을 만들어 드립니다',{size:42,color:G})]}),
P(T(`받는 곳: ${w[1]} 담당자님. 제안하는 곳: 지팍스(GIPAX). 2026년 12월 28일.`,{size:19,color:'555555'})),
P(['그동안 행정 절차에서 가장 불편하고 번거롭던 일을 ',B('지팍스가 앱으로 자동화해 드립니다'),'. '+w[2]]),
P([w[3]+' 한 화면을 먼저 만들어 보여 드리고, 써 보신 뒤 계약을 정하시면 됩니다.']),
H('도움을 받으면 누리는 장점 10가지'),good(),
H('행정 효율화와 사무 혁신 사례 20가지'),P('이름을 누르면 지금 만들어 둔 앱이 열립니다. 우리 기관의 양식과 규정에 맞게 바꿔 드립니다.',{keepNext:true}),
H2(`${w[1]}에 먼저 권하는 ${a.length}가지`),cs(a),H2(`다른 기관이 쓰는 ${z.length}가지`),cs(z),
H('만드는 순서',{pageBreakBefore:true}),...X.how.map(h=>L([B(h[0]+'. '),h[1]],'n')),
H('값'),P('맞춤 개발은 하는 일과 화면 수를 들은 뒤 견적으로 알려 드립니다. 이미 만들어 둔 앱의 값은 누리집에 적어 두었습니다.'),P([lk('기관 구매 안내와 결재 서류',U+'/buy/',0,22)]),
H('미리 알려 드리는 것'),...X.line.map(t=>L(t.replace('아래 사례는','이 제안서의 사례는'))),
H('문의'),P(['가장 번거로운 일 하나만 알려 주시면 영업일 하루 안에 답을 드립니다.']),P('지팍스(GIPAX) 대표 조광진, 사업자등록번호 882-01-04477. 전화 02-783-3114, news@dailypress.co.kr'),P([lk('gipax.kr/custom',U+'/custom/',0,22)])];
return new Document({creator:'지팍스',title:w[1]+' 맞춤 앱 제안서',styles:{default:{document:{run:{font:F,size:22}},heading1:{run:{font:F,size:29,bold:true,color:G},paragraph:{spacing:{before:300,after:110},keepNext:true}},heading2:{run:{font:F,size:22,bold:true},paragraph:{spacing:{before:220,after:80},keepNext:true}}}},numbering:{config:[{reference:'b',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:360,hanging:260}}}}]},{reference:'n',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1.',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:400,hanging:400}}}}]}]},
sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1134,bottom:1134,left:1134,right:1134}}},footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({font:F,size:17,color:'666666',children:[PageNumber.CURRENT]})]})]})},children:C}]})}
(async()=>{for(const w of X.who)fs.writeFileSync(__dirname+'/../../custom/files/맞춤앱_제안서_'+w[1].replace(/ /g,'_')+'.docx',await Packer.toBuffer(build(w)))})();