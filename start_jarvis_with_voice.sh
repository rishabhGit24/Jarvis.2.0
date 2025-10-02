#!/bin/bash
# Quick Start Script for Jarvis with Natural Voice
# This ensures the virtual environment is activated for gTTS support

echo "🤖 Starting JARVIS with Natural UK Female Voice..."
echo ""

# Navigate to project directory
cd "$(dirname "$0")"

# Activate virtual environment
if [ -d "jarvis_env" ]; then
    echo "✅ Activating jarvis_env virtual environment..."
    source jarvis_env/bin/activate
elif [ -d "venv" ]; then
    echo "✅ Activating venv virtual environment..."
    source venv/bin/activate
else
    echo "⚠️  Warning: No virtual environment found!"
    echo "   The natural gTTS voice may not work."
    echo "   You might hear a robotic voice instead."
    echo ""
fi

# Check if gTTS is installed
python3 -c "import gtts" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ gTTS is installed - Natural voice ready!"
else
    echo "❌ gTTS not found - Installing..."
    pip install gtts
fi

echo ""
echo "🎭 Voice: English (UK) - Female (Natural, NOT robotic)"
echo "⚡ Fast response mode enabled"
echo ""
echo "Starting Jarvis now..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Run Jarvis
python3 jarvis.py

