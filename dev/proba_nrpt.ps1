$ErrorActionPreference='Continue'
Stop-Service W3SVC -Force -ErrorAction SilentlyContinue
$srv=Start-Process python -ArgumentList 'dev/proba_filtr.py' -PassThru -RedirectStandardOutput srv.txt -RedirectStandardError srv.err; Start-Sleep 3; Get-Content srv.txt,srv.err
function Look($label,$extra=@()){
  foreach($b in 'C:\Program Files\Google\Chrome\Application\chrome.exe','C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'){
    $p="$env:RUNNER_TEMP\p$([guid]::NewGuid())"; $o="$p.txt"
    $x=Start-Process $b -ArgumentList (@('--headless=new','--disable-gpu','--no-first-run',"--user-data-dir=$p",'--virtual-time-budget=8000','--dump-dom')+$extra+@('http://example.com/')) -RedirectStandardOutput $o -RedirectStandardError "$p.err" -PassThru
    if(!$x.WaitForExit(40000)){$x.Kill()}
    Write-Host "$label | $(Split-Path $b -Leaf) -> '$([regex]::Match("$(Get-Content $o -Raw)",'<title>([^<]*)').Groups[1].Value)'" }
  $f='C:\Program Files\Mozilla Firefox\firefox.exe'
  if(Test-Path $f){ $p="$env:RUNNER_TEMP\f$([guid]::NewGuid())"; mkdir $p|Out-Null; 'user_pref("dom.security.https_first",false);' | Set-Content "$p\user.js"
    Clear-Content srv.err -ErrorAction SilentlyContinue
    $x=Start-Process $f -ArgumentList '--headless','--profile',$p,'--screenshot',"$p\a.png",'http://example.com/' -PassThru; if(!$x.WaitForExit(40000)){$x.Kill()}
    Write-Host "$label | firefox zrzut $((Get-Item "$p\a.png" -ErrorAction SilentlyContinue).Length) bajtow" } }
Look 'bez reguly'
Add-DnsClientNrptRule -Namespace '.' -NameServers '127.0.0.1' -Comment 'PakerSecurity'; Clear-DnsClientCache; Start-Sleep 2
Look 'regula'
Get-NetAdapter | ? Status -eq Up | Set-DnsClientServerAddress -ServerAddresses 8.8.8.8,8.8.4.4; Clear-DnsClientCache; Start-Sleep 2
Look 'regula, karta 8.8.8.8 (automatyczny szyfrowany DNS przegladarki)'
Get-DnsClientNrptRule | Remove-DnsClientNrptRule -Force; Clear-DnsClientCache; Start-Sleep 2
Look 'karta 8.8.8.8, bez reguly'
Stop-Process $srv.Id -ErrorAction SilentlyContinue
Write-Host '--- DNS4EU + Quad9'
Add-DnsClientNrptRule -Namespace '.' -NameServers '86.54.11.1','86.54.11.201','9.9.9.9' -Comment 'PakerSecurity'; Clear-DnsClientCache
foreach($n in 'test.joindns4.eu','isitblocked.org','allegro.pl'){ try{ "$n $((Resolve-DnsName $n -Type A -ErrorAction Stop).IPAddress -join ',')" }catch{ "$n $($_.Exception.Message)" } }
$bad=((Invoke-WebRequest https://hole.cert.pl/domains/v2/domains.txt -UseBasicParsing).Content -split "`n")|select -Last 15; foreach($n in $bad){ try{ "$n $((Resolve-DnsName $n -Type A -ErrorAction Stop).IPAddress -join ',')" }catch{ "$n $($_.Exception.Message)" } }
Get-ChildItem 'HKLM:\SYSTEM\CurrentControlSet\Services\Dnscache\Parameters\DnsPolicyConfig' | Get-ItemProperty | Out-String | Write-Host
runas.exe /? | Select -First 1; whoami /groups | Select-String 'Mandatory' | Out-String | Write-Host
exit 0
