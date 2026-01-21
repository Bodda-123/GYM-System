#!/bin/bash

# Gym Management System - Auto Installer & Runner (Linux/Mac)
# سكريبت تلقائي لتثبيت الحزم وتشغيل نظام إدارة الجيم (لينكس/ماك)

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_step() {
    echo -e "${BLUE}[STEP $1]${NC} $2"
    echo "----------------------------------------"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Clear screen
clear

# Print banner
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                🏋️‍♂️ Gym Management System 🏋️‍♀️              ║"
echo "║                      نظام إدارة الجيم                       ║"
echo "║                                                              ║"
echo "║            Auto Installer & Runner - المشغل التلقائي          ║"
echo "║                                                              ║"
echo "║          🚀 One-Click Install & Run Solution 🚀              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
print_info "مرحباً بك في المشغل التلقائي لنظام إدارة الجيم!"
print_info "هذا السكريبت سيقوم بتثبيت الحزم المطلوبة وتشغيل النظام تلقائياً"
echo "========================================================"
echo ""

# Step 1: Check files
print_step "1" "التحقق من ملفات المشروع"

missing_files=0

if [ ! -f "app.py" ]; then
    print_error "app.py غير موجود"
    missing_files=1
else
    print_success "app.py موجود"
fi

if [ ! -f "db.py" ]; then
    print_error "db.py غير موجود"
    missing_files=1
else
    print_success "db.py موجود"
fi

if [ ! -f "test_db.py" ]; then
    print_error "test_db.py غير موجود"
    missing_files=1
else
    print_success "test_db.py موجود"
fi

if [ $missing_files -eq 1 ]; then
    echo ""
    print_error "بعض الملفات المطلوبة غير موجودة"
    print_info "يرجى التأكد من وجود جميع ملفات المشروع"
    exit 1
fi

print_success "جميع الملفات موجودة!"
echo ""

# Step 2: Check Python
print_step "2" "التحقق من وجود Python"

if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1)
    print_success "$PYTHON_VERSION موجود"
else
    print_error "Python 3 غير مثبت!"
    print_info "يرجى تثبيت Python 3 أولاً"
    exit 1
fi

echo ""

# Step 3: Install packages
print_step "3" "تثبيت الحزم المطلوبة"

# Check PyQt5
if python3 -c "import PyQt5" 2>/dev/null; then
    print_success "PyQt5 مثبت بالفعل"
else
    print_warning "PyQt5 غير مثبت، جاري التثبيت..."
    
    # Try different installation methods
    if command -v pip3 &> /dev/null; then
        pip3 install --break-system-packages PyQt5
        if [ $? -eq 0 ]; then
            print_success "تم تثبيت PyQt5 بنجاح"
        else
            print_error "فشل تثبيت PyQt5"
            exit 1
        fi
    elif command -v pip &> /dev/null; then
        pip install --break-system-packages PyQt5
        if [ $? -eq 0 ]; then
            print_success "تم تثبيت PyQt5 بنجاح"
        else
            print_error "فشل تثبيت PyQt5"
            exit 1
        fi
    else
        print_error "pip غير متاح"
        exit 1
    fi
fi

# Check matplotlib
if python3 -c "import matplotlib" 2>/dev/null; then
    print_success "matplotlib مثبت بالفعل"
else
    print_warning "matplotlib غير مثبت، جاري التثبيت..."
    
    # Try different installation methods
    if command -v pip3 &> /dev/null; then
        pip3 install --break-system-packages matplotlib
        if [ $? -eq 0 ]; then
            print_success "تم تثبيت matplotlib بنجاح"
        else
            print_error "فشل تثبيت matplotlib"
            exit 1
        fi
    elif command -v pip &> /dev/null; then
        pip install --break-system-packages matplotlib
        if [ $? -eq 0 ]; then
            print_success "تم تثبيت matplotlib بنجاح"
        else
            print_error "فشل تثبيت matplotlib"
            exit 1
        fi
    else
        print_error "pip غير متاح"
        exit 1
    fi
fi

print_success "جميع الحزم مثبتة بنجاح!"
echo ""

# Step 4: Test database
print_step "4" "اختبار قاعدة البيانات"

print_info "تشغيل اختبارات قاعدة البيانات..."
if python3 test_db.py; then
    print_success "جميع اختبارات قاعدة البيانات نجحت!"
else
    print_error "فشلت اختبارات قاعدة البيانات"
    read -p "هل تريد المتابعة على أي حال؟ (y/n): " continue
    if [[ ! $continue =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo ""

# Step 5: Run application
print_step "5" "تشغيل نظام إدارة الجيم"

print_info "جاري تشغيل التطبيق..."
echo "==============================================================="
echo "🔑 معلومات الدخول:"
echo "   اسم المستخدم: admin"
echo "   كلمة المرور: admin123"
echo "==============================================================="
print_info "ملاحظة: إذا ظهرت رسائل تحذير، تجاهلها واستمر في استخدام البرنامج"
echo ""
print_info "جاري تشغيل التطبيق..."
echo ""

# Try to run the application
if python3 app.py; then
    echo ""
    print_success "تم إغلاق التطبيق بنجاح"
else
    print_warning "فشل التشغيل العادي، محاولة التشغيل بالوضع الافتراضي..."
    python3 run_gym_app.py --virtual
fi

echo ""
echo "🎉 شكراً لاستخدام نظام إدارة الجيم!"
print_info "لأي استفسارات أو مشاكل، يرجى التواصل مع فريق الدعم"