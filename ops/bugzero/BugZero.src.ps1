# 버그 파멸 PC판 1.2 무료 — 윈도 10·11 문제 해결 도구 (지팍스 GIPAX · 고객센터 02-783-3114)
# 원칙: 바꾸기 전에 반드시 물어봄 / 문서·사진·인증서는 지우지 않음 / 한 일을 모두 기록 / 밖으로 아무것도 보내지 않음
param([string]$Run, [switch]$CheckOnly)
if ($ExecutionContext.SessionState.LanguageMode -ne 'FullLanguage') { Write-Host '회사 보안 정책 때문에 이 PC에서는 쓸 수 없습니다. 아무것도 바꾸지 않았습니다.'; Read-Host '엔터를 누르면 닫힙니다'; exit 3 }
$ErrorActionPreference = 'Continue'
try { [Console]::OutputEncoding = [Text.Encoding]::UTF8 } catch {}
$Desk = [Environment]::GetFolderPath('Desktop'); if (-not $Desk -or -not (Test-Path -LiteralPath $Desk)) { $Desk = [IO.Path]::GetTempPath() }
$Stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$Log = Join-Path $Desk "버그파멸_기록_$Stamp.txt"
function Note([string]$t) { try { Add-Content -LiteralPath $Log -Value ('{0:HH:mm:ss}  {1}' -f (Get-Date), $t) -Encoding UTF8 -ErrorAction Stop } catch {} }
function Say([string]$t, [string]$c = 'White') { Write-Host $t -ForegroundColor $c; Note $t }
function Ask([string]$q) { $a = Read-Host "$q (Y=예 / 그냥 엔터=아니오)"; $y = ("$a".Trim() -match '^(y|yes|예|네|ㅛ)$'); Note "질문: $q → $(if ($y) {'예'} else {'아니오'})"; return $y }
function Try-Do([string]$what, [scriptblock]$do) {
  try { $global:LASTEXITCODE = 0; & $do | Out-Host; if ($global:LASTEXITCODE -eq 3010) { Say "  ○ $what (다시 시작하면 끝납니다)" Green } elseif ($global:LASTEXITCODE) { Say "  △ $what — 끝났지만 확인이 필요합니다 (코드 $global:LASTEXITCODE)" Yellow } else { Say "  ○ $what" Green } }
  catch { Say "  × $what — $($_.Exception.Message)" Red }
}
function GB($b) { [math]::Round($b / 1GB, 1) }
function Has-Service([string]$n) { [bool](Get-Service $n -ErrorAction SilentlyContinue) }
function Restart-One([string]$n, [string]$label) { if (Has-Service $n) { try { Try-Do "$label 다시 켜기" { Restart-Service $n -Force -ErrorAction Stop } } finally { Start-Service $n -ErrorAction SilentlyContinue } } else { Say "  - $label 기능이 이 PC에 없습니다" DarkGray } }
function Is-Remote { $env:SESSIONNAME -like 'RDP*' }
function Need-Reboot { (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending') -or (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired') }

