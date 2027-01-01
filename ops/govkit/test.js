const G=require('./data.js');let b=0;const ok=(a,m)=>{if(!a){b++;console.log('틀림',m)}};
for(const k in G.U)ok(G.U[k].length===4&&G.U[k].every(x=>x),'말 '+k);ok(G.P.length===10,'열 가지');
for(const p of G.P){ok(/^[A-Z]{3}$/.test(p.k)&&p.d>0,p.k);for(const a of [p.n,p.w,...p.f,...p.s])ok(a.length===4&&a.every(x=>x),p.k+' 말');ok(p.f.length===3&&p.s.length===3&&p.x.length===3,p.k+' 칸')}
console.log('틀림',b);process.exit(b?1:0)
