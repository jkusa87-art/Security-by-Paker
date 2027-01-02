; Test-only, unsigned per-user setup. Never catalog as stable.
[Setup]
AppId={{1E3048B6-184F-417F-B781-E1AD134364DD}
AppName=AI Security by Paker (Preview)
AppVersion=0.25.5-beta.1
AppPublisher=Paker
AppPublisherURL=https://jkusa87-art.github.io/ai-security/
DefaultDirName={localappdata}\Programs\AI Security by Paker Preview
DefaultGroupName=AI Security by Paker Preview
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
DisableProgramGroupPage=yes
UninstallDisplayIcon={app}\AI-Security-by-Paker.exe
OutputDir=..\release-preview
OutputBaseFilename=AI-Security-by-Paker-0.25.5-beta.1-Windows-x64-UNSIGNED-test-setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
LicenseFile=..\LICENSE.txt
CloseApplications=yes
RestartApplications=no
SetupLogging=yes

[Languages]
Name: "polish"; MessagesFile: "compiler:Languages\Polish.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Files]
Source: "..\dist\AI-Security-by-Paker\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\AI Security by Paker (Preview)"; Filename: "{app}\AI-Security-by-Paker.exe"
Name: "{group}\{cm:UninstallProgram,AI Security by Paker (Preview)}"; Filename: "{uninstallexe}"
