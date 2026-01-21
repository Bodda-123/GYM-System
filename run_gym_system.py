#!/usr/bin/env python3
"""
Enhanced Gym Management System - Fixed Runner
Works without PyQt5 by using Tkinter as fallback
"""

import subprocess
import sys
import os

def install_pyqt5():
    """Try to install PyQt5."""
    print("📦 Trying to install PyQt5...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "PyQt5", "--user"])
        print("✅ PyQt5 installed successfully!")
        return True
    except:
        print("❌ Failed to install PyQt5")
        return False

def check_pyqt5():
    """Check if PyQt5 is available."""
    try:
        import PyQt5
        return True
    except ImportError:
        return False

def run_enhanced_version():
    """Run the enhanced version if PyQt5 is available."""
    print("🚀 Running Enhanced Gym Management System...")
    print("🎨 Modern UI/UX Design with Colors and Shapes")
    print("✨ Enhanced Visual Experience")
    print("=" * 50)
    
    try:
        # Run the enhanced application
        subprocess.run([sys.executable, "app_enhanced.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running the enhanced application: {e}")
        return False
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
        return True

def run_original_version():
    """Run the original version as fallback."""
    print("\n🔄 Running Original Gym Management System...")
    print("(Enhanced version requires PyQt5)")
    print("=" * 50)
    
    try:
        # Run the original application
        subprocess.run([sys.executable, "app_complete.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running the original application: {e}")
        return False
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
        return True

def main():
    """Main function to run the gym management system."""
    print("🏋️‍♂️  Gym Management System")
    print("=" * 50)
    
    # Try to install PyQt5 if not available
    if not check_pyqt5():
        print("📦 PyQt5 not found. Attempting to install...")
        if not install_pyqt5():
            print("⚠️  Could not install PyQt5. Running original version instead.")
            return run_original_version()
    
    # Run enhanced version if PyQt5 is available
    if check_pyqt5():
        print("✅ PyQt5 is available. Running enhanced version...")
        return run_enhanced_version()
    else:
        print("⚠️  PyQt5 still not available. Running original version...")
        return run_original_version()

if __name__ == "__main__":
    main()