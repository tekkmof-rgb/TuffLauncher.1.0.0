@echo off
setlocal EnableExtensions EnableDelayedExpansion
title TUFF BUILDER - C++20 / Qt 6
color 0B
cd /d "%~dp0.."

:menu
cls
echo.
echo  ============================================================
echo                       TUFF BUILDER 0.1.13
echo                 C++20  ^|  Qt 6  ^|  Windows x64
echo  ============================================================
echo.
echo    [1] BUILD       Configure and compile TUFF.exe
echo    [2] REBUILD     Delete build cache and compile clean
echo    [3] DEPLOY      Package TUFF with Qt runtime
echo    [4] CHECK       Check all required components
echo    [5] OPEN OUTPUT Open build/dist folder
echo    [6] AUTO SETUP  Install missing dependencies
echo    [7] SETUP       Show manual setup instructions
echo    [0] EXIT
echo.
set /p choice="  Select action: "
if "%choice%"=="1" goto build
if "%choice%"=="2" goto rebuild
if "%choice%"=="3" goto deploy
if "%choice%"=="4" goto check
if "%choice%"=="5" goto openout
if "%choice%"=="6" goto autosetup
if "%choice%"=="7" goto setup
if "%choice%"=="0" exit /b 0
goto menu

:findqt
if defined QT_DIR if exist "%QT_DIR%\lib\cmake\Qt6\Qt6Config.cmake" exit /b 0
set "QT_DIR="
for /d %%V in ("C:\Qt\6.*") do (
  if exist "%%~V\msvc2022_64\lib\cmake\Qt6\Qt6Config.cmake" set "QT_DIR=%%~V\msvc2022_64"
)
if defined QT_DIR exit /b 0
for /d %%V in ("%LOCALAPPDATA%\TUFF\Qt\6.*") do (
  if exist "%%~V\msvc2022_64\lib\cmake\Qt6\Qt6Config.cmake" set "QT_DIR=%%~V\msvc2022_64"
)
exit /b 0

:check
cls
echo TUFF BUILDER - ENVIRONMENT CHECK
echo.
where cmake.exe >nul 2>nul
if errorlevel 1 (echo [MISSING] CMake) else (cmake --version | findstr /B /C:"cmake version")
if exist "C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe" (
  "C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath >nul 2>nul
  if errorlevel 1 (echo [MISSING] Visual Studio 2022 C++ tools) else (echo [OK] Visual Studio 2022 C++ tools)
) else (echo [MISSING] Visual Studio Installer / C++ tools)
call :findqt
if not defined QT_DIR (
  echo [MISSING] Qt MSVC 2022 x64 kit
) else (
  echo [OK] Qt kit: !QT_DIR!
  if exist "!QT_DIR!\lib\cmake\Qt6Quick3D\Qt6Quick3DConfig.cmake" (echo [OK] Qt Quick 3D) else (echo [MISSING] Qt Quick 3D)
  if exist "!QT_DIR!\lib\cmake\Qt6QuickControls2\Qt6QuickControls2Config.cmake" (echo [OK] Qt Quick Controls 2) else (echo [INFO] Qt Quick Controls 2 will be checked by CMake)
)
echo.
pause
goto menu

:prepare
where cmake.exe >nul 2>nul
if errorlevel 1 (
  echo [ERROR] CMake is missing. Run AUTO SETUP first.
  exit /b 1
)
if not exist "C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe" (
  echo [ERROR] Visual Studio 2022 C++ Build Tools are missing. Run AUTO SETUP first.
  exit /b 1
)
"C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath >nul 2>nul
if errorlevel 1 (
  echo [ERROR] MSVC C++ compiler was not detected. Run AUTO SETUP first.
  exit /b 1
)
call :findqt
if not defined QT_DIR (
  echo [ERROR] Qt 6 MSVC 2022 x64 kit not found. Run AUTO SETUP first.
  exit /b 1
)
if not exist "!QT_DIR!\lib\cmake\Qt6Quick3D\Qt6Quick3DConfig.cmake" (
  echo [ERROR] Qt Quick 3D is missing from !QT_DIR!.
  echo Run AUTO SETUP to install the missing module.
  exit /b 1
)
set "CMAKE_PREFIX_PATH=!QT_DIR!"
exit /b 0

