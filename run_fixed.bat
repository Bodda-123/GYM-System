@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM Gym Management System - Fixed Version Runner (Windows)
REM نسخة مصححة من مشغل نظام إدارة الجيم (ويندوز)

title Gym Management System - Fixed Version

echo ╔══════════════════════════════════════════════════════════════╗
echo ║                🏋️‍♂️ Gym Management System 🏋️‍♀️              ║
echo ║                      نظام إدارة الجيم                       ║
echo ║                                                              ║
echo ║                 Fixed Version - النسخة المصححة              ║
echo ║                                                              ║
echo ║          🚀 Ready to Run Solution - جاهز للتشغيل 🚀          ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.
echo Welcome to the Gym Management System - Fixed Version!
echo This script will help you run the application easily.
echo ================================================================
echo.

REM Check Python
echo [STEP 1] Checking Python installation...
echo ----------------------------------------
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found!
    echo Please install Python 3 first from: https://www.python.org/
    echo Make sure to add Python to PATH during installation
    pause
    exit /b 1
)

for /f "tokens=*" %%a in ('python --version 2^>^&1') do echo ✅ Found %%a
echo.

REM Install packages
echo [STEP 2] Installing required packages...
echo ----------------------------------------

REM Check PyQt5
python -c "import PyQt5" >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️ PyQt5 not found, installing...
    echo This may take a few minutes...
    pip install PyQt5
    if %errorlevel% neq 0 (
        echo ❌ Failed to install PyQt5
        echo Trying with python -m pip...
        python -m pip install PyQt5
        if %errorlevel% neq 0 (
            echo ❌ Failed to install PyQt5 again
            pause
            exit /b 1
        )
    )
    echo ✅ PyQt5 installed successfully
) else (
    echo ✅ PyQt5 already installed
)

REM Check matplotlib
python -c "import matplotlib" >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️ matplotlib not found, installing...
    echo This may take a few minutes...
    pip install matplotlib
    if %errorlevel% neq 0 (
        echo ❌ Failed to install matplotlib
        echo Trying with python -m pip...
        python -m pip install matplotlib
        if %errorlevel% neq 0 (
            echo ❌ Failed to install matplotlib again
            pause
            exit /b 1
        )
    )
    echo ✅ matplotlib installed successfully
) else (
    echo ✅ matplotlib already installed
)

echo ✅ All packages installed successfully!
echo.

REM Test database
echo [STEP 3] Testing database...
echo ----------------------------------------
python test_db.py
if %errorlevel% neq 0 (
    echo ❌ Database tests failed
    set /p continue="Do you want to continue anyway? (y/n): "
    if /i "!continue!" neq "y" (
        pause
        exit /b 1
    )
) else (
    echo ✅ Database tests passed!
)
echo.

REM Run application
echo [STEP 4] Starting Gym Management System...
echo ----------------------------------------
echo ================================================================
echo 🔑 Login Information:
echo    Username: admin
echo    Password: admin123
echo ================================================================
echo Note: If you see warning messages, ignore them and continue
echo.
echo Starting application...
echo.

python app.py

echo.
echo 🎉 Thank you for using Gym Management System!
echo For any questions or issues, please contact support
echo.
pause