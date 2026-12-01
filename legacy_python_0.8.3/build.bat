@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title TUFF Launcher 0.8.3 - Full Build
echo ==========================================
echo       TUFF Launcher 0.8.3 - FULL BUILD
echo ==========================================
set "PYEXE="
set "PYARGS="

rem Reuse the project's virtual environment first.
if exist ".venv\Scripts\python.exe" set "PYEXE=%CD%\.venv\Scripts\python.exe"

rem Find a supported 64-bit Python only if the cached environment is absent.
if not defined PYEXE (
  where py >nul 2>nul
  if not errorlevel 1 (
    py -3.12 -c "import struct; raise SystemExit(0 if struct.calcsize('P')*8==64 else 1)" >nul 2>nul
    if not errorlevel 1 (set "PYEXE=py"&set "PYARGS=-3.12")
    if not defined PYEXE (
      py -3.13 -c "import struct; raise SystemExit(0 if struct.calcsize('P')*8==64 else 1)" >nul 2>nul
      if not errorlevel 1 (set "PYEXE=py"&set "PYARGS=-3.13")
    )
  )
)
if not defined PYEXE if exist "%LocalAppData%\TUFF\Python312\python.exe" set "PYEXE=%LocalAppData%\TUFF\Python312\python.exe"
if not defined PYEXE if exist "%LocalAppData%\Programs\Python\Python312\python.exe" set "PYEXE=%LocalAppData%\Programs\Python\Python312\python.exe"
if not defined PYEXE if exist "%LocalAppData%\Programs\Python\Python313\python.exe" set "PYEXE=%LocalAppData%\Programs\Python\Python313\python.exe"
if not defined PYEXE (
  echo Python 3.12 x64 was not found. Installing it once from python.org...
  powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; $url='https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe'; $installer=Join-Path $env:TEMP 'tuff-python-3.12.10-amd64.exe'; $target=Join-Path $env:LOCALAPPDATA 'TUFF\Python312'; if(!(Test-Path $installer)){Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $installer}; $args=@('/quiet','InstallAllUsers=0',('TargetDir='+$target),'Include_launcher=0','Include_pip=1','Include_test=0','PrependPath=0','Shortcuts=0'); $proc=Start-Process -FilePath $installer -ArgumentList $args -Wait -PassThru; if($proc.ExitCode -ne 0 -and $proc.ExitCode -ne 3010){exit $proc.ExitCode}; if(!(Test-Path (Join-Path $target 'python.exe'))){exit 2}"
  if errorlevel 1 goto :python_failed
  set "PYEXE=%LocalAppData%\TUFF\Python312\python.exe"
)

rem Create and reuse a project-local venv. No global pip changes.
if not exist ".venv\Scripts\python.exe" (
  echo [1/3] Creating isolated Python environment...
  "%PYEXE%" %PYARGS% -m venv .venv
  if errorlevel 1 goto :error
)
set "PYEXE=%CD%\.venv\Scripts\python.exe"
"%PYEXE%" -c "import struct,sys; print('Using',sys.version); raise SystemExit(0 if sys.version_info[:2] in ((3,12),(3,13)) and struct.calcsize('P')*8==64 else 1)"
if errorlevel 1 goto :python_failed

echo.
echo [2/4] Installing pywebview's pure-Python proxy-tools dependency...
rem proxy-tools is distributed as a source archive; --only-binary=:all: rejects it.
rem Install this one pure-Python dependency separately, then keep binary-only installs
rem for ONNX/Piper and the remaining packages.
"%PYEXE%" -m pip install --disable-pip-version-check --prefer-binary proxy-tools
if errorlevel 1 goto :dependency_failed

echo [3/5] Checking remaining dependencies (cached packages are reused)...
"%PYEXE%" -m pip install --disable-pip-version-check --only-binary=:all: -r requirements.txt pyinstaller
if errorlevel 1 goto :dependency_failed

rem Voice files are downloaded only once; subsequent builds reuse them.
if not exist "voices" mkdir "voices"
if not exist "voices\ru_RU-irina-medium.onnx" (
  echo Downloading Piper Irina voice model for the first time...
  powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; $base='https://huggingface.co/rhasspy/piper-voices/resolve/main/ru/ru_RU/irina/medium'; Invoke-WebRequest -UseBasicParsing -Uri ($base+'/ru_RU-irina-medium.onnx') -OutFile 'voices/ru_RU-irina-medium.onnx'; Invoke-WebRequest -UseBasicParsing -Uri ($base+'/ru_RU-irina-medium.onnx.json') -OutFile 'voices/ru_RU-irina-medium.onnx.json'"
  if errorlevel 1 echo WARNING: Piper download failed; Windows voice fallback will be used.
) else (
  echo Cached Piper voice found - skipping download.
)
if not exist "voices\ru_RU-irina-medium.onnx.json" echo WARNING: Piper voice metadata is missing; Windows voice fallback will be used.

echo [4/4] Building the archived Python launcher without AI payload...

echo.
echo [4/4] Building TUFF (AI components are postponed)...
rem --onedir is substantially faster to build than --onefile. Keep the whole dist\TUFF folder.
"%PYEXE%" -m PyInstaller --noconfirm --windowed --onedir --name TUFF ^
  --add-data "map.html;." --add-data "voices;voices" ^
  --collect-all webview --collect-all clr_loader --collect-all psutil ^
  --collect-all piper --collect-all onnxruntime --collect-all piper_phonemize --hidden-import=winrt.windows.media.control ^
  tuff.py
if errorlevel 1 goto :error
if not exist "dist\TUFF\TUFF.exe" goto :error
echo.
echo BUILD SUCCESS: dist\TUFF\TUFF.exe
echo IMPORTANT: copy/share the entire dist\TUFF folder, not only TUFF.exe.
echo AI is postponed and is not included in this build.
echo Voice files and Python packages are cached for future faster builds.
pause
exit /b 0

:python_failed
echo.
echo ERROR: TUFF needs 64-bit Python 3.12 or 3.13.
echo Install Python 3.12 x64 from python.org, then rerun build.bat.
pause
exit /b 1
:dependency_failed
echo.
echo DEPENDENCY INSTALL FAILED.
echo The proxy-tools package is now installed separately because pywebview needs it.
echo Check internet access, proxy/VPN settings, and that pip uses https://pypi.org/simple.
echo If the error mentions another package, send the complete console output.
pause
exit /b 1

:error
echo.
echo BUILD FAILED. Review the error output above.
pause
exit /b 1
