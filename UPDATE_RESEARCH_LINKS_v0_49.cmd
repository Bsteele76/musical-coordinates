@echo off
setlocal
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\research-v049\apply.ps1"
set "RESULT=%ERRORLEVEL%"
echo.
if not "%RESULT%"=="0" echo Update did not complete. Do not commit until the reported problem is resolved.
pause
exit /b %RESULT%
