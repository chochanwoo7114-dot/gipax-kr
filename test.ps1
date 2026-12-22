param([string]$Part)
$ErrorActionPreference = 'Continue'; [Console]::OutputEncoding = [Text.Encoding]::UTF8
$script:bad = 0
function T([string]$n, [bool]$ok, [string]$x = '') { if ($ok) { Write-Host "PASS  $n  $x" } else { $script:bad++; Write-Host "FAIL  $n  $x" } }
$dir = "C:\시험 폴더 (1) & it's"
if (-not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory $dir | Out-Null; Add-Type -A System.IO.Compression.FileSystem; [IO.Compression.ZipFile]::ExtractToDirectory('C:\bz\p.zip', $dir) }
$cmdRun = Get-ChildItem -LiteralPath $dir -Filter '*시작.cmd'; $cmdChk = Get-ChildItem -LiteralPath $dir -Filter '*점검만.cmd'
$ps = Join-Path $dir 'BugZero.ps1'; $desk = [Environment]::GetFolderPath('Desktop'); $tmp = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'Temp'
function Run([string]$file, [string[]]$ans, [int]$min = 5, [string]$extra = '') {
  $i = "C:\bz\in.txt"; $o = "C:\bz\out.txt"; [IO.File]::WriteAllText($i, (($ans -join "`r`n") + "`r`n"))
  $b = "C:\bz\go.cmd"; $line = if ($file -like '*.cmd') { "call `"$file`" $extra" } else { "powershell -NoProfile -ExecutionPolicy Bypass -File `"$file`" $extra" }
  [IO.File]::WriteAllText($b, "@echo off`r`nchcp 65001 >nul`r`n$line <C:\bz\in.txt >C:\bz\out.txt 2>&1`r`n", (New-Object Text.UTF8Encoding $false))
  $p = Start-Process cmd.exe "/c $b" -PassThru -NoNewWindow; $null = $p.Handle; if (-not $p.WaitForExit($min * 60000)) { taskkill /t /f /pid $p.Id | Out-Null; return '시간초과' }
  return [IO.File]::ReadAllText($o, [Text.Encoding]::UTF8)
}
function Menu([string[]]$a, [int]$min = 5) { Run $cmdRun.FullName ($a + '0' + '') $min }
function Snap {
  $s = @{}; Get-Service -EA 0 | Where-Object { $_.Name -in 'Spooler', 'Audiosrv', 'AudioEndpointBuilder', 'wuauserv', 'bits', 'bthserv', 'w32time' } | ForEach-Object { $s["시작유형 $($_.Name)"] = "$($_.StartType)" }
  foreach ($k in 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings', 'HKLM:\SYSTEM\CurrentControlSet\Services\WinSock2\Parameters') { $s[$k] = (Get-ItemProperty $k | Select-Object * -Exclude PS* | Out-String).Trim() }
  Get-ChildItem 'HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces' | ForEach-Object { $q = $_; $s[$_.Name] = (@('EnableDHCP', 'NameServer', 'IPAddress', 'DefaultGateway') | ForEach-Object { "$_=$($q.GetValue($_) -join ',')" }) -join ';' }
  $s['Prefetch 탐색기'] = (Get-Process explorer -EA 0 | ForEach-Object Id) -join ','; $s['ctfmon'] = (Get-Process ctfmon -EA 0 | ForEach-Object Id) -join ','
  $s['SD'] = "$((Get-Item C:\Windows\SoftwareDistribution).CreationTime.Ticks) $(@(Get-ChildItem C:\Windows -Filter 'SoftwareDistribution*').Count)"; $s['복원'] = "$(@(Get-ComputerRestorePoint -EA 0).Count)"
  Get-ChildItem C:\bzdocs, "$tmp\bz" -File -Recurse -EA 0 | ForEach-Object { $s[$_.FullName] = (Get-FileHash -LiteralPath $_.FullName -EA 0).Hash }
  $s
}
function Same($a, $b, [string]$n) { $d = @(@($a.Keys) + @($b.Keys) | Select-Object -Unique | Where-Object { "$($a[$_])" -ne "$($b[$_])" }); T $n ($d.Count -eq 0) ($d -join ' | ') }
function Aged([string]$p, [int]$days) { Set-Content -LiteralPath $p 'x'; $i = Get-Item -LiteralPath $p; $i.CreationTime = $i.LastWriteTime = (Get-Date).AddDays(-$days) }
function Clear-Log { Get-ChildItem $desk -Filter '버그파멸*' -EA 0 | Remove-Item -Force }
Write-Host "== $((Get-CimInstance Win32_OperatingSystem).Caption) / PowerShell $($PSVersionTable.PSVersion) / $Part"

if ($Part -eq 'A') {
  $e = $null; $t = $null; [void][Management.Automation.Language.Parser]::ParseFile($ps, [ref]$t, [ref]$e); T '문법 오류 없음' ($e.Count -eq 0) "$e"
  New-Item -ItemType Directory C:\bzdocs, "$tmp\bz\sub" -Force | Out-Null
  'doc.docx', 'old.tmp' | ForEach-Object { Aged "C:\bzdocs\$_" 40 }
  'old.tmp', 'signPri.key', 'a.hwp', 'b.jpg', 'sub\old.log', 'locked.tmp' | ForEach-Object { Aged "$tmp\bz\$_" 40 }; Aged "$tmp\bz\new.tmp" 1
  cmd /c mklink /J "$tmp\bz\link" C:\bzdocs | Out-Null; Clear-Log
  $s0 = Snap; $o = Run $cmdChk.FullName @(''); Write-Host $o; Same $s0 (Snap) '점검만: 아무것도 바뀌지 않음'; T '점검만: 끝까지 실행' ($o -match '끝났습니다'); T '점검만: 오류 글 없음' ($o -notmatch 'CategoryInfo|Exception|× ')
  T '기록 파일 생김' (@(Get-ChildItem $desk -Filter '버그파멸_기록*').Count -ge 1)
  # 모든 질문에 그냥 엔터
  $s0 = Snap; $all = @(); foreach ($n in 1..12) { $all += "$n"; }
  $one = foreach ($n in 1..12) { $r = Run $ps @('', '', '', '', '') 5 "-Run $n"; Write-Host $r; $r }
  Same $s0 (Snap) '12개 모두 엔터만: 아무것도 바뀌지 않음'; T '12개 모두 엔터만: 오류 글 없음' ("$one" -notmatch 'CategoryInfo|FullyQualified|× ')
  $o = Run $cmdRun.FullName @('99', 'abc', '1', '0', ''); T '메뉴: 잘못된 번호를 견디고 끝남' ($o -match '목록에 있는 번호' -and $o -match '\[1\] PC 상태' -and $o -match '끝났습니다'); if ($o -notmatch '끝났습니다') { Write-Host $o }
  $o = Run $cmdRun.FullName @('') 2; T '입력이 끊겨도 무한 반복 없음' ($o -ne '시간초과')
  # 일반 사용자
  $pw = 'Bz!' + [guid]::NewGuid().ToString('N').Substring(0, 10); net user bzuser $pw /add | Out-Null
  $c = New-Object PSCredential('bzuser', (ConvertTo-SecureString $pw -AsPlainText -Force)); icacls $dir /grant 'bzuser:(OI)(CI)RX' | Out-Null; New-Item -ItemType Directory C:\bzu -Force | Out-Null; icacls C:\bzu /grant 'bzuser:(OI)(CI)F' | Out-Null; [IO.File]::WriteAllText('C:\bzu\i.txt', "`r`n`r`n")
  foreach ($m in @(@('-CheckOnly', '끝났습니다', '일반 사용자: 점검만 됨'), @('', '관리자 허용이 필요합니다', '일반 사용자: 바꾸는 쪽은 막힘'))) {
    try { $al = "-NoProfile -ExecutionPolicy Bypass -File `"$ps`" $($m[0])"; $p = Start-Process powershell.exe $al -Credential $c -LoadUserProfile -WorkingDirectory C:\bzu -RedirectStandardInput C:\bzu\i.txt -RedirectStandardOutput C:\bzu\o.txt -RedirectStandardError C:\bzu\e.txt -PassThru; $null = $p.Handle; [void]$p.WaitForExit(180000); $o = [IO.File]::ReadAllText('C:\bzu\o.txt', [Text.Encoding]::UTF8); T $m[2] ($o -match $m[1]) ; if ($o -notmatch $m[1]) { Write-Host $o (Get-Content C:\bzu\e.txt) } } catch { T $m[2] $false "$_" }
  }
  net user bzuser /delete | Out-Null
  # 임시 파일 지우기
  $lk = [IO.File]::Open("$tmp\bz\locked.tmp", 'Open', 'Read', 'None'); $keepT = $env:TEMP; $env:TEMP = 'C:\bzdocs'; $env:TMP = 'C:\bzdocs'
  $o = Menu @('2', 'y', ''); $env:TEMP = $keepT; $env:TMP = $keepT; $lk.Close(); Write-Host $o
  T '2번: 오래된 임시 파일 지움' (-not (Test-Path "$tmp\bz\old.tmp") -and -not (Test-Path "$tmp\bz\sub\old.log"))
  T '2번: 새 파일·인증서·한글·사진 남김' ((Test-Path "$tmp\bz\new.tmp") -and (Test-Path "$tmp\bz\signPri.key") -and (Test-Path "$tmp\bz\a.hwp") -and (Test-Path "$tmp\bz\b.jpg"))
  T '2번: 쓰는 중인 파일 남김' (Test-Path "$tmp\bz\locked.tmp"); T '2번: 연결 폴더·임시 폴더 설정이 문서 폴더여도 안전' ((Test-Path C:\bzdocs\old.tmp) -and (Test-Path C:\bzdocs\doc.docx))
}
if ($Part -eq 'B') {
  Enable-ComputerRestore -Drive 'C:\' -EA 0
  $ok = @{ '4' = @('y'); '5' = @('y'); '9' = @('y'); '11' = @('y'); '12' = @('y'); '8' = @('y') }
  foreach ($n in '4', '5', '9', '11', '12', '8') { $svc0 = Snap; $o = Menu (@($n) + $ok[$n]); Write-Host $o; T "${n}번: 실행, 멈춤 없음" ($o -match '끝났습니다' -and $o -notmatch '멈췄습니다:') (($o -split "`n" | Where-Object { $_ -match '^\s+[×△]' }) -join ' ') }
  foreach ($x in 'Spooler', 'Audiosrv', 'AudioEndpointBuilder') { $q = Get-Service $x -EA 0; if ($q -and $q.StartType -eq 'Automatic') { T "서비스 다시 켜짐: $x" ($q.Status -eq 'Running') "$($q.Status)" } }
  $had = @(Get-Process explorer -EA 0).Count; T '8번 뒤 탐색기 살아 있음' ($had -ge 1)
  $o = Menu @('6', 'y', 'y', 'y') 10; Write-Host $o; $old = @(Get-ChildItem C:\Windows -Filter 'SoftwareDistribution.old*').Count
  T '6번: 바꾸거나 이유를 말하고 멈춤' (($old -eq 1) -or $o -match '다시 시작을 기다리고|바꾸지 못했습니다|바꾸지 않고') "옛 보관함 $old"
  T '6번: 업데이트 서비스 시작 유형 그대로' ("$((Get-Service wuauserv).StartType)" -eq $svc0['시작유형 wuauserv'])
  $o = Menu @('10', 'y') 25; Write-Host $o; T '10번: 멈춤 없음' ($o -match '끝났습니다')
  $o = Menu @('7', 'y', 'y', 'y') 60; Write-Host $o; T '7번: 끝까지 실행' ($o -match '끝났습니다' -and $o -match '디스크 검사')
}
if ($Part -eq 'C') {
  $if = Get-NetRoute '0.0.0.0/0' | Sort-Object RouteMetric | Select-Object -First 1; $d = (Get-DnsClientServerAddress -InterfaceIndex $if.InterfaceIndex -AddressFamily IPv4).ServerAddresses
  Set-DnsClientServerAddress -InterfaceIndex $if.InterfaceIndex -ServerAddresses $d; $s0 = Snap
  $o = Menu @('3', 'y', 'y', 'y', 'y', 'y'); Write-Host $o; T '3번: 손으로 정한 DNS가 있으면 멈춤' ($o -match '손으로 정한 인터넷 설정'); Same $s0 (Snap) '3번: 손으로 정한 설정 그대로'
  Set-DnsClientServerAddress -InterfaceIndex $if.InterfaceIndex -ResetServerAddresses
  Get-NetIPInterface -AddressFamily IPv4 | Where-Object { $_.InterfaceIndex -ne $if.InterfaceIndex -and $_.Dhcp -eq 'Disabled' -and $_.InterfaceAlias -notlike 'Loopback*' } | ForEach-Object { Write-Host "고정 주소 장치 끔: $($_.InterfaceAlias)"; Disable-NetAdapter -Name $_.InterfaceAlias -Confirm:$false -EA 0 }
  Start-Sleep 5; Clear-Log; $r = New-NetFirewallRule -DisplayName bz -Direction Outbound -Program "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" -Protocol TCP -RemotePort 443 -Action Block
  $o = Menu @('3', 'y', 'y', 'y', 'y', 'y', 'y') 10; Remove-NetFirewallRule -DisplayName bz; Write-Host $o
  if ($o -match '손으로 정한') { Write-Host '건너뜀: 고정 주소 장치가 남아 있음' } else { T '3번: 끝까지 실행' ($o -match '끝났습니다' -and $o -notmatch '멈췄습니다:'); T '3번: 초기화 전 설정 저장' (@(Get-ChildItem $desk -Filter '버그파멸_인터넷설정_백업*' | Where-Object Length -gt 500).Count -eq 1); Start-Sleep 5; $w = $false; try { $w = (Invoke-WebRequest https://github.com -UseBasicParsing -TimeoutSec 40).StatusCode -eq 200 } catch {}; T '3번 뒤 인터넷 됨' $w }
}
Write-Host "결과: 실패 $script:bad"; if ($script:bad) { exit 1 }
