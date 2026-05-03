@echo off
REM Quick start script for Windows
REM AI-Powered Hand Gesture Recognition System

echo ========================================
echo AI Gesture Recognition System
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate
echo.

REM Check if requirements are installed
python -c "import cv2" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
)

REM Run the application
echo Starting application...
echo.
python main.py

REM Deactivate on exit
deactivate
pause