# 복원 지점: 정말 만들어졌는지 확인하고, 안 됐으면 계속할지 다시 묻는다
$script:PointOk = $false
function Point {
  if ($script:PointOk) { return $true }
  if (-not (Ask '되돌릴 수 있게 복원 지점을 먼저 만들까요? 권합니다(시스템 보호가 꺼져 있으면 켭니다)')) { return $true }
  $old = @(Get-ComputerRestorePoint -ErrorAction SilentlyContinue | Sort-Object SequenceNumber)
  $oldNo = if ($old.Count) { $old[-1].SequenceNumber } else { 0 }
  try { Enable-ComputerRestore -Drive "$env:SystemDrive\" -ErrorAction Stop; Checkpoint-Computer -Description '버그 파멸 실행 전' -RestorePointType MODIFY_SETTINGS -ErrorAction Stop -WarningAction SilentlyContinue } catch { Note "복원 지점 오류: $($_.Exception.Message)" }
  $new = @(Get-ComputerRestorePoint -ErrorAction SilentlyContinue | Sort-Object SequenceNumber)
  if ($new.Count -and $new[-1].SequenceNumber -gt $oldNo) { Say '  ○ 복원 지점을 만들었습니다' Green; $script:PointOk = $true; return $true }
  if ($new.Count) { try { $t = [Management.ManagementDateTimeConverter]::ToDateTime($new[-1].CreationTime); if (((Get-Date) - $t).TotalHours -lt 24) { Say "  ○ 오늘 만든 복원 지점이 이미 있습니다 ($($t.ToString('MM-dd HH:mm')))" Green; $script:PointOk = $true; return $true } } catch {} }
  Say '  × 복원 지점을 만들지 못했습니다' Red
  return (Ask '복원 지점 없이 계속할까요? 걱정되면 그냥 엔터를 누르세요')
}

function Web-State {
  $dns = $false; $tcp = $false
  foreach ($h in 'www.naver.com', 'www.microsoft.com') {
    try { [void][Net.Dns]::GetHostAddresses($h); $dns = $true } catch { continue }
    $c = New-Object Net.Sockets.TcpClient
    try { $w = $c.BeginConnect($h, 443, $null, $null); if ($w.AsyncWaitHandle.WaitOne(4000) -and $c.Connected) { $tcp = $true } } catch {} finally { $c.Close() }
    if ($tcp) { break }
  }
  if ($tcp) { 'ok' } elseif ($dns) { 'half' } else { 'no' }
}
function Diag {
  Say "`n[1] PC 상태 보기 — 읽기만 하고 아무것도 바꾸지 않습니다" Cyan
  $os = Get-CimInstance Win32_OperatingSystem; $up = (Get-Date) - $os.LastBootUpTime
  Say "  윈도: $($os.Caption) $($os.Version) / 켜 둔 시간: $([int]$up.TotalHours)시간"
  if ($up.TotalDays -gt 7) { Say '  → 일주일 넘게 켜 두었습니다. 다시 시작만 해도 풀리는 문제가 많습니다.' Yellow }
  $tot = $os.TotalVisibleMemorySize * 1KB; $free = $os.FreePhysicalMemory * 1KB; $use = [int](100 - $free * 100 / $tot)
  Say "  메모리: $(GB $tot)GB 중 $use% 사용"; if ($use -gt 85) { Say '  → 메모리가 부족합니다. 안 쓰는 프로그램과 브라우저 탭을 닫으세요.' Yellow }
  Get-CimInstance Win32_LogicalDisk -Filter 'DriveType=3' | ForEach-Object { if ($_.Size) { $p = [int]($_.FreeSpace * 100 / $_.Size); Say "  디스크 $($_.DeviceID) $(GB $_.Size)GB 중 $(GB $_.FreeSpace)GB 남음 ($p%)"; if ($p -lt 10) { Say '  → 남은 공간이 10%보다 적습니다. 느려짐과 업데이트 실패의 원인입니다.' Yellow } } }
  try { Get-PhysicalDisk -ErrorAction Stop | ForEach-Object { Say "  저장장치 $($_.FriendlyName): $(if ($_.HealthStatus -eq 'Healthy') {'정상'} else {$_.HealthStatus})"; if ($_.HealthStatus -in 'Warning', 'Unhealthy') { Say '  → 저장장치가 고장 나는 중일 수 있습니다. 중요한 파일을 지금 다른 곳에 복사하세요.' Red } } } catch {}
  if (Need-Reboot) { Say '  → 업데이트 뒤 다시 시작이 필요한 상태입니다.' Yellow }
  switch (Web-State) { 'ok' { Say '  인터넷: 정상' } 'half' { Say '  인터넷: 자동으로 확인하지 못했습니다. 사이트가 잘 열리면 그대로 두세요.' Yellow } 'no' { Say '  → 인터넷 연결이 안 됩니다. 공유기 전원을 30초 껐다 켜 보고, 그래도 안 되면 3번을 고르세요.' Yellow } }
  try { $d = Get-MpComputerStatus -ErrorAction Stop; Say "  백신(디펜더): 실시간 감시 $(if ($d.RealTimeProtectionEnabled) {'켜짐'} else {'꺼짐(다른 백신을 쓰면 정상)'}), 검사 자료 $($d.AntivirusSignatureAge)일 전" } catch { Say '  백신(디펜더): 확인할 수 없음(다른 백신을 쓰는 PC일 수 있음)' }
  Say '  메모리를 많이 쓰는 프로그램:'; Get-Process | Group-Object ProcessName | ForEach-Object { [pscustomobject]@{ N = $_.Name; M = ($_.Group | Measure-Object WorkingSet64 -Sum).Sum } } | Sort-Object M -Descending | Select-Object -First 5 | ForEach-Object { Say "    $($_.N)  $(GB $_.M)GB" }
}

# 임시 파일: 정해진 두 폴더만 보고, 연결 폴더는 따라가지 않으며, 문서·사진·압축·인증서 형식은 남긴다
$Keep = '.doc .docx .docm .xls .xlsx .xlsm .xlsb .csv .ppt .pptx .pptm .hwp .hwpx .hwt .pdf .txt .rtf .odt .ods .one .md .jpg .jpeg .png .gif .bmp .tif .tiff .heic .webp .raw .psd .ai .svg .dwg .dxf .mp3 .m4a .wav .mp4 .mov .avi .mkv .zip .7z .rar .alz .egg .iso .pst .ost .eml .msg .pfx .p12 .key .cer .der .pem .crt .db .sqlite .mdb .accdb .bak .asd .wbk .tax .ert'.Split(' ')
function Old-Temp {
  $cut = (Get-Date).AddDays(-7); $local = [Environment]::GetFolderPath('LocalApplicationData')
  $st = New-Object 'Collections.Generic.Stack[string]'
  foreach ($r in @($(if ($local) { Join-Path $local 'Temp' }), (Join-Path $env:SystemRoot 'Temp'))) { if ($r -and [IO.Directory]::Exists($r)) { $st.Push($r) } }
  while ($st.Count) {
    $d = New-Object IO.DirectoryInfo $st.Pop()
    if ($d.Attributes -band [IO.FileAttributes]::ReparsePoint) { continue }
    if ($PSScriptRoot -and ($d.FullName.TrimEnd('\') -eq $PSScriptRoot.TrimEnd('\'))) { continue }
    try { foreach ($x in $d.GetDirectories()) { $st.Push($x.FullName) }; foreach ($f in $d.GetFiles()) { if (-not ($f.Attributes -band [IO.FileAttributes]::ReparsePoint) -and $f.LastWriteTime -lt $cut -and $f.CreationTime -lt $cut -and $Keep -notcontains $f.Extension.ToLower()) { $f } } } catch {}
  }
}
function Slow {
  Say "`n[2] 느려졌을 때" Cyan
  $f = @(Old-Temp); $sum = [double]($f | Measure-Object Length -Sum).Sum
  Say "  일주일 지난 임시 파일 $($f.Count)개, $([math]::Round($sum / 1MB))MB (문서·사진·압축 파일·인증서 형식은 빼고 셈)"
  if ($f.Count -and (Ask '이 임시 파일을 지울까요?')) { $ok = 0; foreach ($x in $f) { try { $x.Delete(); $ok++ } catch {} }; Say "  ○ ${ok}개 지움 (쓰는 중인 파일은 건너뜀)" Green }
  Say '  켤 때 함께 켜지는 프로그램:'; Get-CimInstance Win32_StartupCommand | ForEach-Object { Say "    $($_.Name)" }
  if (Ask '작업 관리자를 열까요? [시작 앱]에서 이름을 아는 것 가운데 안 쓰는 것만 끄세요') { Try-Do '작업 관리자 열기' { Start-Process taskmgr } }
}

# 손으로 정한 주소나 DNS가 있으면 그 PC는 초기화하지 않는다
function Manual-Net {
  foreach ($i in @(Get-NetIPInterface -AddressFamily IPv4 -ErrorAction SilentlyContinue | Where-Object { $_.InterfaceAlias -notlike 'Loopback*' -and $_.ConnectionState -eq 'Connected' })) {
    $why = @(); if ("$($i.Dhcp)" -eq 'Disabled') { $why += '고정 주소' }
    $a = Get-NetAdapter -InterfaceIndex $i.InterfaceIndex -ErrorAction SilentlyContinue
    if ($a) { $k = Get-ItemProperty "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces\$($a.InterfaceGuid)" -ErrorAction SilentlyContinue; if ("$($k.NameServer)".Trim()) { $why += '직접 정한 DNS' } }
    if ($why.Count) { "$($i.InterfaceAlias): $($why -join ', ')" }
  }
}
function Net {
  Say "`n[3] 인터넷이 안 될 때" Cyan
  if ((Web-State) -eq 'ok') { Say '  지금 인터넷이 됩니다. 고칠 것이 없으면 그냥 엔터로 넘기세요.' Yellow }
  if (Ask '1단계: 사이트 주소 기억(DNS)을 비울까요? 끊기지 않습니다') { Try-Do '주소 기억 비우기' { ipconfig /flushdns | Out-Null } }
  $reg = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings'; $p = Get-ItemProperty $reg -ErrorAction SilentlyContinue
  if ($p.ProxyEnable -eq 1) { Say "  → 프록시가 켜져 있습니다: $($p.ProxyServer)" Yellow; if (Ask '회사나 보안 프로그램이 정한 설정이 아니라면 끌까요?') { Try-Do '프록시 끄기(설정 > 프록시에서 다시 켤 수 있음)' { Set-ItemProperty $reg ProxyEnable 0 -ErrorAction Stop } } }
  if (Is-Remote) { Say '  원격 접속 중이라 여기서 멈춥니다. 다음 단계는 연결이 끊길 수 있습니다.' Yellow; return }
  $man = @(Manual-Net)
  if ($man.Count) { Say '  손으로 정한 인터넷 설정이 있어 여기서 멈춥니다. 지우면 인터넷이 아예 안 될 수 있습니다.' Yellow; $man | ForEach-Object { Say "    $_" }; Say '  전산 담당자나 통신사에 이 화면을 보여 주세요.'; return }
  if (Ask '2단계: 인터넷 주소를 새로 받을까요? 몇 초 끊깁니다') { Try-Do '주소 새로 받기' { ipconfig /release | Out-Null; ipconfig /renew | Out-Null; $global:LASTEXITCODE = 0 }; Say "  지금 상태: $(if ((Web-State) -eq 'ok') {'인터넷 됩니다'} else {'아직 안 됩니다'})" }
  if ((Web-State) -eq 'ok') { return }
  if (Ask '3단계: 연결 설정을 처음 상태로 되돌릴까요? VPN과 일부 보안 프로그램은 다시 설정해야 할 수 있습니다') {
    if (-not (Point)) { Say '  바꾸지 않고 멈췄습니다.'; return }
    $bk = Join-Path $Desk "버그파멸_인터넷설정_백업_$Stamp.txt"
    try { @(ipconfig /all) + '' + @(netsh -c interface dump) | Set-Content -LiteralPath $bk -Encoding UTF8 -ErrorAction Stop; Say "  지금 설정을 바탕화면에 저장했습니다: $(Split-Path $bk -Leaf)" } catch { Say '  지금 설정을 저장하지 못해 멈춥니다.' Red; return }
    Try-Do '연결 설정 되돌리기' { netsh winsock reset | Out-Null; netsh int ip reset | Out-Null; $global:LASTEXITCODE = 0 }; Say '  → 열어 둔 문서를 저장하고 PC를 다시 시작하세요.' Yellow
  }
}
function Prn {
  Say "`n[4] 프린터가 멈췄을 때" Cyan; if (-not (Has-Service 'Spooler')) { Say '  - 인쇄 기능이 이 PC에 없습니다'; return }
  if (Ask '밀려 있는 인쇄 작업을 모두 지울까요? 다시 인쇄해야 합니다. 원본 문서는 그대로입니다') {
    try { Try-Do '인쇄 대기 비우기' { Stop-Service Spooler -Force -ErrorAction Stop; Remove-Item "$env:SystemRoot\System32\spool\PRINTERS\*" -Include *.SPL, *.SHD, *.TMP -Force -ErrorAction SilentlyContinue } }
    finally { Try-Do '인쇄 기능 켜기' { Start-Service Spooler -ErrorAction Stop } }
  }
}
function Snd { Say "`n[5] 소리가 안 날 때" Cyan; if (Ask '소리 기능을 껐다 켤까요? 재생 중인 소리가 잠깐 끊깁니다') { Restart-One 'AudioEndpointBuilder' '소리 장치'; Restart-One 'Audiosrv' '소리' }; Say '  그래도 안 나면 오른쪽 아래 스피커를 눌러 출력 장치(모니터·이어폰)를 바꿔 보세요.' }
function Upd {
  Say "`n[6] 윈도 업데이트가 안 될 때" Cyan
  if (Need-Reboot) { Say '  업데이트가 다시 시작을 기다리고 있습니다. PC를 다시 시작한 뒤 해 보세요. 지금은 바꾸지 않습니다.' Yellow; return }
  if (-not (Ask '업데이트 보관함을 새로 만들까요? 업데이트 기록 목록만 비고, 설치된 것과 내 파일은 그대로입니다')) { return }
  if (-not (Point)) { Say '  바꾸지 않고 멈췄습니다.'; return }
  $s = @('wuauserv', 'bits' | Where-Object { (Get-Service $_ -ErrorAction SilentlyContinue).Status -eq 'Running' }); $n = "SoftwareDistribution.old$Stamp"
  try {
    foreach ($x in 'wuauserv', 'bits') { Stop-Service $x -Force -ErrorAction SilentlyContinue }
    Try-Do '보관함 새로 만들기' { Rename-Item -LiteralPath "$env:SystemRoot\SoftwareDistribution" -NewName $n -ErrorAction Stop }
  } finally { foreach ($x in $s) { Start-Service $x -ErrorAction SilentlyContinue } }
  if (Test-Path -LiteralPath "$env:SystemRoot\$n") { Say "  옛 보관함은 $env:SystemRoot\$n 에 그대로 있습니다. 업데이트가 잘 되면 나중에 지워도 됩니다." } else { Say '  업데이트가 쓰는 중이라 바꾸지 못했습니다. 다시 시작한 뒤 한 번 더 해 보세요.' Yellow }
  Say '  [설정 > Windows 업데이트]에서 업데이트 확인을 누르세요.'
}
function Sys {
  Say "`n[7] 자꾸 꺼지거나 오류 창이 뜰 때 — 20~60분 걸립니다" Cyan
  $b = @(Get-CimInstance Win32_Battery -ErrorAction SilentlyContinue); if ($b.Count -and $b[0].BatteryStatus -eq 1) { Say '  충전기를 꽂고 다시 고르세요. 배터리로는 시작하지 않습니다.' Yellow; return }
  if (-not (Ask '윈도 파일을 검사하고 망가진 것을 고칠까요? 끝날 때까지 창을 닫거나 PC를 끄지 마세요')) { return }
  if (-not (Point)) { Say '  바꾸지 않고 멈췄습니다.'; return }
  Try-Do '윈도 원본 복구(DISM)' { DISM /Online /Cleanup-Image /RestoreHealth }
  Try-Do '윈도 파일 검사(SFC)' { sfc /scannow }
  Try-Do '디스크 검사(읽기만)' { chkdsk $env:SystemDrive /scan }
}
function Ico {
  Say "`n[8] 아이콘·작업 표시줄이 이상할 때" Cyan
  if (Ask '탐색기를 다시 켤까요? 화면이 잠깐 비고 폴더 창이 닫힙니다. 파일을 복사·이동하는 중이면 그냥 엔터를 누르세요') {
    try { Try-Do '탐색기 끄기' { Stop-Process -Name explorer -Force -ErrorAction SilentlyContinue }; Remove-Item "$([Environment]::GetFolderPath('LocalApplicationData'))\Microsoft\Windows\Explorer\iconcache*.db" -Force -ErrorAction SilentlyContinue }
    finally { for ($i = 0; $i -lt 10 -and -not (Get-Process explorer -ErrorAction SilentlyContinue); $i++) { Start-Sleep 1 }; if (-not (Get-Process explorer -ErrorAction SilentlyContinue)) { Start-Process "$env:SystemRoot\explorer.exe"; Start-Sleep 3 } }
    if (Get-Process explorer -ErrorAction SilentlyContinue) { Say '  ○ 탐색기를 다시 켰습니다' Green } else { Say '  × 화면이 비어 있으면 Ctrl+Shift+Esc를 누르고 [새 작업 실행]에 explorer 를 치세요' Red }
  }
}
function Clk { Say "`n[9] 시계가 틀릴 때(사이트가 안전하지 않다고 나올 때)" Cyan; Say "  지금 PC 시각: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') / 시간대: $((Get-TimeZone).DisplayName)"; if (Ask '인터넷 시각에 맞출까요?') { Try-Do '시간 기능 켜기' { Start-Service w32time -ErrorAction Stop }; Try-Do '시간 맞추기' { w32tm /resync /force | Out-Null }; Say "  맞춘 뒤 시각: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" } }
function Vir { Say "`n[10] 악성 프로그램이 의심될 때" Cyan; if (Ask '윈도 기본 백신으로 빠른 검사를 할까요? 5~15분. 위험한 파일은 백신이 격리합니다') { Try-Do '검사 자료 새로 받기' { Update-MpSignature -ErrorAction Stop }; Try-Do '빠른 검사' { Start-MpScan -ScanType QuickScan -ErrorAction Stop }; $h = @(Get-MpThreatDetection -ErrorAction SilentlyContinue); Say "  지금까지 찾은 기록: $($h.Count)건. 자세한 내용은 [Windows 보안]에서 보세요." } }
function Ime {
  Say "`n[11] 한글 입력이 안 될 때" Cyan; Say '  먼저 오른쪽 [한/영] 키를 눌러 보세요.'
  if (Ask '한글 입력기를 껐다 켤까요?') { Try-Do '입력기 다시 켜기' { Stop-Process -Name ctfmon -Force -ErrorAction SilentlyContinue; Start-Sleep 1; $t = Get-ScheduledTask -TaskPath '\Microsoft\Windows\TextServicesFramework\' -TaskName 'MsCtfMonitor' -ErrorAction SilentlyContinue; if ($t -and $t.State -ne 'Disabled') { $t | Start-ScheduledTask -ErrorAction Stop } elseif (-not (Get-Process ctfmon -ErrorAction SilentlyContinue)) { Start-Process "$env:SystemRoot\System32\ctfmon.exe" -ErrorAction Stop } }; Say '  그래도 안 되면 PC를 다시 시작하세요.' }
}
function Blu { Say "`n[12] 블루투스가 안 잡힐 때" Cyan; if (Ask '블루투스를 껐다 켤까요? 무선 마우스·키보드가 잠깐 끊길 수 있습니다') { Restart-One 'bthserv' '블루투스' }; Say '  기기를 껐다 켜고, 목록에서 지운 뒤 다시 연결하세요.' }

$Menu = [ordered]@{ '1' = @('PC 상태 보기(바꾸지 않음)', 'Diag'); '2' = @('느려졌다', 'Slow'); '3' = @('인터넷이 안 된다', 'Net'); '4' = @('프린터가 멈췄다', 'Prn'); '5' = @('소리가 안 난다', 'Snd'); '6' = @('윈도 업데이트가 안 된다', 'Upd'); '7' = @('자꾸 꺼지거나 오류 창이 뜬다', 'Sys'); '8' = @('아이콘·작업 표시줄이 이상하다', 'Ico'); '9' = @('시계가 틀리다', 'Clk'); '10' = @('악성 프로그램이 의심된다', 'Vir'); '11' = @('한글 입력이 안 된다', 'Ime'); '12' = @('블루투스가 안 잡힌다', 'Blu') }
function Go([string]$c) { try { & $Menu[$c][1] } catch { Say "  × 멈췄습니다: $($_.Exception.Message)" Red } }
if ([Environment]::OSVersion.Version.Major -lt 10) { Say '윈도 10과 11에서만 쓸 수 있습니다. 아무것도 바꾸지 않았습니다.' Yellow; Read-Host '엔터를 누르면 닫힙니다' | Out-Null; exit 2 }
if ($CheckOnly) { Say '버그 파멸 점검만 1.2 — 관리자 권한 없이 상태만 읽습니다. 아무것도 바꾸지 않습니다.' Cyan; Go '1'; Say "`n끝났습니다. 바탕화면에 기록이 있습니다: $(Split-Path $Log -Leaf)" Cyan; Read-Host '엔터를 누르면 창이 닫힙니다' | Out-Null; exit 0 }
$adm = (New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $adm) { Say '관리자 허용이 필요합니다. BugZero_시작 파일로 다시 여세요. 아무것도 바꾸지 않았습니다.' Yellow; Read-Host '엔터를 누르면 닫힙니다' | Out-Null; exit 5 }
if ($Run) { if ($Menu.Contains($Run)) { Go $Run }; exit 0 }
Say '버그 파멸 PC판 1.2 무료 — 바꾸기 전에 반드시 물어봅니다. 그냥 엔터를 누르면 아무것도 바꾸지 않습니다.' Cyan
Say "기록 파일: $Log"
$who = @(Get-CimInstance Win32_Process -Filter "Name='explorer.exe'" -ErrorAction SilentlyContinue | ForEach-Object { (Invoke-CimMethod $_ GetOwner -ErrorAction SilentlyContinue).User } | Where-Object { $_ })
if ($who.Count -and $who -notcontains $env:USERNAME) { Say "주의: 지금 쓰는 계정($($who[0]))과 허용한 관리자 계정($env:USERNAME)이 다릅니다. 2·8번은 관리자 계정 쪽에만 적용됩니다." Yellow }
$blank = 0
while ($true) {
  Write-Host "`n무엇이 문제인가요? 번호를 누르고 엔터" -ForegroundColor White
  foreach ($k in $Menu.Keys) { Write-Host ("  {0,2}. {1}" -f $k, $Menu[$k][0]) }
  Write-Host '   0. 끝내기'
  $r = Read-Host '번호'; if ($null -eq $r) { break }; $c = $r.Trim(); if ($c -eq '0') { break }
  if ($c) { $blank = 0 } else { $blank++; if ($blank -ge 5) { Say '번호를 고르지 않아 끝냅니다.'; break } }
  if (-not $Menu.Contains($c)) { Write-Host '목록에 있는 번호를 넣어 주세요.' -ForegroundColor Yellow; continue }
  Go $c
}
Say '끝났습니다. 해결되지 않으면 바탕화면의 기록 파일을 고객센터로 보내 주세요. 02-783-3114'
Read-Host '엔터를 누르면 창이 닫힙니다' | Out-Null
