@echo off
echo Meeting Countdown Application
echo ============================
echo.
echo Choose an option:
echo 1. Launch GUI Application
echo 2. Command Line Help
echo 3. Install Dependencies
echo 4. Test Alert System
echo.
set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" (
    echo Launching GUI application...
    python meeting_countdown.py
    pause
) else if "%choice%"=="2" (
    echo.
    echo Command Line Usage:
    python simple_timer.py
    echo.
    pause
) else if "%choice%"=="3" (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
    echo Installation complete!
    pause
) else if "%choice%"=="4" (
    echo Testing alert system...
    python simple_timer.py add "Test Alert" "in 1 minute" 0
    echo Test meeting added for 1 minute from now.
    echo Run: python simple_timer.py monitor
    pause
) else (
    echo Invalid choice!
    pause
)
