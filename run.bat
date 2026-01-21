@echo off
REM Gym Management System - Run Script (Windows)
REM سكريبت تشغيل نظام إدارة الجيم (ويندوز)

echo ================================================
echo     Gym Management System - تشغيل النظام
echo ================================================

REM Check if Python is installed
echo [INFO] التحقق من تثبيت Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python غير مثبت. يرجى تثبيته أولاً.
    pause
    exit /b 1
)

echo [SUCCESS] Python مثبت

REM Check if required packages are installed
echo [INFO] التحقق من الحزم المطلوبة...
python -c "import PyQt5" >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] PyQt5 غير مثبت
    echo [INFO] تثبيت PyQt5...
    pip install PyQt5
    if %errorlevel% neq 0 (
        echo [ERROR] فشل تثبيت PyQt5
        pause
        exit /b 1
    )
    echo [SUCCESS] تم تثبيت PyQt5
)

python -c "import matplotlib" >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] matplotlib غير مثبت
    echo [INFO] تثبيت matplotlib...
    pip install matplotlib
    if %errorlevel% neq 0 (
        echo [ERROR] فشل تثبيت matplotlib
        pause
        exit /b 1
    )
    echo [SUCCESS] تم تثبيت matplotlib
)

REM Run database tests
echo [INFO] تشغيل اختبارات قاعدة البيانات...
python test_db.py
if %errorlevel% neq 0 (
    echo [ERROR] فشلت اختبارات قاعدة البيانات
    pause
    exit /b 1
)
echo [SUCCESS] جميع اختبارات قاعدة البيانات نجحت

REM Run the application
echo [INFO] تشغيل تطبيق نظام إدارة الجيم...
echo ================================================
echo معلومات الدخول:
echo اسم المستخدم: admin
echo كلمة المرور: admin123
echo ================================================

python app.py

pause