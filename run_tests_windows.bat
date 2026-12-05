@echo off
REM Jalankan unit test + smoke test memakai Python yang sama dengan run_windows.bat.
cd /d "%~dp0"
set "PYEXE=python3.12"
%PYEXE% -c "import pytest" >nul 2>&1 || %PYEXE% -m pip install --user --quiet pytest
%PYEXE% -m pytest -q tests\test_core.py
%PYEXE% tests\smoke_app.py
pause
