@echo off
setlocal
cd /d "%~dp0"
title TUFF - Build Environment Installer
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0INSTALL_TUFF_DEPS.ps1"
set "RC=%ERRORLEVEL%"
if not "%RC%"=="0" (
  echo.
  echo [ERROR] Setup failed with exit code %RC%.
  pause
)
exit /b %RC%
