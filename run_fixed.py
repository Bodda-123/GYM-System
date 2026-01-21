#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Gym Management System - Fixed Version Runner
نسخة مصححة من مشغل نظام إدارة الجيم
"""

import os
import sys
import subprocess
import platform
import time

def print_banner():
    """Print welcome banner"""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                🏋️‍♂️ Gym Management System 🏋️‍♀️              ║
║                      نظام إدارة الجيم                       ║
║                                                              ║
║                 Fixed Version - النسخة المصححة              ║
║                                                              ║
║          🚀 Ready to Run Solution - جاهز للتشغيل 🚀          ║
╚══════════════════════════════════════════════════════════════╝
"""
    print(banner)

def check_python():
    """Check if Python is available"""
    print("🔍 Checking Python installation...")
    
    # Try different Python commands
    python_commands = ['python', 'python3', 'py']
    
    for cmd in python_commands:
        try:
            result = subprocess.run([cmd, '--version'], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                print(f"✅ Found Python: {result.stdout.strip()}")
                return cmd
        except:
            continue
    
    print("❌ Python not found!")
    return None

def install_packages(python_cmd):
    """Install required packages"""
    print("\n📦 Installing required packages...")
    
    packages = ['PyQt5', 'matplotlib']
    
    for package in packages:
        print(f"Installing {package}...")
        
        try:
            # Try different installation methods
            methods = [
                [python_cmd, '-m', 'pip', 'install', package],
                [python_cmd, '-m', 'pip', 'install', '--user', package],
                ['pip', 'install', package],
                ['pip3', 'install', package]
            ]
            
            for method in methods:
                try:
                    result = subprocess.run(method, capture_output=True, text=True, timeout=300)
                    if result.returncode == 0:
                        print(f"✅ Successfully installed {package}")
                        break
                except:
                    continue
            else:
                print(f"❌ Failed to install {package}")
                return False
                
        except Exception as e:
            print(f"❌ Error installing {package}: {e}")
            return False
    
    print("✅ All packages installed successfully!")
    return True

def test_database(python_cmd):
    """Test database functionality"""
    print("\n🧪 Testing database...")
    
    try:
        result = subprocess.run([python_cmd, 'test_db.py'], 
                              capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✅ Database tests passed!")
            return True
        else:
            print("❌ Database tests failed!")
            print("Error:", result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error testing database: {e}")
        return False

def run_application(python_cmd):
    """Run the main application"""
    print("\n🚀 Starting Gym Management System...")
    print("=" * 60)
    print("🔑 Login Information:")
    print("   Username: admin")
    print("   Password: admin123")
    print("=" * 60)
    print("Note: If you see warning messages, ignore them and continue using the program")
    print("")
    
    time.sleep(2)  # Give user time to read the login info
    
    try:
        print("Starting application...")
        subprocess.run([python_cmd, 'app.py'])
        
    except KeyboardInterrupt:
        print("\n\n👋 Application closed by user")
        
    except Exception as e:
        print(f"❌ Error running application: {e}")
        print("Trying alternative method...")
        
        try:
            subprocess.run([python_cmd, 'run_gym_app.py', '--virtual'])
        except KeyboardInterrupt:
            print("\n\n👋 Application closed by user")
        except Exception as e2:
            print(f"❌ Alternative method also failed: {e2}")

def main():
    """Main function"""
    print_banner()
    
    print("Welcome to the Gym Management System - Fixed Version!")
    print("This script will help you run the application easily.")
    print("=" * 60)
    
    # Check Python
    python_cmd = check_python()
    if not python_cmd:
        print("\n❌ Please install Python 3 first!")
        print("Download from: https://www.python.org/")
        print("Make sure to add Python to PATH during installation")
        input("\nPress Enter to exit...")
        return
    
    # Install packages
    if not install_packages(python_cmd):
        print("\n❌ Failed to install required packages!")
        input("\nPress Enter to exit...")
        return
    
    # Test database
    if not test_database(python_cmd):
        print("\n⚠️  Database tests failed, but continuing anyway...")
        try:
            response = input("Do you want to continue? (y/n): ").lower()
            if response != 'y':
                return
        except:
            return
    
    # Run application
    run_application(python_cmd)
    
    print("\n🎉 Thank you for using Gym Management System!")
    print("For any questions or issues, please contact support")

if __name__ == "__main__":
    main()