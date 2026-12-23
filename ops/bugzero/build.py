#!/usr/bin/env python3
"""무료 내려받기 묶음 2개를 만듦: bugzero/BugZero_free.zip (버그 파멸), bugcatch/BugCatch_free.zip (버그 퇴치 프로그램).
BugZero.src.ps1, bugzero/data.js, pay/bugcatch-offline.html 가운데 하나라도 바뀌면 다시 실행. 같은 내용이면 늘 같은 파일이 나옴"""
import zipfile, os, re, json, hashlib, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
ps = b'\xef\xbb\xbf' + open(os.path.join(H, 'BugZero.src.ps1'), encoding='utf-8').read().replace('\n', '\r\n').encode()
head = '''@echo off
setlocal DisableDelayedExpansion
title BugZero
set "BZ=%~dp0BugZero.ps1"
if not exist "%BZ%" (echo 압축을 먼저 풀어 주세요. 압축 파일 안에서는 실행되지 않습니다. & pause & exit /b 1)
powershell -NoProfile -Command "if ((Get-ExecutionPolicy -Scope MachinePolicy),(Get-ExecutionPolicy -Scope UserPolicy) -match 'Restricted|AllSigned') {exit 9}"
if errorlevel 9 (echo 회사 보안 정책 때문에 이 PC에서는 쓸 수 없습니다. 전산 담당자에게 물어보세요. & pause & exit /b 9)
'''
go = head + '''fltmc >nul 2>&1
if not errorlevel 1 goto run
powershell -NoProfile -Command "try { Start-Process powershell.exe -Verb RunAs -ArgumentList ('-NoProfile -ExecutionPolicy Bypass -File \\"' + $env:BZ + '\\"') -ErrorAction Stop } catch { exit 7 }"
if errorlevel 7 (echo 허용을 누르지 않아 열지 않았습니다. 아무것도 바꾸지 않았습니다. & pause)
exit /b
:run
powershell -NoProfile -ExecutionPolicy Bypass -File "%BZ%"
exit /b
'''
chk = head + '''powershell -NoProfile -ExecutionPolicy Bypass -File "%BZ%" -CheckOnly
exit /b
'''
cmd = lambda t: t.replace('\n', '\r\n').encode('cp949')
txt = lambda t: ('\ufeff' + t.strip() + '\n').replace('\n', '\r\n').encode()
# 증상 40가지 안내서: 인터넷 없이 열리는 한 파일
guide = '''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PC·휴대폰 해결 안내서</title><style>body{margin:0;background:#fff;color:#1B2430;font:17px/1.7 "Noto Sans KR","Malgun Gothic",sans-serif;word-break:keep-all;overflow-wrap:anywhere}main{max-width:820px;margin:auto;padding:24px 16px 60px}h1{font:900 32px/1.3 "Noto Serif KR",Batang,serif;margin:0 0 8px}input{width:100%;box-sizing:border-box;font:inherit;min-height:52px;border:3px solid #1B2430;border-radius:6px;padding:0 14px;margin:12px 0}details{border-bottom:1px solid #C6D0D9;padding:12px 0}summary{font-weight:700;cursor:pointer}small{color:#4A5767}</style></head><body><main><h1>PC·휴대폰 해결 안내서</h1><p>위에서부터 하나씩 해 보고, 풀리면 거기서 멈추세요. 인터넷 없이 열립니다.</p><input id="q" type="search" aria-label="증상 찾기" placeholder="예: 느림, 프린터, 배터리"><div id="o"></div><p><small>버그 파멸 · 지팍스(GIPAX) · 02-783-3114 · www.gipax.kr/bugzero</small></p></main><script>''' + rd('bugzero/data.js').replace('</script', '<\\/script') + '''
var q=document.getElementById('q'),o=document.getElementById('o');function E(s){return s.replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
function d(){var t=q.value.trim(),r=BZ.filter(function(b){return !t||(b[1]+b[2]).indexOf(t)>=0});o.innerHTML=r.map(function(b){return '<details'+(t&&r.length<3?' open':'')+'><summary>'+E(b[1])+' <small>'+(b[0]=='pc'?'PC':'휴대폰')+'</small></summary><ol>'+b[3].map(function(s){return '<li>'+E(s)+'</li>'}).join('')+'</ol>'+(b[4]?'<p><small>PC 프로그램에서는 '+b[4]+'번입니다.</small></p>':'')+'</details>'}).join('')||'<p>맞는 증상이 없습니다. 짧은 말로 찾아 보세요.</p>'}q.oninput=d;d()</script></body></html>'''
r1 = '''버그 파멸 1.2 무료

[처음 쓰는 순서]
1. 받은 압축 파일을 바탕화면에 풉니다. 압축을 풀지 않으면 실행되지 않습니다.
2. 먼저 BugZero_점검만.cmd 를 두 번 누르세요. 상태만 읽고 아무것도 바꾸지 않습니다.
3. 고칠 것이 있을 때만 BugZero_시작.cmd 를 두 번 누릅니다. 허용할지 묻는 창이 나오면 [예]를 누릅니다.
4. 말썽인 번호를 누르고 엔터를 칩니다. 바꾸기 전에 반드시 물어보며, 그냥 엔터를 치면 바꾸지 않습니다.
5. 작업하던 문서는 먼저 저장하고 닫으세요. 노트북은 전원을 꽂으세요.

[휴대폰·PC 안내서]
PC_휴대폰_해결안내서.html 을 두 번 누르면 인터넷 없이 열립니다.

[꼭 알아 두세요]
- 윈도 11에서 시험했습니다. 윈도 10에서는 점검만 파일부터 써 보세요.
- 문서와 사진은 건드리지 않습니다. 그래도 중요한 파일은 평소에 따로 복사해 두세요.
- 회사가 관리하는 PC는 전산 담당자에게 먼저 물어보세요.
- 손으로 정한 인터넷 주소가 있거나 원격 접속 중이면 인터넷 초기화를 스스로 멈춥니다.
- 부품 고장, 지워진 파일 복구, 해킹 피해는 이 프로그램으로 해결되지 않습니다.
- 돈이 빠져나갔거나 의심되면 바로 은행과 112, 118 에 연락하세요.

값은 받지 않습니다. PC 1대에서 쓰세요. 한 사업장에서 여러 대에 쓰려면 사무실용을 이용해 주세요. 다시 파는 것은 허락하지 않습니다.
최신판 https://www.gipax.kr/bugzero/
지팍스(GIPAX) · 고객센터 02-783-3114
'''
r2 = '''버그 퇴치 프로그램 무료

1. 압축을 풉니다.
2. 버그퇴치프로그램_점검기.html 을 두 번 누르면 인터넷 없이 열립니다.
3. 내 홈페이지 파일(html)을 끌어다 놓으면 30가지 오류를 찾고 고치는 법을 알려 드립니다.

홈페이지 파일이 없으면 홈페이지를 열고 Ctrl+S 를 눌러 ‘웹페이지, HTML만’으로 저장하세요.
넣은 파일은 이 컴퓨터 밖으로 나가지 않습니다.
열어 둔 화면까지 보는 33가지 점검은 https://www.gipax.kr/bugcatch/ 에 있습니다.

지팍스(GIPAX) · 고객센터 02-783-3114
'''
off = rd('pay/bugcatch-offline.html').encode()
def pack(path, items):
    with zipfile.ZipFile(os.path.join(R, path), 'w', zipfile.ZIP_DEFLATED) as z:
        for n, b in items:
            i = zipfile.ZipInfo(n, (2026, 12, 23, 9, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16; z.writestr(i, b)
    b = open(os.path.join(R, path), 'rb').read(); assert zipfile.ZipFile(os.path.join(R, path)).testzip() is None; return {'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}
m = {'bugzero/BugZero_free.zip': pack('bugzero/BugZero_free.zip', [('먼저읽어주세요.txt', txt(r1)), ('BugZero_점검만.cmd', cmd(chk)), ('BugZero_시작.cmd', cmd(go)), ('BugZero.ps1', ps), ('PC_휴대폰_해결안내서.html', guide.encode())]),
     'bugcatch/BugCatch_free.zip': pack('bugcatch/BugCatch_free.zip', [('먼저읽어주세요.txt', txt(r2)), ('버그퇴치프로그램_점검기.html', off)])}
json.dump(m, open(os.path.join(H, 'free.json'), 'w'), indent=1); print(m)
