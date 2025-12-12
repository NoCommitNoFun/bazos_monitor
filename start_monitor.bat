@echo off
echo ============================================================
echo   BAZOS.CZ - MONITOR GRAFICKYCH KARIET
echo ============================================================
echo.
echo Spustam monitoring...
echo Pre zastavenie pouzite Ctrl+C
echo.

cd /d "%~dp0"
".venv\Scripts\python.exe" main.py

pause
