def sec100(c):
    n=nm(c);z=P100[c['i']];own=[p for p in z['own'] if p[6]!='폐'];ten,G,com=groups(c)
    it=lambda i: f'<li><a class="{K_(A[i])}" href="{url(i)}{"?c="+str(c["i"]) if A[i]["s"]!="in" and i not in X3 else ""}">{ic(A[i]["g"])}<span><b>{E(A[i]["n"])}</b>{E(A[i]["h"])}</span></a></li>'
    of=f'<h3 class="hd">먼저 쓸 공식 앱</h3><p>같은 일은 공식 앱이 먼저입니다. 앱 장터에서 이름으로 찾으세요.</p><ul class="chips off">'+''.join(f'<li><span>{E(p[2])}</span></li>' for p in own)+'</ul>' if own else ''
    sec=''.join(f'<h3 class="hd">{E("지금 있는 공공앱에 보태 쓰는 앱입니다." if y=="공공앱" else y)}</h3><ul class="ap">{"".join(it(x[0]) for x in l)}</ul>' for y,l in G.items())
    return f'<section class="tint" id="a100"><div class="w"><h2>{E(n)} 맞춤 앱 100</h2><p>위 열 가지에 아흔 가지를 더했습니다. 나이별 인구, 넓이, 바다와 농촌, 지금 있는 공공앱을 보고 골랐습니다. 초록은 주민용, 파랑은 부서용이고 모두 무료로 열립니다.</p>{of}{sec}'+(f'<h3 class="hd">어느 지역에나 필요한 앱 {len(com)}개입니다.</h3><ul class="ap">{"".join(it(x[0]) for x in com)}</ul>' if com else '')+'</div></section>'
