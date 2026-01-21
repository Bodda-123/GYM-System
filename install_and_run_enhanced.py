#!/usr/bin/env python3
"""
Enhanced Gym Management System - Installation and Runner
Modern UI/UX Design with Colors and Shapes
"""

import subprocess
import sys
import os

def install_packages():
    """Install required packages."""
    print("📦 Installing required packages...")
    packages = [
        "PyQt5",
        "matplotlib"
    ]
    
    for package in packages:
        try:
            print(f"  Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"  ✅ {package} installed successfully")
        except subprocess.CalledProcessError:
            print(f"  ❌ Failed to install {package}")
            return False
    
    print("✅ All packages installed successfully!")
    return True

def main():
    """Main function to install and run the enhanced application."""
    print("🏋️‍♂️  Enhanced Gym Management System")
    print("🎨  Modern UI/UX Design with Colors and Shapes")
    print("✨  Enhanced Visual Experience")
    print("=" * 50)
    
    # Install packages
    if not install_packages():
        print("❌ Failed to install required packages")
        sys.exit(1)
    
    print("\n🚀 Starting Enhanced Gym Management System...")
    print("Login credentials:")
    print("  Username: admin")
    print("  Password: admin123")
    print("=" * 50)
    
    try:
        # Run the enhanced application
        subprocess.run([sys.executable, "app_enhanced.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running the application: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
        sys.exit(0)

if __name__ == "__main__":
    main()