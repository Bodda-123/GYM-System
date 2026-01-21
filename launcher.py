#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Gym Management System - Quick Launcher
نظام إدارة الجيم - مشغل سريع
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_banner():
    """Print welcome banner"""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                Gym Management System                         ║
║                      نظام إدارة الجيم                       ║
║                                                              ║
║              🏋️‍♂️ Complete Gym Management Solution 🏋️‍♀️        ║
╚══════════════════════════════════════════════════════════════╝
"""
    print(banner)

def check_python():
    """Check if Python 3 is available"""
    try:
        result = subprocess.run([sys.executable, '--version'], 
                              capture_output=True, text=True)
        print(f"✓ Python {result.stdout.strip()} متاح")
        return True
    except:
        print("✗ Python غير متاح")
        return False

def install_package(package_name):
    """Install a Python package"""
    print(f"📦 تثبيت {package_name}...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 
                             '--break-system-packages', package_name])
        print(f"✓ تم تثبيت {package_name} بنجاح")
        return True
    except subprocess.CalledProcessError:
        print(f"✗ فشل تثبيت {package_name}")
        return False

def check_and_install_packages():
    """Check and install required packages"""
    required_packages = ['PyQt5', 'matplotlib']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} مثبت بالفعل")
        except ImportError:
            print(f"✗ {package} غير مثبت")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n📥 تثبيت الحزم المفقودة: {', '.join(missing_packages)}")
        for package in missing_packages:
            if not install_package(package):
                return False
    else:
        print("✓ جميع الحزم مثبتة")
    
    return True

def run_database_test():
    """Run database functionality tests"""
    print("\n🧪 تشغيل اختبارات قاعدة البيانات...")
    try:
        result = subprocess.run([sys.executable, 'test_db.py'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ جميع اختبارات قاعدة البيانات نجحت")
            return True
        else:
            print("✗ فشلت اختبارات قاعدة البيانات")
            print("ERROR:", result.stderr)
            return False
    except Exception as e:
        print(f"✗ خطأ في تشغيل الاختبارات: {e}")
        return False

def run_application():
    """Run the main application"""
    print("\n🚀 تشغيل نظام إدارة الجيم...")
    print("=" * 50)
    print("🔑 معلومات الدخول:")
    print("   اسم المستخدم: admin")
    print("   كلمة المرور: admin123")
    print("=" * 50)
    
    # Try to run the application
    try:
        subprocess.run([sys.executable, 'app.py'])
    except KeyboardInterrupt:
        print("\n\n👋 تم إغلاق التطبيق")
    except Exception as e:
        print(f"\n✗ خطأ في تشغيل التطبيق: {e}")
        print("🔄 محاولة التشغيل بالوضع الافتراضي...")
        try:
            subprocess.run([sys.executable, 'run_gym_app.py', '--virtual'])
        except Exception as e2:
            print(f"✗ فشل التشغيل: {e2}")

def show_menu():
    """Show interactive menu"""
    while True:
        print("\n" + "="*50)
        print("📋 القائمة الرئيسية:")
        print("="*50)
        print("1. 🚀 تشغيل النظام")
        print("2. 🧪 تشغيل اختبارات قاعدة البيانات")
        print("3. 📦 تثبيت الحزم المطلوبة")
        print("4. ℹ️ معلومات النظام")
        print("5. 🚪 خروج")
        print("="*50)
        
        choice = input("\nاختر رقم الخيار: ").strip()
        
        if choice == '1':
            run_application()
        elif choice == '2':
            run_database_test()
        elif choice == '3':
            check_and_install_packages()
        elif choice == '4':
            show_system_info()
        elif choice == '5':
            print("👋 شكراً لاستخدام نظام إدارة الجيم!")
            break
        else:
            print("❌ خيار غير صالح، يرجى المحاولة مرة أخرى")

def show_system_info():
    """Display system information"""
    print("\n📊 معلومات النظام:")
    print("-" * 30)
    print(f"نظام التشغيل: {platform.system()} {platform.release()}")
    print(f"إصدار Python: {platform.python_version()}")
    print(f"المسار الحالي: {os.getcwd()}")
    
    # Check if database exists
    db_path = Path("gym_management.db")
    if db_path.exists():
        print(f"قاعدة البيانات: موجودة ({db_path.stat().st_size} bytes)")
    else:
        print("قاعدة البيانات: غير موجودة (سيتم إنشاؤها عند التشغيل)")
    
    # List project files
    print("\n📁 ملفات المشروع:")
    project_files = [f for f in os.listdir('.') if f.endswith(('.py', '.txt', '.md', '.db'))]
    for file in sorted(project_files):
        file_path = Path(file)
        size = file_path.stat().st_size if file_path.exists() else 0
        print(f"  - {file} ({size} bytes)")

def main():
    """Main function"""
    print_banner()
    
    # Check Python
    if not check_python():
        print("❌ يرجى تثبيت Python 3 أولاً")
        input("اضغط Enter للخروج...")
        return
    
    # Check and install packages
    if not check_and_install_packages():
        print("❌ فشل تثبيت الحزم المطلوبة")
        input("اضغط Enter للخروج...")
        return
    
    # Show menu
    show_menu()

if __name__ == "__main__":
    main()