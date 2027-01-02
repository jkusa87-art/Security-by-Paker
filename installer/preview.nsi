; Unsigned, isolated per-user candidate only. Do not list as a stable update.
Unicode true
ManifestDPIAware true
!include "MUI2.nsh"
!include "x64.nsh"
!include "FileFunc.nsh"
!include "LogicLib.nsh"
!include "nsDialogs.nsh"
!define VERSION "0.25.5-beta.1"
!define GUARD "SYSTEM\CurrentControlSet\Services\Dnscache\Parameters\DnsPolicyConfig"
; The same two keys as in shared/site_guard.py.
!define GUARD_RULE "{7d0c5f1e-3b52-4f0e-9c61-50414b455201}"
!define GUARD_LOCAL "{7d0c5f1e-3b52-4f0e-9c61-50414b455202}"
!ifdef PAKER_RELEASE_CANDIDATE
  ; Production identity for isolated CI validation only. Output is UNSIGNED.
  !define KEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\PakerSecurity"
  !define GROUP "$SMPROGRAMS\PakerSoft\AI Security"
  !define CHANNEL_NAME "AI Security by Paker (Beta)"
  !define DISPLAY_SUFFIX " (Beta)"
  !define MARKER_FILE "paker-security-release.id"
  !define MARKER_VALUE "PAKER-SECURITY-NSIS-RELEASE-1"
  !define FILE_DESCRIPTION "AI Security by Paker beta release candidate setup"
  OutFile "..\release-candidate\AI-Security-by-Paker-0.25.5-beta.1-Windows-x64-UNSIGNED-release-candidate.exe"
  InstallDir "$LOCALAPPDATA\Programs\AI Security by Paker"
!else
  !define KEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\PakerSecurityPreviewNSIS"
  !define GROUP "$SMPROGRAMS\PakerSoft\AI Security Preview"
  !define CHANNEL_NAME "AI Security by Paker (Preview)"
  !define DISPLAY_SUFFIX " (Preview)"
  !define MARKER_FILE "paker-security-preview.id"
  !define MARKER_VALUE "PAKER-SECURITY-NSIS-PREVIEW-1"
  !define FILE_DESCRIPTION "AI Security by Paker unsigned test setup"
  OutFile "..\release-preview\AI-Security-by-Paker-0.25.5-beta.1-Windows-x64-UNSIGNED-test-setup.exe"
  InstallDir "$LOCALAPPDATA\Programs\AI Security by Paker NSIS Preview"
!endif
Name "$(T_FULL)${DISPLAY_SUFFIX}"
InstallDirRegKey HKCU "${KEY}" "InstallLocation"
!define KR_SOURCE "..\dist\AI-Security-by-Paker\kontrola\ParentalControl-Windows.exe"
RequestExecutionLevel user
SetCompressor /SOLID lzma
BrandingText "PakerSoft.com | ${VERSION}"
VIProductVersion "0.25.5.1"
VIAddVersionKey "ProductName" "${CHANNEL_NAME}"
VIAddVersionKey "CompanyName" "PakerSoft"
VIAddVersionKey "FileDescription" "${FILE_DESCRIPTION}"
VIAddVersionKey "LegalCopyright" "Copyright © 2026 PakerSoft (pakersoft.com) – GPL v3"
VIAddVersionKey "FileVersion" "${VERSION}"
VIAddVersionKey "ProductVersion" "${VERSION}"
!define MUI_ICON "..\shared\assets\security.ico"
!define MUI_UNICON "..\shared\assets\security.ico"
!define MUI_WELCOMEFINISHPAGE_BITMAP "art\welcome-1.bmp"
!define MUI_UNWELCOMEFINISHPAGE_BITMAP "art\welcome-1.bmp"
!define MUI_ABORTWARNING
!define MUI_WELCOMEPAGE_TITLE "$(T_FULL)"
!define MUI_WELCOMEPAGE_TEXT "$(T_WARNING)"
!define MUI_PAGE_CUSTOMFUNCTION_SHOW WelcomeAnimShow
!define MUI_PAGE_CUSTOMFUNCTION_LEAVE WelcomeAnimLeave
!insertmacro MUI_PAGE_WELCOME

