@echo off
setlocal
cd /d "%~dp0"
set "PY=.venv\Scripts\python.exe"
if not exist "%PY%" (
    python -m venv .venv
    if errorlevel 1 exit /b 1
)
"%PY%" -c "import dash,plotly" >nul 2>&1
if errorlevel 1 (
    if exist ".wheels\dash-3.2.0-py3-none-any.whl" (
        "%PY%" -m pip install --no-index --find-links .wheels -r requirements.txt
    ) else (
        "%PY%" -m pip install -r requirements.txt
    )
    if errorlevel 1 exit /b 1
)
echo Starting SimJEB and checking the Dash layout...
"%PY%" app.py %*
if errorlevel 1 pause
