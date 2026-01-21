@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM Gym Management System - Auto Installer & Runner (Windows)
REM سكريبت تلقائي لتثبيت الحزم وتشغيل نظام إدارة الجيم (ويندوز)

title Gym Management System - Auto Installer

echo ╔══════════════════════════════════════════════════════════════╗
echo ║                🏋️‍♂️ Gym Management System 🏋️‍♀️              ║
echo ║                      نظام إدارة الجيم                       ║
echo ║                                                              ║
echo ║            Auto Installer & Runner - المشغل التلقائي          ║
echo ║                                                              ║
echo ║          🚀 One-Click Install & Run Solution 🚀              ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.
echo مرحباً بك في المشغل التلقائي لنظام إدارة الجيم!
echo هذا السكريبت سيقوم بتثبيت الحزم المطلوبة وتشغيل النظام تلقائياً
echo ========================================================
echo.

REM Step 1: Check files
echo [STEP 1] التحقق من ملفات المشروع...
echo ----------------------------------------
set missing_files=0

if not exist "app.py" (
    echo ❌ app.py غير موجود
    set missing_files=1
) else (
    echo ✅ app.py موجود
)

if not exist "db.py" (
    echo ❌ db.py غير موجود
    set missing_files=1
) else (
    echo ✅ db.py موجود
)

if not exist "test_db.py" (
    echo ❌ test_db.py غير موجود
    set missing_files=1
) else (
    echo ✅ test_db.py موجود
)

if !missing_files!==1 (
    echo.
    echo ❌ بعض الملفات المطلوبة غير موجودة
    echo يرجى التأكد من وجود جميع ملفات المشروع
    pause
    exit /b 1
)

echo ✅ جميع الملفات موجودة!
echo.

REM Step 2: Check Python
echo [STEP 2] التحقق من وجود Python...
echo ----------------------------------------
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python غير مثبت!
    echo يرجى تثبيت Python 3 أولاً من: https://www.python.org/
    echo.
    echo ملاحظة: تأكد من إضافة Python إلى PATH أثناء التثبيت
    pause
    exit /b 1
)

for /f "tokens=*" %%a in ('python --version 2^>^&1') do echo ✅ %%a موجود
echo.

REM Step 3: Install packages
echo [STEP 3] تثبيت الحزم المطلوبة...
echo ----------------------------------------

REM Check PyQt5
python -c "import PyQt5" >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️ PyQt5 غير مثبت، جاري التثبيت...
    echo قد يستغرق هذا بضع دقائق...
    pip install PyQt5
    if %errorlevel% neq 0 (
        echo ❌ فشل تثبيت PyQt5
        echo جاري المحاولة باستخدام python -m pip...
        python -m pip install PyQt5
        if %errorlevel% neq 0 (
            echo ❌ فشل تثبيت PyQt5 مرة أخرى
            pause
            exit /b 1
        )
    )
    echo ✅ تم تثبيت PyQt5 بنجاح
) else (
    echo ✅ PyQt5 مثبت بالفعل
)

REM Check matplotlib
python -c "import matplotlib" >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️ matplotlib غير مثبت، جاري التثبيت...
    echo قد يستغرق هذا بضع دقائق...
    pip install matplotlib
    if %errorlevel% neq 0 (
        echo ❌ فشل تثبيت matplotlib
        echo جاري المحاولة باستخدام python -m pip...
        python -m pip install matplotlib
        if %errorlevel% neq 0 (
            echo ❌ فشل تثبيت matplotlib مرة أخرى
            pause
            exit /b 1
        )
    )
    echo ✅ تم تثبيت matplotlib بنجاح
) else (
    echo ✅ matplotlib مثبت بالفعل
)

echo ✅ جميع الحزم مثبتة بنجاح!
echo.

REM Step 4: Test database
echo [STEP 4] اختبار قاعدة البيانات...
echo ----------------------------------------
python test_db.py
if %errorlevel% neq 0 (
    echo ❌ فشلت اختبارات قاعدة البيانات
    set /p continue="هل تريد المتابعة على أي حال؟ (y/n): "
    if /i "!continue!" neq "y" (
        pause
        exit /b 1
    )
) else (
    echo ✅ جميع اختبارات قاعدة البيانات نجحت!
)
echo.

REM Step 5: Run application
echo [STEP 5] تشغيل نظام إدارة الجيم...
echo ----------------------------------------
echo ================================================================
echo 🔑 معلومات الدخول:
echo    اسم المستخدم: admin
echo    كلمة المرور: admin123
echo ================================================================
echo ملاحظة: إذا ظهرت رسائل تحذير، تجاهلها واستمر في استخدام البرنامج
echo.
echo جاري تشغيل التطبيق...
echo.

python app.py

echo.
echo 🎉 شكراً لاستخدام نظام إدارة الجيم!
echo لأي استفسارات أو مشاكل، يرجى التواصل مع فريق الدعم
echo.
pause