; Animated program icon: the five approved frames, forth and back.
Var AnimIdx
Var AnimImg
Function WelcomeAnimShow
  InitPluginsDir
  File "/oname=$PLUGINSDIR\wa1.bmp" "art\welcome-1.bmp"
  File "/oname=$PLUGINSDIR\wa2.bmp" "art\welcome-2.bmp"
  File "/oname=$PLUGINSDIR\wa3.bmp" "art\welcome-3.bmp"
  File "/oname=$PLUGINSDIR\wa4.bmp" "art\welcome-4.bmp"
  File "/oname=$PLUGINSDIR\wa5.bmp" "art\welcome-5.bmp"
  StrCpy $AnimIdx 0
  StrCpy $AnimImg ""
  ${NSD_CreateTimer} WelcomeAnimTick 250
FunctionEnd
Function WelcomeAnimTick
  Push $0
  IntOp $AnimIdx $AnimIdx + 1
  ${If} $AnimIdx >= 8
    StrCpy $AnimIdx 0
  ${EndIf}
  IntOp $0 $AnimIdx + 1
  ${If} $AnimIdx > 4
    IntOp $0 9 - $AnimIdx
  ${EndIf}
  ${If} $AnimImg != ""
    ${NSD_FreeImage} $AnimImg
  ${EndIf}
  ${NSD_SetStretchedImage} $mui.WelcomePage.Image "$PLUGINSDIR\wa$0.bmp" $AnimImg
  Pop $0
FunctionEnd
Function WelcomeAnimLeave
  ${NSD_KillTimer} WelcomeAnimTick
FunctionEnd
Page custom LangPageShow LangPageLeave

; Two parts in one setup. The scanner is installed for this user without any
; consent; Parental Control is a system service with its own bundled setup.
!define KR_SETUP "ParentalControl-Windows.exe"
!define KR_KEY "Software\Microsoft\Windows\CurrentVersion\App Paths\ParentalControl.exe"
Var PartAI
Var PartKR
Var PartAIBox
Var PartKRBox
Var RunText
Page custom PartsShow PartsLeave
Function PartsShow
  !insertmacro MUI_HEADER_TEXT "$(T_PARTS)" "$(T_FULL)"
  nsDialogs::Create 1018
  Pop $0
  CreateFont $1 "$(^Font)" "10" "700"
  ${NSD_CreateCheckbox} 0 8u 100% 12u "$(T_PART_AI)"
  Pop $PartAIBox
  SendMessage $PartAIBox ${WM_SETFONT} $1 0
  ${NSD_SetState} $PartAIBox $PartAI
  ${NSD_CreateLabel} 12u 22u -12u 20u "$(T_PART_AI_SUB)"
  Pop $0
  ${NSD_CreateCheckbox} 0 52u 100% 12u "$(T_PART_KR)"
  Pop $PartKRBox
  SendMessage $PartKRBox ${WM_SETFONT} $1 0
  ${NSD_SetState} $PartKRBox $PartKR
  ${NSD_CreateLabel} 12u 66u -12u 40u "$(T_PART_KR_SUB)"
  Pop $0
  nsDialogs::Show
FunctionEnd
Function PartsLeave
  ${NSD_GetState} $PartAIBox $PartAI
  ${NSD_GetState} $PartKRBox $PartKR
  ${If} $PartAI != 1
  ${AndIf} $PartKR != 1
    MessageBox MB_ICONINFORMATION "$(T_PICK)"
    Abort
  ${EndIf}
FunctionEnd
Function DirectoryPre
  ${If} $PartAI != 1
    Abort
  ${EndIf}
FunctionEnd
Function FinishPre
  StrCpy $RunText "$(MUI_TEXT_FINISH_RUN)"
  ${If} $PartAI != 1
    StrCpy $RunText "$(T_SET_PIN)"
  ${EndIf}
