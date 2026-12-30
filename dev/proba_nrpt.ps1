$ErrorActionPreference='Continue'
$K='HKLM:\SYSTEM\CurrentControlSet\Services\Dnscache\Parameters\DnsPolicyConfig'
function Ask($n){ $o=try{ (Resolve-DnsName $n -Type A -QuickTimeout -ErrorAction Stop | ? IPAddress).IPAddress -join ',' }catch{ $_.Exception.Message }; Write-Host "   $n => $o" }
function Page($label,$u){
  foreach($b in 'C:\Program Files\Google\Chrome\Application\chrome.exe','C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'){
    $p="$env:RUNNER_TEMP\p$([guid]::NewGuid())"; $o="$p.txt"
    $x=Start-Process $b -ArgumentList '--headless=new','--disable-gpu','--no-first-run',"--user-data-dir=$p","--log-net-log=$p.json",'--virtual-time-budget=8000','--dump-dom',$u -RedirectStandardOutput $o -RedirectStandardError "$p.err" -PassThru
    if(!$x.WaitForExit(40000)){$x.Kill()}
    $ips=([regex]::Matches("$(Get-Content "$p.json" -Raw)",'(51\.158\.190\.254|51\.15\.111\.26)')|% Value|sort -Unique) -join ','
    Write-Host "   $label | $(Split-Path $b -Leaf) | adresy: $ips" } }
function Set-All($s){ Get-NetAdapter -Physical:$false | ? Status -eq Up | % { netsh interface ipv4 set dnsservers name="$($_.Name)" static $s primary validate=no | Out-Null } }
try{
  Write-Host '1 bez reguly'; Ask 'test.joindns4.eu'; Ask "$env:COMPUTERNAME.local"; Ask $env:COMPUTERNAME; Page 'bez' 'http://test.joindns4.eu/'
  Add-DnsClientNrptRule -Namespace '.' -NameServers '86.54.11.1','86.54.11.201','9.9.9.9' -Comment 'PakerSecurity' -DisplayName 'AI Security by Paker'; Clear-DnsClientCache
  Write-Host '2 regula'; Ask 'test.joindns4.eu'; Ask 'isitblocked.org'; Ask 'allegro.pl'; Ask "$env:COMPUTERNAME.local"; Ask $env:COMPUTERNAME; Page 'regula' 'http://test.joindns4.eu/'
  Get-ChildItem $K | % { Write-Host ($_ | Get-ItemProperty | Out-String) ; (Get-Acl $_.PSPath).Access | select IdentityReference,RegistryRights | Out-String | Write-Host }
  Write-Host '3 wyjatek przez polecenie'
  try{ Add-DnsClientNrptRule -Namespace 'test.joindns4.eu' -Comment 'PakerSecurity' -ErrorAction Stop; Write-Host '   przyjete bez serwera' }catch{ Write-Host "   blad: $($_.Exception.Message)" }
  Clear-DnsClientCache; Ask 'test.joindns4.eu'
  Write-Host '4 wyjatek przez rejestr'
  $g="$K\{0b1f6f2e-6a1c-4a55-9d53-50414b455201}"; New-Item $g -Force|Out-Null
  New-ItemProperty $g -Name Name -PropertyType MultiString -Value @('test.joindns4.eu') -Force|Out-Null
  New-ItemProperty $g -Name Version -PropertyType DWord -Value 2 -Force|Out-Null
  New-ItemProperty $g -Name ConfigOptions -PropertyType DWord -Value 8 -Force|Out-Null
  New-ItemProperty $g -Name GenericDNSServers -PropertyType String -Value '' -Force|Out-Null
  New-ItemProperty $g -Name Comment -PropertyType String -Value 'PakerSecurity' -Force|Out-Null
  Clear-DnsClientCache; Start-Sleep 2; Ask 'test.joindns4.eu'
  Get-DnsClientNrptPolicy | Out-String | Write-Host
  Remove-Item $g -Recurse -Force
  Write-Host '5 karta na 8.8.8.8 i regula'; Set-All '8.8.8.8'; Clear-DnsClientCache; Start-Sleep 2; Page 'regula+8.8.8.8' 'http://test.joindns4.eu/'
  Get-DnsClientNrptRule | ? Comment -eq 'PakerSecurity' | % { Remove-DnsClientNrptRule -Name $_.Name -Force }; Clear-DnsClientCache; Start-Sleep 2
  Write-Host '6 karta na 8.8.8.8 bez reguly'; Ask 'test.joindns4.eu'; Page 'bez+8.8.8.8' 'http://test.joindns4.eu/'
}catch{ Write-Host "WYJATEK $_" }finally{ Get-DnsClientNrptRule -ErrorAction SilentlyContinue | % { Remove-DnsClientNrptRule -Name $_.Name -Force -ErrorAction SilentlyContinue }; Write-Host "zostalo regul: $(@(Get-DnsClientNrptRule).Count)" }
exit 0
