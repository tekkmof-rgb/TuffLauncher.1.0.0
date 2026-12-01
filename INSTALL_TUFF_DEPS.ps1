$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$Host.UI.RawUI.WindowTitle = 'TUFF - Build Environment Installer'

function Write-Step([string]$Text) {
    Write-Host "`n============================================================" -ForegroundColor Cyan
    Write-Host $Text -ForegroundColor Cyan
    Write-Host "============================================================" -ForegroundColor Cyan
}
function Write-Info([string]$Text) { Write-Host "[INFO] $Text" -ForegroundColor Gray }
function Write-Ok([string]$Text) { Write-Host "[ OK ] $Text" -ForegroundColor Green }
function Write-Warn([string]$Text) { Write-Host "[WARN] $Text" -ForegroundColor Yellow }
function Download-File([string]$Url, [string]$Path) {
    if ((Test-Path $Path) -and (Get-Item $Path).Length -gt 1MB) {
        Write-Ok "Using cached file: $Path"
        return
    }
    if (Test-Path $Path) { Remove-Item $Path -Force }
    Write-Info "Downloading $Url"
    $ok = $false
    for ($i = 1; $i -le 3; $i++) {
        try {
            Write-Host "Download attempt $i/3 ..." -ForegroundColor Yellow
            Invoke-WebRequest -Uri $Url -OutFile $Path -UseBasicParsing -TimeoutSec 120
            if ((Test-Path $Path) -and (Get-Item $Path).Length -gt 1MB) { $ok = $true; break }
            throw 'Downloaded file is missing or unexpectedly small.'
        } catch {
            Write-Warn $_.Exception.Message
            if (Test-Path $Path) { Remove-Item $Path -Force -ErrorAction SilentlyContinue }
            if ($i -lt 3) { Start-Sleep -Seconds (2 * $i) }
        }
    }
    if (!$ok) { throw "Download failed after 3 attempts: $Url" }
}
function Get-Python312 {
    $candidates = @(
        (Join-Path $env:LOCALAPPDATA 'TUFF\Python312\python.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe'),
        'C:\Python312\python.exe'
    )
    foreach ($candidate in $candidates) {
        if (Test-Path $candidate) {
            try {
                $ver = & $candidate -c 'import sys; print(sys.version_info[0], sys.version_info[1], sep=chr(46))' 2>$null
                if ($LASTEXITCODE -eq 0 -and ($ver | Select-Object -Last 1) -eq '3.12') { return $candidate }
            } catch {}
        }
    }
    $pyLauncher = Get-Command py.exe -ErrorAction SilentlyContinue
    if ($pyLauncher) {
        try {
            $candidate = & $pyLauncher.Source -3.12 -c 'import sys; print(sys.executable)' 2>$null | Select-Object -Last 1
            if ($LASTEXITCODE -eq 0 -and $candidate -and (Test-Path $candidate.Trim())) { return $candidate.Trim() }
        } catch {}
    }
    return $null
}
function Find-CMake {
    $cmd = Get-Command cmake.exe -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    $paths = @('C:\Program Files\CMake\bin\cmake.exe', 'C:\Program Files (x86)\CMake\bin\cmake.exe')
    foreach ($p in $paths) { if (Test-Path $p) { return $p } }
    return $null
}
function Find-VSWhere {
    $p = 'C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe'
    if (Test-Path $p) { return $p }
    return $null
}

# Elevate once and wait for the elevated installer to finish.
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$principal = New-Object Security.Principal.WindowsPrincipal($identity)
if (!$principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Warn 'Administrator permission is needed for CMake and Visual Studio Build Tools.'
    $args = '-NoProfile -ExecutionPolicy Bypass -File "' + $PSCommandPath + '"'
    $proc = Start-Process -FilePath 'powershell.exe' -Verb RunAs -ArgumentList $args -Wait -PassThru
    exit $proc.ExitCode
}

Write-Host 'TUFF BUILD ENVIRONMENT SETUP 0.1.13' -ForegroundColor Green
Write-Host 'This installs only missing dependencies. Existing installations are reused.'
Write-Host 'Qt: 6.8.3 / MSVC 2022 x64 / Qt Quick 3D.'
Write-Host 'Several GB of free disk space and a stable internet connection are required.'
$answer = Read-Host 'Continue? [Y/N]'
if ($answer -notmatch '^(Y|YES)$') { exit 0 }

$cache = Join-Path $env:LOCALAPPDATA 'TUFF\installers'
New-Item -ItemType Directory -Force -Path $cache | Out-Null

