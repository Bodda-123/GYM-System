#!/usr/bin/env python3
"""
Script to run the Gym Management System with a virtual display.
This is useful for headless environments or containers.
"""

import os
import sys
import subprocess
import time

def check_xvfb():
    """Check if Xvfb is available."""
    try:
        result = subprocess.run(['which', 'Xvfb'], capture_output=True, text=True)
        return result.returncode == 0
    except:
        return False

def run_with_virtual_display():
    """Run the application with a virtual display."""
    if not check_xvfb():
        print("Xvfb is not available. Installing...")
        try:
            subprocess.run(['apt', 'update'], check=True)
            subprocess.run(['apt', 'install', '-y', 'xvfb'], check=True)
            print("Xvfb installed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"Failed to install Xvfb: {e}")
            print("Please install Xvfb manually: sudo apt install xvfb")
            return False
    
    # Start virtual display
    display_num = 99
    xvfb_cmd = ['Xvfb', f':{display_num}', '-screen', '0', '1024x768x24', '-ac']
    
    try:
        xvfb_process = subprocess.Popen(xvfb_cmd)
        time.sleep(2)  # Give Xvfb time to start
        
        # Set display environment variable
        os.environ['DISPLAY'] = f':{display_num}'
        
        # Run the application
        print("Starting Gym Management System...")
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        
        from app import main
        main()
        
    except KeyboardInterrupt:
        print("\nShutting down...")
    except Exception as e:
        print(f"Error running application: {e}")
    finally:
        # Clean up
        if 'xvfb_process' in locals():
            xvfb_process.terminate()

def run_directly():
    """Try to run the application directly."""
    try:
        print("Starting Gym Management System...")
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        
        from app import main
        main()
    except Exception as e:
        print(f"Error running application: {e}")
        print("Trying with virtual display...")
        run_with_virtual_display()

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--virtual":
        run_with_virtual_display()
    else:
        run_directly()