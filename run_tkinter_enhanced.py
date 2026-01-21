#!/usr/bin/env python3
"""
Enhanced Gym Management System - Tkinter Version Runner
Modern UI/UX Design with Colors and Shapes
Uses Tkinter (built-in with Python) instead of PyQt5
"""

import subprocess
import sys
import os

def main():
    """Run the enhanced gym management system."""
    print("🏋️‍♂️  Starting Enhanced Gym Management System...")
    print("🎨  Modern UI/UX Design with Colors and Shapes")
    print("✨  Enhanced Visual Experience")
    print("📱 Using Tkinter (built-in with Python)")
    print("=" * 50)
    print("🔐 Login credentials:")
    print("   Username: admin")
    print("   Password: admin123")
    print("=" * 50)
    
    try:
        # Run the enhanced Tkinter application
        subprocess.run([sys.executable, "app_tkinter_enhanced.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running the application: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
        sys.exit(0)

if __name__ == "__main__":
    main()