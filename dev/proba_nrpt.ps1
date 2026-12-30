$ErrorActionPreference='Continue'
function Try-All($label){
  Write-Host "=== $label"
  foreach($n in 'isitblocked.org','example.com'){ try{ $r=Resolve-DnsName $n -Type A -DnsOnly -ErrorAction Stop; Write-Host "Resolve $n -> $($r.IPAddress -join ',')" }catch{ Write-Host "Resolve $n -> $($_.Exception.Message)" } }
  python -c "import socket`nfor n in ('isitblocked.org','example.com'):`n  try: print('getaddrinfo',n,socket.getaddrinfo(n,80)[0][4])`n  except OSError as e: print('getaddrinfo',n,e)"
  $c='C:\Program Files\Google\Chrome\Application\chrome.exe'; $e='C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
  foreach($b in $c,$e){ foreach($n in 'isitblocked.org','example.com'){
    $p="$env:RUNNER_TEMP\p$([guid]::NewGuid())"; $o="$p.txt"
    $x=Start-Process $b -ArgumentList '--headless=new','--disable-gpu','--no-first-run',"--user-data-dir=$p",'--virtual-time-budget=8000','--dump-dom',"http://$n/" -RedirectStandardOutput $o -RedirectStandardError "$p.err" -PassThru
    if(!$x.WaitForExit(40000)){$x.Kill()}
    $t=Get-Content $o -Raw; $m=[regex]::Match("$t",'(DNS_PROBE[A-Z_]*|ERR_[A-Z_]+)').Value; $ti=[regex]::Match("$t",'<title>([^<]*)').Groups[1].Value
    Write-Host "$(Split-Path $b -Leaf) $n -> title='$ti' err='$m' len=$("$t".Length)" } }
}
Get-DnsClientServerAddress -AddressFamily IPv4 | Format-Table | Out-String | Write-Host
Try-All 'przed'
Add-DnsClientNrptRule -Namespace '.' -NameServers '9.9.9.9','149.112.112.112' -Comment 'PakerSecurity' -DisplayName 'Ochrona AI by Paker'
Clear-DnsClientCache
Get-DnsClientNrptRule | Format-List | Out-String | Write-Host
reg query 'HKLM\SYSTEM\CurrentControlSet\Services\Dnscache\Parameters\DnsPolicyConfig' /s
Try-All 'wlaczone'
Get-DnsClientNrptRule | ? Comment -eq 'PakerSecurity' | Remove-DnsClientNrptRule -Force
Clear-DnsClientCache
Try-All 'wylaczone'
Get-DnsClientNrptRule | Out-String | Write-Host
exit 0
