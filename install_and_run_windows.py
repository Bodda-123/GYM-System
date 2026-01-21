#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Gym Management System - Auto Installer & Runner (Windows Compatible)
سكريبت تلقائي لتثبيت الحزم وتشغيل نظام إدارة الجيم (متوافق مع ويندوز)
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

def get_python_command():
    """Get the appropriate Python command for the system"""
    # Try different Python commands
    python_commands = ['python', 'python3', 'py']
    
    for cmd in python_commands:
        try:
            result = subprocess.run([cmd, '--version'], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print_success(f"تم العثور على Python: {result.stdout.strip()}")
                return cmd
        except:
            continue
    
    return None

def install_package(python_cmd, package_name):
    """Install a Python package"""
    print_info(f"تثبيت الحزمة: {package_name}...")
    
    try:
        # Try different installation methods
        methods = [
            [python_cmd, '-m', 'pip', 'install', package_name],
            [python_cmd, '-m', 'pip', 'install', '--user', package_name],
            ['pip', 'install', package_name],
            ['pip3', 'install', package_name]
        ]
        
        for method in methods:
            try:
                print_info(f"محاولة التثبيت باستخدام: {' '.join(method)}")
                result = subprocess.run(method, capture_output=True, text=True, timeout=300)
                
                if result.returncode == 0:
                    print_success(f"تم تثبيت {package_name} بنجاح!")
                    return True
                else:
                    print_warning(f"فشلت المحاولة: {result.stderr}")
            except subprocess.TimeoutExpired:
                print_warning("انتهت مهلة التثبيت، جاري المحاولة مرة أخرى...")
                continue
            except FileNotFoundError:
                print_warning(f"الأمر غير موجود: {method[0]}")
                continue
            except Exception as e:
                print_warning(f"خطأ في المحاولة: {str(e)}")
                continue
        
        print_error(f"فشل تثبيت {package_name}")
        return False
        
    except Exception as e:
        print_error(f"خطأ في تثبيت {package_name}: {str(e)}")
        return False

def check_and_install_packages(python_cmd):
    """Check and install all required packages"""
    print_step(3, "تثبيت الحزم المطلوبة")
    
    required_packages = ['PyQt5', 'matplotlib']
    installed_packages = []
    failed_packages = []
    
    for package in required_packages:
        print_info(f"التحقق من الحزمة: {package}")
        
        try:
            result = subprocess.run([python_cmd, '-c', f'import {package}'], 
                                  capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0:
                print_success(f"{package} مثبت بالفعل")
                installed_packages.append(package)
            else:
                print_warning(f"{package} غير مثبت، جاري التثبيت...")
                
                if install_package(python_cmd, package):
                    installed_packages.append(package)
                else:
                    failed_packages.append(package)
                    
        except subprocess.TimeoutExpired:
            print_warning(f"انتهت مهلة التحقق من {package}")
            if install_package(python_cmd, package):
                installed_packages.append(package)
            else:
                failed_packages.append(package)
        except Exception as e:
            print_warning(f"خطأ في التحقق من {package}: {str(e)}")
            if install_package(python_cmd, package):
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

def test_database(python_cmd):
    """Test database functionality"""
    print_step(4, "اختبار قاعدة البيانات")
    
    print_info("تشغيل اختبارات قاعدة البيانات...")
    
    try:
        result = subprocess.run([python_cmd, 'test_db.py'], 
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

def run_application(python_cmd):
    """Run the main application"""
    print_step(5, "تشغيل نظام إدارة الجيم")
    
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
        subprocess.run([python_cmd, 'app.py'])
        
    except KeyboardInterrupt:
        print("\n\n👋 تم إغلاق التطبيق بواسطة المستخدم")
        
    except Exception as e:
        print_warning(f"فشل التشغيل العادي: {str(e)}")
        print_info("محاولة التشغيل بالوضع الافتراضي...")
        
        try:
            # Try with virtual display
            subprocess.run([python_cmd, 'run_gym_app.py', '--virtual'])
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
    print_step(2, "التحقق من وجود Python")
    
    python_cmd = get_python_command()
    if not python_cmd:
        print_error("Python غير مثبت!")
        print_info("يرجى تثبيت Python 3 أولاً من: https://www.python.org/")
        print_info("ملاحظة: تأكد من إضافة Python إلى PATH أثناء التثبيت")
        input("\nاضغط Enter للخروج...")
        return
    
    # Step 3: Install packages
    if not check_and_install_packages(python_cmd):
        print_warning("بعض الحزم لم يتم تثبيتها، قد لا يعمل التطبيق بشكل كامل")
        try:
            response = input("هل تريد المتابعة على أي حال؟ (y/n): ").lower()
            if response != 'y':
                return
        except:
            return
    
    # Step 4: Test database
    if not test_database(python_cmd):
        print_warning("فشلت اختبارات قاعدة البيانات")
        try:
            response = input("هل تريد المتابعة على أي حال؟ (y/n): ").lower()
            if response != 'y':
                return
        except:
            return
    
    # Step 5: Run application
    run_application(python_cmd)
    
    print("\n🎉 شكراً لاستخدام نظام إدارة الجيم!")
    print_info("لأي استفسارات أو مشاكل، يرجى التواصل مع فريق الدعم")

if __name__ == "__main__":
    main()