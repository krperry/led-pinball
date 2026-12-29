; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{9F88ECF4-34C8-5514-9A3F-0C4777E427F6}
AppName=LED Pinball
AppVersion={#AppVersion}
AppVerName=LED Pinball {#AppVersion}
DefaultDirName={autopf}\LED Pinball
DefaultGroupName=LED Pinball
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDPinballSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDPinball.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDPinball\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Pinball"; Filename: "{app}\LEDPinball.exe"
Name: "{autodesktop}\LED Pinball"; Filename: "{app}\LEDPinball.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDPinball.exe"; Description: "&Play LED Pinball now"; Flags: nowait postinstall skipifsilent