:configure
call :prepare
if errorlevel 1 exit /b 1
if not exist build mkdir build
if exist "build\CMakeCache.txt" (
  echo [INFO] Existing CMake cache found - skipping full configure.
  echo [INFO] CMake will auto-regenerate only if project configuration changed.
) else (
  echo [INFO] First configure - generating Visual Studio project files...
  cmake -S . -B build -G "Visual Studio 17 2022" -A x64 -DCMAKE_PREFIX_PATH="!QT_DIR!"
  if errorlevel 1 exit /b 1
)
exit /b 0

:build
cls
echo CONFIGURING AND BUILDING TUFF...
call :configure
if errorlevel 1 goto failed
cmake --build build --config Release --parallel
if errorlevel 1 goto failed
echo.
echo [SUCCESS] Build complete.
echo Tip: next builds are incremental and compile only changed files.
echo Output: build\Release\TUFF.exe
pause
goto menu

:rebuild
cls
echo CLEAN REBUILD...
if exist build rmdir /s /q build
call :configure
if errorlevel 1 goto failed
cmake --build build --config Release --parallel
if errorlevel 1 goto failed
echo.
echo [SUCCESS] Clean build complete.
pause
goto menu

:deploy
cls
echo DEPLOYING TUFF...
call :prepare
if errorlevel 1 goto failed
if not exist build (
  echo [ERROR] No build folder. Run BUILD first.
  pause
  goto menu
)
cmake --build build --config Release --parallel
if errorlevel 1 goto failed
set "EXE="
if exist build\Release\TUFF.exe set "EXE=build\Release\TUFF.exe"
if exist build\TUFF.exe set "EXE=build\TUFF.exe"
if not defined EXE (
  echo [ERROR] TUFF.exe was not produced.
  pause
  goto menu
)
set "OUT=dist\TUFF"
if exist "%OUT%" rmdir /s /q "%OUT%"
mkdir "%OUT%"
copy /y "!EXE!" "%OUT%\TUFF.exe" >nul
set "DEPLOY=!QT_DIR!\bin\windeployqt.exe"
if not exist "!DEPLOY!" (
  echo [ERROR] windeployqt.exe was not found in the selected Qt kit.
  pause
  goto menu
)
"!DEPLOY!" --release --qmldir qml "%OUT%\TUFF.exe"
if errorlevel 1 goto failed
copy /y README_RU.md "%OUT%\README_RU.md" >nul
echo.
echo [SUCCESS] Portable build created: dist\TUFF
echo Copy the complete TUFF folder to another Windows PC.
pause
goto menu

:openout
if exist dist\TUFF (start "" explorer "%CD%\dist\TUFF") else if exist build (start "" explorer "%CD%\build") else echo No output yet.
goto menu

:autosetup
cls
call "%CD%\INSTALL_TUFF_DEPS.bat"
goto menu

:setup
cls
echo REQUIRED COMPONENTS
echo.
echo - Windows 10/11 x64
echo - Visual Studio 2022 C++ Build Tools (MSVC)
echo - CMake 3.24+
echo - Qt 6.8.3 MSVC 2022 x64
echo - Qt Quick 3D and Qt Shader Tools
echo.
echo Run option 6 to install missing components automatically.
echo Then close and reopen this builder and choose BUILD.
echo.
pause
goto menu

:failed
echo.
echo [FAILED] The operation failed. Keep the error text above for troubleshooting.
echo Check that the selected Qt kit and MSVC version match (both 64-bit / VS 2022).
pause
goto menu
