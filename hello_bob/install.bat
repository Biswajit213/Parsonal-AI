@echo off
echo Installing Hello BOB dependencies...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Python found. Installing packages...
pip install speechrecognition pyttsx3 pyaudio requests pyautogui psutil openai

echo.
echo Installation complete!
echo Run: python app.py
pause