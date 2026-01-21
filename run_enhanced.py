#!/usr/bin/env python3
"""
Enhanced Gym Management System Runner
A modern, visually appealing version of the gym management system.
"""

import subprocess
import sys
import os

def main():
    """Run the enhanced gym management system."""
    print("🏋️‍♂️  Starting Enhanced Gym Management System...")
    print("🎨  Modern UI/UX Design with Colors and Shapes")
    print("✨  Enhanced Visual Experience")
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