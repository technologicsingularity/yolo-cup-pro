@echo off
REM YOLO Cup Pro Launcher for Windows
REM Double-click to launch the application

echo ==========================================
echo    YOLO Cup Pro - Starting up...
echo ==========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo Python found.

REM Check if required packages are installed
echo Checking dependencies...
python -c "import numpy" 2>nul || (
    echo Installing required packages...
    pip install -r requirements.txt
)

REM Launch the GUI
echo Starting YOLO Cup Pro...
python gui.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    pause
)