FunctionEnd
Function FinishRun
  ${If} $PartAI == 1
    Exec '"$INSTDIR\AI-Security-by-Paker.exe"'
  ${Else}
    SetRegView 64
    ReadRegStr $0 HKLM "${KR_KEY}" ""
    SetRegView lastused
    ExecShell "runas" "$0" "/setup"
  ${EndIf}
FunctionEnd
!insertmacro MUI_PAGE_LICENSE "..\LICENSE.txt"
!define MUI_PAGE_CUSTOMFUNCTION_PRE DirectoryPre
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!define MUI_FINISHPAGE_RUN ""
!define MUI_FINISHPAGE_RUN_TEXT "$RunText"
!define MUI_FINISHPAGE_RUN_FUNCTION FinishRun
!define MUI_PAGE_CUSTOMFUNCTION_PRE FinishPre
; Interactive finish page defaults to launching the app; user can uncheck.
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

!define LP_FULL
!insertmacro MUI_LANGUAGE "English"
!insertmacro MUI_LANGUAGE "Polish"
!insertmacro MUI_LANGUAGE "German"
!insertmacro MUI_LANGUAGE "French"
!insertmacro MUI_LANGUAGE "Spanish"
!insertmacro MUI_LANGUAGE "Italian"
!insertmacro MUI_LANGUAGE "PortugueseBR"
!insertmacro MUI_LANGUAGE "Dutch"
!insertmacro MUI_LANGUAGE "Czech"
!insertmacro MUI_LANGUAGE "Slovak"
!insertmacro MUI_LANGUAGE "Ukrainian"
!insertmacro MUI_LANGUAGE "Russian"
!insertmacro MUI_LANGUAGE "Turkish"
!insertmacro MUI_LANGUAGE "SimpChinese"
!include "langpage.nsh"
!include "brand.nsh"

Function .onInit
  SetShellVarContext current
  ${IfNot} ${RunningX64}
    MessageBox MB_ICONSTOP "$(T_X64)"
    SetErrorLevel 1
    Abort
  ${EndIf}
  Call LangParse
  ; Silent: only the scanner, unless /KONTROLA (both) or /TYLKOKONTROLA is given.
  ; In the window the parental part is preselected where it is already installed.
  StrCpy $PartAI 1
  StrCpy $PartKR 0
  ${GetParameters} $R0
  ClearErrors
  ${GetOptions} $R0 "/KONTROLA" $R1
  ${IfNot} ${Errors}
    StrCpy $PartKR 1
  ${EndIf}
  ClearErrors
  ${GetOptions} $R0 "/TYLKOKONTROLA" $R1
  ${IfNot} ${Errors}
    StrCpy $PartAI 0
    StrCpy $PartKR 1
  ${EndIf}
  ${IfNot} ${Silent}
    SetRegView 64
    ReadRegStr $0 HKLM "${KR_KEY}" ""
    SetRegView lastused
    ${If} $0 != ""
      StrCpy $PartKR 1
    ${EndIf}
  ${EndIf}
  ClearErrors
FunctionEnd

; OPEN_EXISTING + exclusive write access, but no truncation or modification.
; A loaded DLL/PYD, read-only file or other inaccessible payload stops the
; upgrade before the first extraction. Do not terminate any user's processes.
Function CheckWritable
  retry_write_check:
    StrCpy $3 12
  try_write_check:
    IfFileExists "$0" 0 writable_done
    System::Call 'kernel32::CreateFileW(w r0, i 0x40000000, i 0, p 0, i 3, i 0x80, p 0) p .r1 ?e'
    Pop $4
    IntCmp $1 -1 blocked_write_check
    System::Call 'kernel32::CloseHandle(p r1)'
    Goto writable_done
  blocked_write_check:
    ; A process may still be shutting down, or a scanner may be briefly
    ; reading a file. Bounded automatic retries; never force termination.
    StrCmp $4 5 wait_write_check
    StrCmp $4 32 wait_write_check
    StrCmp $4 33 wait_write_check
    StrCmp $4 1224 wait_write_check show_blocked
  wait_write_check:
    IntCmp $3 0 show_blocked
    IntOp $3 $3 - 1
    Sleep 250
    Goto try_write_check
  show_blocked:
    DetailPrint "$0 (Win32: $4)"
    IfSilent blocked_abort
    MessageBox MB_ICONEXCLAMATION|MB_RETRYCANCEL "$(T_LOCKED)$\r$\n$\r$\n$0$\r$\nWin32: $4" IDRETRY retry_write_check
  blocked_abort:
    SetErrorLevel 3
    Abort
  writable_done:
