#!/bin/bash

# Enhanced JARVIS Startup Script
# Starts the enhanced JARVIS system with all new components

echo "🚀 Starting Enhanced JARVIS System..."
echo "=================================="

# Check if virtual environment exists
if [ ! -d "jarvis_env" ]; then
    echo "❌ Virtual environment not found. Creating one..."
    python3 -m venv jarvis_env
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source jarvis_env/bin/activate

# Install/update dependencies
echo "📦 Installing/updating dependencies..."
pip install -r requirements.txt

# Check for required API keys
echo "🔑 Checking API keys..."
if [ -z "$GEMINI_API_KEY" ]; then
    echo "⚠️  GEMINI_API_KEY not set. Using default key from config."
fi

# Start Enhanced JARVIS
echo "🎯 Starting Enhanced JARVIS..."
echo "=================================="
python jarvis_enhanced_main.py

echo "👋 Enhanced JARVIS System terminated."
