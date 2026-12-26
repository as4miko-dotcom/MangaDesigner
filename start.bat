@echo off
setlocal
set "F=%~dp0manga-shiage.html"
set "E=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
if not exist "%E%" set "E=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
if not exist "%E%" goto browser
start "" "%E%" --app="file:///%F:\=/%"
exit /b
:browser
start "" "%F%"
