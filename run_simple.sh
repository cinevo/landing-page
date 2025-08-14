#!/bin/bash
# Simple runner script for beginners

echo "🎬 CINEVO - Simple Version Runner"
echo "================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python first."
    exit 1
fi

# Check if requests is installed
python3 -c "import requests" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📦 Installing required package..."
    pip3 install requests
fi

# Run the simple version
echo "🚀 Starting Cinevo..."
python3 cinevo_simple.py
