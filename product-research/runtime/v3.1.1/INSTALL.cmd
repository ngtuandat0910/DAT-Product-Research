@echo off
cd /d "%~dp0"
python install.py --install-deps
exit /b %ERRORLEVEL%
