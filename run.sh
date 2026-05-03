#!/bin/bash
# Quick start script for Linux/Mac
# AI-Powered Hand Gesture Recognition System

echo "========================================"
echo "AI Gesture Recognition System"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo ""

# Check if requirements are installed
python -c "import cv2" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    echo ""
fi

# Run the application
echo "Starting application..."
echo ""
python main.py

# Deactivate on exit
deactivate
