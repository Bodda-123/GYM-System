#!/bin/bash

# Gym Management System - Run Script
# سكريبت تشغيل نظام إدارة الجيم

echo "================================================"
echo "    Gym Management System - تشغيل النظام"
echo "================================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Python 3 is installed
check_python() {
    print_status "التحقق من تثبيت Python 3..."
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
        print_success "Python 3 مثبت: الإصدار $PYTHON_VERSION"
        return 0
    else
        print_error "Python 3 غير مثبت. يرجى تثبيته أولاً."
        return 1
    fi
}

# Install required packages
install_packages() {
    print_status "تثبيت الحزم المطلوبة..."
    
    # Try pip first
    if command -v pip3 &> /dev/null; then
        print_status "محاولة التثبيت باستخدام pip3..."
        pip3 install --break-system-packages PyQt5 matplotlib
        if [ $? -eq 0 ]; then
            print_success "تم تثبيت الحزم بنجاح باستخدام pip3"
            return 0
        fi
    fi
    
    # Try pip
    if command -v pip &> /dev/null; then
        print_status "محاولة التثبيت باستخدام pip..."
        pip install --break-system-packages PyQt5 matplotlib
        if [ $? -eq 0 ]; then
            print_success "تم تثبيت الحزم بنجاح باستخدام pip"
            return 0
        fi
    fi
    
    # Try system package manager
    if command -v apt &> /dev/null; then
        print_status "محاولة التثبيت باستخدام apt..."
        sudo apt update
        sudo apt install -y python3-pyqt5 python3-matplotlib
        if [ $? -eq 0 ]; then
            print_success "تم تثبيت الحزم بنجاح باستخدام apt"
            return 0
        fi
    fi
    
    print_error "فشل تثبيت الحزم. يرجى تثبيتها يدوياً:"
    print_error "pip install PyQt5 matplotlib"
    return 1
}

# Check if required packages are installed
check_packages() {
    print_status "التحقق من الحزم المطلوبة..."
    
    # Check PyQt5
    python3 -c "import PyQt5" 2>/dev/null
    if [ $? -eq 0 ]; then
        print_success "PyQt5 مثبت"
    else
        print_warning "PyQt5 غير مثبت"
        return 1
    fi
    
    # Check matplotlib
    python3 -c "import matplotlib" 2>/dev/null
    if [ $? -eq 0 ]; then
        print_success "matplotlib مثبت"
    else
        print_warning "matplotlib غير مثبت"
        return 1
    fi
    
    return 0
}

# Run database tests
test_database() {
    print_status "تشغيل اختبارات قاعدة البيانات..."
    python3 test_db.py
    if [ $? -eq 0 ]; then
        print_success "جميع اختبارات قاعدة البيانات نجحت"
        return 0
    else
        print_error "فشلت بعض اختبارات قاعدة البيانات"
        return 1
    fi
}

# Run the application
run_application() {
    print_status "تشغيل تطبيق نظام إدارة الجيم..."
    echo "================================================"
    echo "معلومات الدخول:"
    echo "اسم المستخدم: admin"
    echo "كلمة المرور: admin123"
    echo "================================================"
    
    # Try to run the application
    python3 app.py
    
    # If it fails, try with virtual display
    if [ $? -ne 0 ]; then
        print_warning "فشل تشغيل التطبيق مباشرة، محاولة التشغيل بشاشة افتراضية..."
        python3 run_gym_app.py --virtual
    fi
}

# Main execution
main() {
    echo "مرحباً بك في نظام إدارة الجيم!"
    echo "================================"
    
    # Check Python
    if ! check_python; then
        exit 1
    fi
    
    # Check packages
    if ! check_packages; then
        print_status "محاولة تثبيت الحزم المطلوبة..."
        if ! install_packages; then
            exit 1
        fi
    fi
    
    # Test database
    if ! test_database; then
        print_error "فشلت اختبارات قاعدة البيانات، يرجى التحقق من الإعدادات"
        exit 1
    fi
    
    # Run application
    run_application
}

# Run main function
main "$@"