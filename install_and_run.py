#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Gym Management System - Auto Installer & Runner
سكريبت تلقائي لتثبيت الحزم وتشغيل نظام إدارة الجيم
"""

import os
import sys
import subprocess
import platform
import time
from pathlib import Path

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if platform.system() == 'Windows' else 'clear')

def print_banner():
    """Print welcome banner"""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                🏋️‍♂️ Gym Management System 🏋️‍♀️              ║
║                      نظام إدارة الجيم                       ║
║                                                              ║
║            Auto Installer & Runner - المشغل التلقائي          ║
║                                                              ║
║          🚀 One-Click Install & Run Solution 🚀              ║
╚══════════════════════════════════════════════════════════════╝
"""
    print(banner)

def print_step(step, description):
    """Print step information"""
    print(f"\n📋 الخطوة {step}: {description}")
    print("-" * 50)

def print_success(message):
    """Print success message"""
    print(f"✅ {message}")

def print_error(message):
    """Print error message"""
    print(f"❌ {message}")

def print_warning(message):
    """Print warning message"""
    print(f"⚠️  {message}")

def print_info(message):
    """Print info message"""
    print(f"ℹ️  {message}")

def check_python():
    """Check if Python 3 is available"""
    print_info("التحقق من وجود Python 3...")
    
    try:
        result = subprocess.run([sys.executable, '--version'], 
                              capture_output=True, text=True)
        version = result.stdout.strip()
        print_success(f"Python 3 موجود: {version}")
        return True
    except:
        print_error("Python 3 غير مثبت!")
        print_info("يرجى تثبيت Python 3 أولاً من: https://www.python.org/")
        return False

def install_package(package_name):
    """Install a Python package"""
    print_info(f"تثبيت الحزمة: {package_name}...")
    
    try:
        # Try different installation methods
        methods = [
            [sys.executable, '-m', 'pip', 'install', '--break-system-packages', package_name],
            [sys.executable, '-m', 'pip', 'install', package_name],
            [sys.executable, '-m', 'pip', 'install', '--user', package_name]
        ]
        
        for method in methods:
            try:
                result = subprocess.run(method, capture_output=True, text=True, timeout=300)
                if result.returncode == 0:
                    print_success(f"تم تثبيت {package_name} بنجاح!")
                    return True
            except subprocess.TimeoutExpired:
                print_warning("انتهت مهلة التثبيت، جاري المحاولة مرة أخرى...")
                continue
            except:
                continue
        
        print_error(f"فشل تثبيت {package_name}")
        return False
        
    except Exception as e:
        print_error(f"خطأ في تثبيت {package_name}: {str(e)}")
        return False

def check_and_install_packages():
    """Check and install all required packages"""
    print_step(2, "تثبيت الحزم المطلوبة")
    
    required_packages = ['PyQt5', 'matplotlib']
    installed_packages = []
    failed_packages = []
    
    for package in required_packages:
        print_info(f"التحقق من الحزمة: {package}")
        
        try:
            __import__(package)
            print_success(f"{package} مثبت بالفعل")
            installed_packages.append(package)
        except ImportError:
            print_warning(f"{package} غير مثبت، جاري التثبيت...")
            
            if install_package(package):
                installed_packages.append(package)
            else:
                failed_packages.append(package)
    
    print(f"\n📊 ملخص التثبيت:")
    print(f"✅ الحزم المثبتة: {', '.join(installed_packages)}")
    if failed_packages:
        print(f"❌ الحزم الفاشلة: {', '.join(failed_packages)}")
        return False
    
    print_success("جميع الحزم مثبتة بنجاح!")
    return True

