#define AppVersion GetEnv("APP_VERSION")

[Setup]
AppId={{7D793AA7-071C-42C5-9D24-40A9B8127D72}
AppName=Rekenspel
AppVersion={#AppVersion}
DefaultDirName={autopf}\Rekenspel
DefaultGroupName=Rekenspel
OutputDir=..\..\dist
OutputBaseFilename=Rekenspel-Setup-{#AppVersion}-windows-x64
ArchitecturesInstallIn64BitMode=x64
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Files]
Source: "..\..\dist\rekenspel.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\Rekenspel"; Filename: "{app}\rekenspel.exe"
