@echo off
setlocal
if "%QT_DIR%"=="" (
  echo Set QT_DIR to your Qt MSVC installation, for example:
  echo set QT_DIR=C:\Qt\6.8.3\msvc2022_64
  exit /b 1
)
cmake --preset windows-msvc
if errorlevel 1 exit /b %errorlevel%
cmake --build --preset release
if errorlevel 1 exit /b %errorlevel%
echo Build completed. See build\Release\TUFF.exe