FunctionEnd

Section "Application"
  StrCmp $PartAI 1 0 install_done
  SetShellVarContext current
  ; An existing nonempty directory is not an update target unless it contains
  ; this dedicated channel identity. Never remove unknown files.
  IfFileExists "$INSTDIR\*.*" 0 install
  IfFileExists "$INSTDIR\${MARKER_FILE}" 0 wrongdir
  ClearErrors
  FileOpen $0 "$INSTDIR\${MARKER_FILE}" r
  IfErrors wrongdir
  FileRead $0 $1
  FileClose $0
  StrCmp $1 "${MARKER_VALUE}" install wrongdir
  wrongdir:
    IfSilent +2 0
    MessageBox MB_ICONSTOP "$(T_DIRECTORY)"
    SetErrorLevel 2
    Abort
  install:
    ; Check every existing file that we will overwrite, including installer
    ; metadata. The generated list is exact, not a recursive scan of user data.
    !include "payload-preflight.nsh"
    StrCpy $0 "$INSTDIR\${MARKER_FILE}"
    Call CheckWritable
    StrCpy $0 "$INSTDIR\Uninstall.exe"
    Call CheckWritable
    ; A file may become locked after the preflight. NSIS try-mode sets an
    ; error flag on skipped writes; each operation immediately checks it.
    ; Never offer an Ignore option or register an incomplete install as OK.
    SetOverwrite try
    StrCpy $0 "$INSTDIR"
    ClearErrors
    SetOutPath "$INSTDIR"
    IfErrors write_failed
    !include "payload-install.nsh"
    StrCpy $0 "$INSTDIR"
    ClearErrors
    SetOutPath "$INSTDIR"
    IfErrors write_failed
    StrCpy $0 "$INSTDIR\${MARKER_FILE}"
    ClearErrors
    FileOpen $2 "$0" w
    IfErrors write_failed
    FileWrite $2 "${MARKER_VALUE}"
    IfErrors marker_write_failed
    FileClose $2
    IfErrors write_failed
    StrCpy $0 "$INSTDIR\Uninstall.exe"
    ClearErrors
    WriteUninstaller "$0"
    IfErrors write_failed
    CreateDirectory "${GROUP}"
    !insertmacro ClearPreviewShortcuts
    CreateShortCut "${GROUP}\$(T_APP).lnk" "$INSTDIR\AI-Security-by-Paker.exe"
    WriteRegStr HKCU "${KEY}" "DisplayName" "$(T_FULL)${DISPLAY_SUFFIX}"
    WriteRegStr HKCU "${KEY}" "Publisher" "pakersoft.com"
    WriteRegStr HKCU "${KEY}" "DisplayVersion" "${VERSION}"
    WriteRegStr HKCU "${KEY}" "DisplayIcon" '"$INSTDIR\AI-Security-by-Paker.exe",0'
    WriteRegStr HKCU "${KEY}" "InstallLocation" "$INSTDIR"
    WriteRegStr HKCU "${KEY}" "UninstallString" '"$INSTDIR\Uninstall.exe"'
    WriteRegDWORD HKCU "${KEY}" "NoModify" 1
    WriteRegDWORD HKCU "${KEY}" "NoRepair" 1
    Goto install_done
  marker_write_failed:
    FileClose $2
  write_failed:
    IfSilent write_abort
    MessageBox MB_ICONSTOP "$(T_WRITE_FAILED)$\r$\n$\r$\n$0"
  write_abort:
    SetErrorLevel 4
    Abort
  install_done:
