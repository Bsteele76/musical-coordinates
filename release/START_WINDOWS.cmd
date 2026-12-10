@echo off
cd /d "%~dp0"
py -3 serve_local.py
if errorlevel 1 python serve_local.py
pause
