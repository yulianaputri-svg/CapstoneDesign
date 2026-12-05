@echo off
REM SwiftStat - jalankan di laptop (Windows). Klik dua kali file ini.
REM Memakai Python yang sudah punya semua library (tanpa membuat .venv di OneDrive).
cd /d "%~dp0"
call :try python3.12 && goto run
call :try python3.13 && goto run
call :try python && goto run
call :try python3.11 && goto run
echo Library belum lengkap. Memasang ke Python pengguna (perlu internet)...
python -m pip install --user -r requirements.txt
set "PYEXE=python"
goto run

:try
%1 -c "import streamlit, pandas, scipy, plotly, reportlab, openpyxl, matplotlib" >nul 2>&1 || exit /b 1
set "PYEXE=%1"
exit /b 0

:run
echo Membuka SwiftStat di browser... (Python: %PYEXE%)
echo Tutup jendela ini untuk menghentikan aplikasi.
%PYEXE% -m streamlit run app.py
pause