def test_database():
    """Test database functionality"""
    print_step(3, "اختبار قاعدة البيانات")
    
    print_info("تشغيل اختبارات قاعدة البيانات...")
    
    try:
        result = subprocess.run([sys.executable, 'test_db.py'], 
                              capture_output=True, text=True, timeout=60)
        
        if result.returncode == 0:
            print_success("جميع اختبارات قاعدة البيانات نجحت!")
            print_info("قاعدة البيانات جاهزة للاستخدام")
            return True
        else:
            print_error("فشلت اختبارات قاعدة البيانات")
            print_info("الخطأ:")
            print(result.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        print_error("انتهت مهلة اختبار قاعدة البيانات")
        return False
    except Exception as e:
        print_error(f"خطأ في اختبار قاعدة البيانات: {str(e)}")
        return False

def run_application():
    """Run the main application"""
    print_step(4, "تشغيل نظام إدارة الجيم")
    
    print_info("جاري تشغيل التطبيق...")
    print("=" * 60)
    print("🔑 معلومات الدخول:")
    print("   اسم المستخدم: admin")
    print("   كلمة المرور: admin123")
    print("=" * 60)
    print_info("ملاحظة: إذا ظهرت رسائل تحذير، تجاهلها واستمر في استخدام البرنامج")
    print("")
    
    # Give user time to read the login info
    time.sleep(3)
    
    try:
        # Try to run the application normally
        print_info("محاولة تشغيل التطبيق بشكل عادي...")
        subprocess.run([sys.executable, 'app.py'])
        
    except KeyboardInterrupt:
        print("\n\n👋 تم إغلاق التطبيق بواسطة المستخدم")
        
    except Exception as e:
        print_warning(f"فشل التشغيل العادي: {str(e)}")
        print_info("محاولة التشغيل بالوضع الافتراضي...")
        
        try:
            # Try with virtual display
            subprocess.run([sys.executable, 'run_gym_app.py', '--virtual'])
        except KeyboardInterrupt:
            print("\n\n👋 تم إغلاق التطبيق بواسطة المستخدم")
        except Exception as e2:
            print_error(f"فشل التشغيل بالوضع الافتراضي: {str(e2)}")
            print_info("يرجى التحقق من تثبيت PyQt5 بشكل صحيح")

def check_files():
    """Check if all required files exist"""
    print_step(1, "التحقق من ملفات المشروع")
    
    required_files = ['app.py', 'db.py', 'test_db.py', 'requirements.txt']
    missing_files = []
    
    for file in required_files:
        if Path(file).exists():
            print_success(f"✓ {file}")
        else:
            print_error(f"✗ {file}")
            missing_files.append(file)
    
    if missing_files:
        print_error(f"الملفات المفقودة: {', '.join(missing_files)}")
        print_info("يرجى التأكد من وجود جميع ملفات المشروع")
        return False
    
    print_success("جميع الملفات موجودة!")
    return True

def main():
    """Main function"""
    clear_screen()
    print_banner()
    
    print_info("مرحباً بك في المشغل التلقائي لنظام إدارة الجيم!")
    print_info("هذا السكريبت سيقوم بتثبيت الحزم المطلوبة وتشغيل النظام تلقائياً")
    print_info("========================================================")
    
    # Step 1: Check files
    if not check_files():
        input("\nاضغط Enter للخروج...")
        return
    
    # Step 2: Check Python
    if not check_python():
        input("\nاضغط Enter للخروج...")
        return
    
    # Step 3: Install packages
    if not check_and_install_packages():
        print_warning("بعض الحزم لم يتم تثبيتها، قد لا يعمل التطبيق بشكل كامل")
        response = input("هل تريد المتابعة على أي حال؟ (y/n): ").lower()
        if response != 'y':
            return
    
    # Step 4: Test database
    if not test_database():
        print_warning("فشلت اختبارات قاعدة البيانات")
        response = input("هل تريد المتابعة على أي حال؟ (y/n): ").lower()
        if response != 'y':
            return
    
    # Step 5: Run application
    run_application()
    
    print("\n🎉 شكراً لاستخدام نظام إدارة الجيم!")
    print_info("لأي استفسارات أو مشاكل، يرجى التواصل مع فريق الدعم")

if __name__ == "__main__":
    main()