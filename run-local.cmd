@echo off
setlocal
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  py -3.12 -m venv .venv || (echo Install Python 3.12 from python.org, including the Python Launcher. & exit /b 1)
)
.venv\Scripts\python.exe -c "import sys; assert sys.version_info[:2]==(3,12), 'Use Python 3.12'" || exit /b 1
fc /b requirements.txt .venv\sentinel-requirements >nul 2>nul
if errorlevel 1 (
  .venv\Scripts\python.exe -m pip install --no-input -r requirements-agent.txt || exit /b 1
  copy /y requirements.txt .venv\sentinel-requirements >nul
)
set OPENBLAS_NUM_THREADS=1
set OMP_NUM_THREADS=1
.venv\Scripts\python.exe deploy\local.py %*