try {
    Write-Step '[1/4] Python 3.12 runtime for Qt downloader'
    $python = Get-Python312
    if (!$python) {
        $installer = Join-Path $cache 'python-3.12.10-amd64.exe'
        Download-File 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe' $installer
        $pythonHome = Join-Path $env:LOCALAPPDATA 'TUFF\Python312'
        $pythonArgs = '/quiet InstallAllUsers=0 TargetDir="' + $pythonHome + '" Include_launcher=0 Include_pip=1 Include_test=0'
        $p = Start-Process -FilePath $installer -ArgumentList $pythonArgs -Wait -PassThru
        if ($p.ExitCode -notin @(0,3010)) { throw "Python installer failed with exit code $($p.ExitCode)." }
        $python = Join-Path $pythonHome 'python.exe'
    }
    if (!(Test-Path $python)) { throw 'Python 3.12 executable was not found after setup.' }
    Write-Ok "Python 3.12: $python"

    Write-Step '[2/4] CMake'
    $cmake = Find-CMake
    if (!$cmake) {
        $msi = Join-Path $cache 'cmake-3.31.6-windows-x86_64.msi'
        Download-File 'https://github.com/Kitware/CMake/releases/download/v3.31.6/cmake-3.31.6-windows-x86_64.msi' $msi
        $p = Start-Process -FilePath 'msiexec.exe' -ArgumentList @('/i',"`"$msi`"",'/qn','ADD_CMAKE_TO_PATH=System') -Wait -PassThru
        if ($p.ExitCode -notin @(0,3010)) { throw "CMake installer failed with exit code $($p.ExitCode)." }
        $cmake = Find-CMake
    }
    if (!$cmake) { Write-Warn 'CMake installer finished; a new terminal may be needed to refresh PATH.' }
    else { Write-Ok "CMake: $cmake" }

    Write-Step '[3/4] Visual Studio 2022 C++ Build Tools'
    $vswhere = Find-VSWhere
    $vsPath = $null
    if ($vswhere) {
        $vsPath = & $vswhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath 2>$null | Select-Object -First 1
    }
    if ($vsPath -and (Test-Path $vsPath)) {
        Write-Ok "MSVC C++ tools already installed: $vsPath"
    } else {
        $vsInstaller = Join-Path $cache 'vs_BuildTools.exe'
        Download-File 'https://aka.ms/vs/17/release/vs_BuildTools.exe' $vsInstaller
        Write-Info 'Installing Visual Studio C++ Build Tools. This step may take a while.'
        $vsArgs = @('--quiet','--wait','--norestart','--installPath','C:\BuildTools','--add','Microsoft.VisualStudio.Workload.VCTools','--add','Microsoft.VisualStudio.Component.VC.CMake.Project','--includeRecommended')
        $p = Start-Process -FilePath $vsInstaller -ArgumentList $vsArgs -Wait -PassThru
        if ($p.ExitCode -notin @(0,3010,1641)) { throw "Visual Studio Build Tools installer failed with exit code $($p.ExitCode)." }
        $vswhere = Find-VSWhere
        if ($vswhere) { $vsPath = & $vswhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath 2>$null | Select-Object -First 1 }
        if (!$vsPath) { throw 'Visual Studio installer finished but MSVC C++ tools were not detected. Reboot and rerun setup.' }
        Write-Ok "MSVC C++ tools: $vsPath"
    }

    Write-Step '[4/4] Qt 6.8.3 MSVC 2022 x64 + Quick 3D'
    $qtRoot = 'C:\Qt'
    $qtKit = Join-Path $qtRoot '6.8.3\msvc2022_64'
    $qtConfig = Join-Path $qtKit 'lib\cmake\Qt6\Qt6Config.cmake'
    $quick3dConfig = Join-Path $qtKit 'lib\cmake\Qt6Quick3D\Qt6Quick3DConfig.cmake'
    $shaderConfig = Join-Path $qtKit 'lib\cmake\Qt6ShaderTools\Qt6ShaderToolsConfig.cmake'

    if (!(Test-Path $qtConfig) -or !(Test-Path $quick3dConfig)) {
        $aqtVersion = & $python -c "import importlib.metadata as m; print(m.version('aqtinstall'))" 2>$null
        if (($LASTEXITCODE -ne 0) -or (($aqtVersion | Select-Object -Last 1) -ne '3.3.0')) {
            Write-Info 'Installing pinned aqtinstall 3.3.0 (skipped when already present).'
            & $python -m pip install --disable-pip-version-check 'aqtinstall==3.3.0'
            if ($LASTEXITCODE -ne 0) { throw 'Could not install aqtinstall. Check internet access and rerun.' }
        } else {
            Write-Ok 'aqtinstall 3.3.0 already installed; skipping pip.'
        }

        # Prefer nearby, currently healthy German Qt mirrors for checksum metadata.
        # SHA-256 verification stays enabled; official Qt remains a trusted source too.
        $aqtConfig = Join-Path $cache 'aqt-settings.ini'
        @'
[aqt]
baseurl: https://ftp.fau.de/qtproject
concurrency: 8

[requests]
connection_timeout: 7
response_timeout: 25
max_retries_on_connection_error: 2
retry_backoff: 0.3
max_retries_on_checksum_error: 1
max_retries_to_retrieve_hash: 2
hash_algorithm: sha256
INSECURE_NOT_FOR_PRODUCTION_ignore_hash: False

[mirrors]
trusted_mirrors:
    https://ftp.fau.de/qtproject
fallbacks:
    https://mirror.netcologne.de/qtproject
    https://download.qt.io
'@ | Set-Content -Path $aqtConfig -Encoding ASCII
        $env:AQT_CONFIG = $aqtConfig

        # Prefer the aqt.exe entry point installed into this private Python 3.12
        # environment. This avoids PowerShell/native-argument edge cases seen
        # with `python -m aqt` on some Windows installations.
        $pythonScripts = Split-Path $python -Parent
        $aqtExe = Join-Path $pythonScripts 'Scripts\aqt.exe'
        if (!(Test-Path $aqtExe)) { $aqtExe = $null }

        Write-Info 'Installing Qt directly using aqtinstall 3.3.0 options; config is supplied via AQT_CONFIG.'
        Write-Info 'The Qt base kit includes Qt Quick/QML and Qt Quick Controls; add-ons are Quick 3D and Shader Tools.'
        Write-Info 'Primary Qt server: FAU Germany mirror. SHA-256 verification stays enabled; official Qt is fallback only.'

        # aqtinstall 3.3.0 install-qt does not accept -c/--config. Its config
        # is supplied through AQT_CONFIG above. Keep supported options before
        # positional host/target/version/architecture arguments.
        $aqtArgs = @('install-qt','-O',$qtRoot,'--timeout','90','windows','desktop','6.8.3','win64_msvc2022_64','-m','qtquick3d','qtshadertools')
        Write-Info ('aqt command: ' + $aqtExe + ' ' + ($aqtArgs -join ' '))
        if ($aqtExe) {
            & $aqtExe @aqtArgs
        } else {
            & $python -m aqt @aqtArgs
        }
        if ($LASTEXITCODE -ne 0) {
            throw "Qt installer returned exit code $LASTEXITCODE. The complete error is above. Re-run setup to resume; SHA-256 verification was not disabled."
        }
    } else {
        Write-Ok 'Qt base kit and Qt Quick 3D already found; skipping Qt download.'
        if (!(Test-Path $shaderConfig)) {
            Write-Info 'Installing missing Qt Shader Tools module...'
            # The base kit may already exist from a previous run, so recreate/select
            # the aqt config here too. aqtinstall 3.3.0 reads it via AQT_CONFIG;
            # install-qt itself does NOT accept a -c/--config option.
            if (!(Test-Path $aqtConfig)) {
                @'
[aqt]
baseurl: https://ftp.fau.de/qtproject
concurrency: 8

[requests]
connection_timeout: 7
response_timeout: 25
max_retries_on_connection_error: 2
retry_backoff: 0.3
max_retries_on_checksum_error: 1
max_retries_to_retrieve_hash: 2
hash_algorithm: sha256
INSECURE_NOT_FOR_PRODUCTION_ignore_hash: False

[mirrors]
trusted_mirrors:
    https://ftp.fau.de/qtproject
fallbacks:
    https://mirror.netcologne.de/qtproject
    https://download.qt.io
'@ | Set-Content -Path $aqtConfig -Encoding ASCII
            }
            $env:AQT_CONFIG = $aqtConfig
            $pythonScripts = Split-Path $python -Parent
            $aqtExe = Join-Path $pythonScripts 'Scripts\aqt.exe'
            if (!(Test-Path $aqtExe)) { $aqtExe = $null }
            $shaderArgs = @('install-qt','-O',$qtRoot,'--timeout','60','windows','desktop','6.8.3','win64_msvc2022_64','-m','qtshadertools')
            Write-Info ('aqt command: ' + $aqtExe + ' ' + ($shaderArgs -join ' '))
            if ($aqtExe) { & $aqtExe @shaderArgs } else { & $python -m aqt @shaderArgs }
            if ($LASTEXITCODE -ne 0) { throw 'Qt Shader Tools installation failed. Rerun setup to resume.' }
        }
    }

    if (!(Test-Path $qtConfig)) { throw "Qt base kit is missing: $qtConfig" }
    if (!(Test-Path $quick3dConfig)) { throw "Qt Quick 3D module is missing: $quick3dConfig" }
    [Environment]::SetEnvironmentVariable('QT_DIR', $qtKit, 'User')
    $env:QT_DIR = $qtKit

    Write-Step 'SUCCESS - BUILD ENVIRONMENT READY'
    Write-Ok "Qt kit: $qtKit"
    Write-Ok 'MSVC 2022 C++ tools detected'
    Write-Host 'Close this window, open BUILD_TUFF.bat again, then choose BUILD.' -ForegroundColor Green
} catch {
    Write-Host "`n[SETUP FAILED] $($_.Exception.Message)" -ForegroundColor Red
    Write-Host 'No files need to be deleted. Rerun INSTALL_TUFF_DEPS.bat after fixing the reported issue.' -ForegroundColor Yellow
    Write-Host 'The detailed installer log is shown above; downloaded installers are kept in %LOCALAPPDATA%\TUFF\installers.' -ForegroundColor Yellow
    Read-Host 'Press Enter to close'
    exit 1
}
Read-Host 'Setup finished. Press Enter to close'
