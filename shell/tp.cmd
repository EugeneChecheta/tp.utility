
@echo off
rem TP command wrapper for Windows CMD.

set "TP_CWD=%CD%"

if "%~1"=="" goto show_help
if "%~1"=="--help" goto manage
if "%~1"=="-h" goto manage
if "%~1"=="--list" goto manage
if "%~1"=="-l" goto manage
if "%~1"=="--names" goto manage
if "%~1"=="-n" goto manage
if "%~1"=="--add" goto manage
if "%~1"=="--delete" goto manage
if "%~1"=="--version" goto manage

goto navigate

:show_help
python -m tp.cli --help
exit /b %ERRORLEVEL%

:manage
python -m tp.cli %*
exit /b %ERRORLEVEL%

:navigate
set "TP_DEST="
for /f "delims=" %%I in ('python -m tp.cli --resolve %*') do set "TP_DEST=%%I"

if not defined TP_DEST exit /b 1

cd /d "%TP_DEST%"
set "TP_DEST="
exit /b
