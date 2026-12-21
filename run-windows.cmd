@echo off
cd /d "%~dp0"
py -3 -m desktop.app
if errorlevel 1 pause