SectionEnd

; Windows asks for administrator consent here. A refusal keeps the scanner.
Section "Parental Control"
  StrCmp $PartKR 1 0 kr_done
  InitPluginsDir
  SetOverwrite on
  SetOutPath "$PLUGINSDIR"
  File "/oname=${KR_SETUP}" "${KR_SOURCE}"
  SetOutPath "$TEMP"
  StrCpy $0 "/S /LANG=$LANGUAGE"
  StrCmp $PartAI 1 0 +2
    StrCpy $0 "$0 /CZESC"
  ClearErrors
  ExecShellWait "runas" "$PLUGINSDIR\${KR_SETUP}" "$0"
  IfErrors kr_failed
  SetRegView 64
  ReadRegStr $1 HKLM "${KR_KEY}" ""
  SetRegView lastused
  StrCmp $1 "" kr_failed kr_done
  kr_failed:
    SetErrorLevel 5
    MessageBox MB_ICONINFORMATION "$(T_KR_FAILED)" /SD IDOK
    StrCmp $PartAI 1 kr_done
    Abort
  kr_done:
SectionEnd

Section "Uninstall"
  SetShellVarContext current
  ; Remove only the package manifest's exact files and empty directories.
  ; Remove the optional Explorer entry only if it belongs to this copy.
  ReadRegStr $1 HKCU "Software\Classes\*\shell\PakerSecurity" "Icon"
  StrCmp $1 "$INSTDIR\AI-Security-by-Paker.exe" 0 menudone
    DeleteRegKey HKCU "Software\Classes\*\shell\PakerSecurity"
    DeleteRegKey HKCU "Software\Classes\Directory\shell\PakerSecurity"
    DeleteRegKey HKCU "Software\Classes\Drive\shell\PakerSecurity"
  menudone:
  ; Scam site blocking belongs to the program: without it nobody could see or
  ; switch it off. Windows asks for administrator consent once, only if it is on.
  SetRegView 64
  ReadRegStr $1 HKLM "${GUARD}\${GUARD_RULE}" "Comment"
  ReadRegStr $2 HKLM "${GUARD}\${GUARD_LOCAL}" "Comment"
  SetRegView lastused
  StrCmp "$1$2" "" guarddone
    ExecShellWait "runas" "$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" "-NoLogo -NoProfile -NonInteractive -WindowStyle Hidden -Command $\"foreach($$k in '${GUARD_RULE}','${GUARD_LOCAL}'){$$p='HKLM:\${GUARD}\'+$$k;if(Test-Path $$p){Remove-Item $$p -Recurse -Force}};Clear-DnsClientCache$\"" SW_HIDE
  guarddone:
  ; The parental part installed together with this program goes with it, after asking.
  SetRegView 64
  ReadRegDWORD $1 HKLM "Software\Paker\ParentalControl" "Czesc"
  ReadRegStr $2 HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\PakerParentalControlApp" "InstallLocation"
  SetRegView lastused
  StrCmp $1 1 0 krdone
  IfFileExists "$2\Odinstaluj.exe" 0 krdone
  MessageBox MB_YESNO|MB_ICONQUESTION "$(T_KR_REMOVE)" /SD IDYES IDNO krdone
    ExecShellWait "runas" "$2\Odinstaluj.exe" "/S"
  krdone:
  !include "payload-uninstall.nsh"
  Delete "$INSTDIR\${MARKER_FILE}"
  Delete "$INSTDIR\Uninstall.exe"
  ReadRegStr $0 HKCU "${KEY}" "InstallLocation"
  StrCmp $0 "$INSTDIR" 0 done
    !insertmacro ClearPreviewShortcuts
    RMDir "${GROUP}"
    RMDir "$SMPROGRAMS\PakerSoft"
    DeleteRegKey HKCU "${KEY}"
  done:
  RMDir "$INSTDIR"
SectionEnd
