@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 chromeos_freedom.py
) else (
    python chromeos_freedom.py
)
if errorlevel 1 (
    echo.
    echo ChromeOS Freedom stopped because of an error.
)
echo.
pause
endlocal
