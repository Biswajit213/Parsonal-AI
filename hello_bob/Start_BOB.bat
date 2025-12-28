@echo off
title Hello BOB - AI Assistant Launcher
cd /d "%~dp0"

echo.
echo ========================================
echo    Hello BOB - AI Assistant Launcher
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://python.org
    echo.
    pause
    exit /b 1
)

echo ✅ Python detected
echo 🚀 Starting BOB Launcher...
echo.

python launch_bob.py

echo.
echo BOB session ended.
pause