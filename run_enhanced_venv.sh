#!/bin/bash
# Enhanced Gym Management System Runner with Virtual Environment

echo "🏋️‍♂️  Starting Enhanced Gym Management System..."
echo "🎨  Modern UI/UX Design with Colors and Shapes"
echo "✨  Enhanced Visual Experience"
echo "=" * 50

# Check if virtual environment exists
if [ ! -d "venv_enhanced" ]; then
    echo "❌ Virtual environment not found. Please run setup_enhanced.sh first."
    exit 1
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv_enhanced/bin/activate

# Run the application
echo "🚀 Starting application..."
echo "🔐 Login credentials:"
echo "   Username: admin"
echo "   Password: admin123"
echo "=" * 50

python app_enhanced.py