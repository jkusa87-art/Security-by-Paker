"""Paker-authored, review-only starter rules; not a malware signature database."""
RULES = br'''
rule Paker_Suspicious_Combined_PowerShell_Options {
    meta:
        description = "Review combination of encoded command and hidden window"
    strings:
        $shell = "powershell" ascii wide nocase
        $encoded = "-encodedcommand" ascii wide nocase
        $hidden = "-windowstyle hidden" ascii wide nocase
    condition:
        all of them
}
rule Paker_Suspicious_Script_Download_Execution {
    meta:
        description = "Review script containing a download and dynamic execution"
    strings:
        $download = "DownloadString(" ascii wide nocase
        $expression = "Invoke-Expression" ascii wide nocase
        $network = "http" ascii wide nocase
    condition:
        all of them
}
'''
