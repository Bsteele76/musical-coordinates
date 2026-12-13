@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\research-v061\apply.ps1"
if errorlevel 1 (echo Update stopped. Check message above.)
pause
