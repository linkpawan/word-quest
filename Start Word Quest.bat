@echo off
rem Word Quest for Windows 10 and 11. Double-click this file. It is safe to run again at any time.
rem
rem This file does one job itself: it makes sure the game has its own copy of Python in tools\python
rem (the official python.org download, at the exact version below, with its checksum verified).
rem Nothing is installed into Windows. After that, starter.py does everything else.
setlocal
title Word Quest
pushd "%~dp0"
set "PYURL=https://www.python.org/ftp/python/3.14.11/python-3.14.11-embed-amd64.zip"
set "PYSHA=52b9775fe08eb7344068fb2ea161482cd78fdccbbe921603271cd60aaaec5964"
set "PYPTH=python314._pth"
set "PY=tools\python\python.exe"
set "ZIP=tools\downloads\python.zip"

if not exist "starter.py" goto :inzip
if exist "%PY%" goto :run
if /i "%PROCESSOR_ARCHITECTURE%"=="x86" if not defined PROCESSOR_ARCHITEW6432 goto :bits32
rem Windows' own tools, by full path: another program's curl or tar on the PATH may behave differently
set "SYS=%SystemRoot%\System32"
if not exist "%SYS%\curl.exe" goto :oldwin
if not exist "%SYS%\tar.exe" goto :oldwin
if not exist "%SYS%\certutil.exe" goto :oldwin
mkdir "tools\downloads" 2>nul
if not exist "tools\downloads\" goto :readonly

echo.
echo  ===== Welcome to Word Quest =====
echo.
echo  This is the first start on this computer, so a few things are needed.
echo.
echo  First: Python, the free programming language Word Quest is written in.
echo  Word Quest keeps its own copy inside this folder and installs nothing
echo  into Windows. It is the official download from python.org, 13 MB.
echo.
choice /c YN /n /m " Download Python now? Press Y for yes or N for no: "
if errorlevel 2 goto :declined
echo.
"%SYS%\curl.exe" -L --fail --retry 3 --progress-bar -o "%ZIP%" "%PYURL%"
if errorlevel 1 goto :nodownload
"%SYS%\certutil.exe" -hashfile "%ZIP%" SHA256 | "%SYS%\findstr.exe" /i /x "%PYSHA%" >nul
if errorlevel 1 goto :badsum
rmdir /s /q "tools\python.tmp" 2>nul
mkdir "tools\python.tmp"
"%SYS%\tar.exe" -xf "%ZIP%" -C "tools\python.tmp"
if errorlevel 1 goto :badunzip
rem let this Python see the voice packages that starter.py puts in Lib\site-packages
(echo python314.zip& echo .& echo Lib\site-packages)> "tools\python.tmp\%PYPTH%"
ren "tools\python.tmp" python
if not exist "%PY%" goto :badunzip
del "%ZIP%"
echo  Python is ready.

:run
"%PY%" starter.py %*
if errorlevel 1 pause
goto :end

:inzip
echo.
echo  WORD QUEST DID NOT START
echo.
echo  It looks like this file was opened from inside the ZIP file, so the
echo  rest of the game is not next to it. To fix this:
echo    1. Close this window.
echo    2. Find the ZIP file you downloaded, usually in Downloads.
echo    3. Right-click it, choose "Extract All...", then click Extract.
echo    4. Open the new folder and double-click "Start Word Quest" there.
goto :stop

:bits32
echo.
echo  WORD QUEST DID NOT START
echo.
echo  This computer runs a 32-bit version of Windows. Word Quest needs
echo  64-bit Windows 10 or 11, which almost every PC sold since 2015 has.
goto :stop

:oldwin
echo.
echo  WORD QUEST DID NOT START
echo.
echo  This version of Windows is missing tools that Word Quest needs.
echo  They are part of Windows 10 from April 2018 onwards, and Windows 11.
echo  Please run Windows Update, restart, then double-click this file again.
goto :stop

:readonly
echo.
echo  WORD QUEST DID NOT START
echo.
echo  Word Quest cannot save files in this folder:
echo    "%CD%"
echo  Move the whole Word Quest folder somewhere you can save, for example a
echo  new folder C:\WordQuest, then double-click "Start Word Quest" again.
goto :stop

:declined
echo.
echo  Nothing was downloaded. Word Quest cannot run without Python.
echo  Double-click "Start Word Quest" again when you are ready.
goto :stop

:nodownload
echo.
echo  WORD QUEST DID NOT START
echo.
echo  Python could not be downloaded from python.org.
echo    1. Check that this computer is connected to the internet.
echo    2. Double-click "Start Word Quest" again.
echo  If it still fails, a school or work filter may be blocking python.org:
echo  try again on your home internet. See "Something went wrong" in the README.
goto :stop

:badsum
del "%ZIP%" 2>nul
echo.
echo  WORD QUEST DID NOT START
echo.
echo  The Python download arrived damaged or changed: its checksum, a
echo  fingerprint of the file, does not match the one Word Quest expects.
echo  The file has been deleted and nothing from it was used.
echo  Double-click "Start Word Quest" again to download it afresh.
goto :stop

:badunzip
rmdir /s /q "tools\python.tmp" 2>nul
echo.
echo  WORD QUEST DID NOT START
echo.
echo  Python was downloaded but could not be unpacked into this folder.
echo  Check there is at least 2 GB of free disk space, then double-click
echo  "Start Word Quest" again.
goto :stop

:stop
echo.
pause

:end
popd
endlocal
