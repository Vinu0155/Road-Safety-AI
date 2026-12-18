@echo off
setlocal EnableExtensions
cd /d "%~dp0"
set "LOG=%~dp0setup_log.txt"
echo ===== Setup started %date% %time% ===== > "%LOG%"
echo Folder: %CD% >> "%LOG%"

echo.
echo [1/5] Looking for Python 3.8 to 3.12 ...
set "PY="
for %%V in (3.12 3.11 3.10 3.9 3.8) do (
  if not defined PY (
    py -%%V -c "import sys" >nul 2>&1 && set "PY=py -%%V"
  )
)
for %%D in (Python312 Python311 Python310 Python39 Python38) do (
  if not defined PY (
    if exist "%LocalAppData%\Programs\Python\%%D\python.exe" set PY="%LocalAppData%\Programs\Python\%%D\python.exe"
  )
)
if not defined PY (
  echo.
  echo FAILED: no Python between 3.8 and 3.12 was found.
  echo TensorFlow does not support Python 3.13 or 3.14.
  echo Install Python 3.11 from python.org and run this file again.
  echo No compatible Python found. >> "%LOG%"
  goto :end
)
echo     Using: %PY%
echo Using: %PY% >> "%LOG%"
%PY% --version >> "%LOG%" 2>&1

echo [2/5] Preparing the virtual environment venv38 ...
set "VPY="
set "PIPARGS="
if not exist "venv38\Scripts\python.exe" %PY% -m venv venv38 >> "%LOG%" 2>&1
if exist "venv38\Scripts\python.exe" (
  "venv38\Scripts\python.exe" -c "import sys" >nul 2>&1
  if not errorlevel 1 set "VPY=venv38\Scripts\python.exe"
)
if not defined VPY (
  echo     A virtual environment could not be used. Installing for your user instead.
  echo venv unusable, falling back to --user >> "%LOG%"
  set "VPY=%PY%"
  set "PIPARGS=--user"
)

echo [3/5] Installing libraries. This can take 5 to 10 minutes ...
%VPY% -m pip install %PIPARGS% --upgrade pip >> "%LOG%" 2>&1
%VPY% -m pip install %PIPARGS% -r requirements.txt >> "%LOG%" 2>&1
if errorlevel 1 (
  echo.
  echo FAILED while installing libraries.
  echo Send the file setup_log.txt from this folder to get help.
  goto :end
)

echo [4/5] Checking TensorFlow ...
%VPY% -c "import tensorflow as tf; print('TensorFlow', tf.__version__)" >> "%LOG%" 2>&1
if errorlevel 1 (
  echo     TensorFlow could not be loaded. The app still opens and shows the exact error.
) else (
  echo     TensorFlow OK
)

echo [5/5] Starting the app. Keep this window open. Press Ctrl+C to stop.
%VPY% app.py
if errorlevel 1 (
  echo.
  echo The app stopped with an error. Send a screenshot of this window.
)

:end
echo.
pause
endlocal
