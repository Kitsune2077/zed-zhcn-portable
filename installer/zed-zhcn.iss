; Inno Setup script for the Zed zh-CN portable build.
;
; The app itself keeps all user data in `<install dir>\data` (see
; scripts/apply_portable_patch.py), so the installer defaults to a
; per-user directory that is always writable:
;   %LOCALAPPDATA%\Programs\Zed-zhCN
; Installing under Program Files would make `data\` unwritable and the app
; would silently fall back to %LOCALAPPDATA%\Zed, so this script requires
; the lowest privilege level and never elevates.
;
; The same installer doubles as the in-app update payload. The updater runs
; it with `/verysilent /update=true /DIR=<current zed.exe folder>`:
;   - the new zed.exe is staged in <app>\install\zed.exe instead of replacing
;     the running binary;
;   - tools\auto_update_helper.exe is installed (same official helper Zed
;     uses) and <app>\updates\versions.txt is written;
;   - shortcuts, registry entries, seed settings and the uninstaller are
;     skipped/removed for portable copies, so the folder stays portable.
; After Zed exits, the helper moves install\zed.exe into place. The installer
; also works without /update=true as the normal first-time installer.
;
; All #define values below are supplied by installer/build-installer.ps1.

#ifndef ZedVersion
  #define ZedVersion "0.0.0"
#endif
#ifndef NumericVersion
  #define NumericVersion "0.0.0"
#endif
#ifndef SafeVersion
  #define SafeVersion ZedVersion
#endif
#ifndef SourceExe
  #define SourceExe "..\dist\zed.exe"
#endif
#ifndef SeedSettings
  #define SeedSettings "..\seed\settings-official.json"
#endif
#ifndef UsageFile
  #define UsageFile "..\seed\USAGE.txt"
#endif
#ifndef RepoRoot
  #define RepoRoot ".."
#endif
#ifndef OutputDir
  #define OutputDir "..\dist"
#endif
#ifndef SetupIcon
  #define SetupIcon ""
#endif
#ifndef HelperExe
  #define HelperExe ""
#endif

[Setup]
AppId={{7C4E9A2B-3F1D-4B8E-9C5A-2D6F8E1A4B73}
AppName=Zed 汉化便携版
AppVersion={#ZedVersion}
AppVerName=Zed 汉化便携版 {#ZedVersion}
AppPublisher=zed-zhcn-portable
AppPublisherURL=https://github.com/Kitsune2077/zed-zhcn-portable
AppSupportURL=https://github.com/Kitsune2077/zed-zhcn-portable/issues
AppUpdatesURL=https://github.com/Kitsune2077/zed-zhcn-portable/releases
DefaultDirName={autopf}\Zed-zhCN
DefaultGroupName=Zed 汉化便携版
DisableProgramGroupPage=yes
AllowNoIcons=yes
PrivilegesRequired=lowest
OutputDir={#OutputDir}
OutputBaseFilename=Zed-zhCN-{#SafeVersion}-setup-x64
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ShowLanguageDialog=auto
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0.16299
VersionInfoVersion={#NumericVersion}
VersionInfoDescription=Zed 汉化便携版 安装程序
VersionInfoProductName=Zed 汉化便携版
VersionInfoProductVersion={#NumericVersion}
UninstallDisplayIcon={app}\zed.exe
CloseApplications=yes
SetupLogging=yes

#if FileExists(SetupIcon)
SetupIconFile={#SetupIcon}
#endif

[Languages]
Name: "chinesesimplified"; MessagesFile: "{#RepoRoot}\installer\ChineseSimplified.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; Update mode stages the new binary in <app>\install so the helper can swap it
; after Zed exits (Windows cannot overwrite a running exe).
Source: "{#SourceExe}"; DestDir: "{code:GetInstallDir}"; DestName: "zed.exe"; Flags: ignoreversion

; First-run settings (zh-CN default). Never overwrite an existing config and
; never remove it on uninstall: that file belongs to the user once created.
; Update mode must not touch it either.
Source: "{#SeedSettings}"; DestDir: "{app}\data\config"; DestName: "settings.json"; Flags: onlyifdoesntexist uninsneveruninstall; Check: IsNotUpdating
Source: "{#UsageFile}"; DestDir: "{app}"; DestName: "USAGE.txt"; Flags: ignoreversion; Check: IsNotUpdating
Source: "{#RepoRoot}\LICENSE"; DestDir: "{app}"; DestName: "LICENSE.txt"; Flags: ignoreversion; Check: IsNotUpdating

; Official Zed auto-update helper: installed on first install and refreshed
; by every update; performs the actual exe swap after Zed exits.
#if FileExists(HelperExe)
Source: "{#HelperExe}"; DestDir: "{app}\tools"; DestName: "auto_update_helper.exe"; Flags: ignoreversion
#endif

[Icons]
Name: "{group}\Zed 汉化便携版"; Filename: "{app}\zed.exe"; Check: IsNotUpdating
Name: "{autodesktop}\Zed 汉化便携版"; Filename: "{app}\zed.exe"; Tasks: desktopicon; Check: IsNotUpdating

[Run]
Filename: "{app}\zed.exe"; Description: "{cm:LaunchProgram,Zed 汉化便携版}"; Flags: nowait postinstall skipifsilent

[Code]
const
  UninstallKey =
    'Software\Microsoft\Windows\CurrentVersion\Uninstall\{7C4E9A2B-3F1D-4B8E-9C5A-2D6F8E1A4B73}_is1';

var
  WasUninstallerPresent: Boolean;
  WasUninstallKeyPresent: Boolean;

function SwitchHasValue(Name: string; Value: string): Boolean;
begin
  Result := CompareText(ExpandConstant('{param:' + Name + '}'), Value) = 0;
end;

function IsUpdating(): Boolean;
begin
  Result := SwitchHasValue('update', 'true') and WizardSilent();
end;

function IsNotUpdating(): Boolean;
begin
  Result := not IsUpdating();
end;

{ Update mode stages files in <app>\install; normal install targets <app>. }
function GetInstallDir(Param: string): string;
begin
  if IsUpdating() then
    Result := ExpandConstant('{app}\install')
  else
    Result := ExpandConstant('{app}');
end;

{ Remove the uninstaller/registry entry Inno creates even when updating a
  portable folder. Called at both ssPostInstall and ssDone so it works no
  matter when the installer writes them. }
procedure CleanupPortableUpdateArtifacts();
begin
  if not WasUninstallerPresent then
  begin
    DeleteFile(ExpandConstant('{app}\unins000.exe'));
    DeleteFile(ExpandConstant('{app}\unins000.dat'));
    DeleteFile(ExpandConstant('{app}\unins000.msg'));
  end;
  if not WasUninstallKeyPresent then
  begin
    if RegKeyExists(HKCU, UninstallKey) then
      RegDeleteKeyIncludingSubkeys(HKCU, UninstallKey);
    if RegKeyExists(HKLM, UninstallKey) then
      RegDeleteKeyIncludingSubkeys(HKLM, UninstallKey);
  end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssInstall then
  begin
    { Remember whether this folder was a real installation. A portable/ZIP
      copy has neither the uninstaller nor the uninstall registry key. }
    WasUninstallerPresent := FileExists(ExpandConstant('{app}\unins000.exe'));
    WasUninstallKeyPresent :=
      RegKeyExists(HKCU, UninstallKey) or RegKeyExists(HKLM, UninstallKey);
  end;

  if CurStep = ssPostInstall then
  begin
    if IsUpdating() then
    begin
      { Marker read by finalize_auto_update_on_quit. In the real update flow
        the updater has already created updates\; ForceDirectories keeps a
        direct/manual run working too. }
      ForceDirectories(ExpandConstant('{app}\updates'));
      SaveStringToFile(
        ExpandConstant('{app}\updates\versions.txt'),
        '{#ZedVersion}' + #13#10,
        True);
      CleanupPortableUpdateArtifacts();
    end;
  end;

  if (CurStep = ssDone) and IsUpdating() then
    CleanupPortableUpdateArtifacts();
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  DataDir: String;
begin
  if CurUninstallStep = usPostUninstall then
  begin
    DataDir := ExpandConstant('{app}\data');
    if DirExists(DataDir) and not UninstallSilent then
    begin
      if MsgBox('是否删除 data 文件夹? / Delete the data folder?' + #13#10 + #13#10 +
                '其中包含全部配置、扩展、数据库和日志。' + #13#10 +
                'It contains all settings, extensions, databases and logs.' + #13#10 + #13#10 +
                '选择"否"将保留数据。 / Choose No to keep your data.',
                mbConfirmation, MB_YESNO or MB_DEFBUTTON2) = IDYES then
        DelTree(DataDir, True, True, True);
    end;
  end;
end;
