#!/bin/bash

# JARVIS MCU Personality - Quick Start Script
# This script runs JARVIS with FULL wit, sarcasm, and humor!

clear

echo "================================================================================"
echo " 🎭 STARTING JARVIS - MCU Iron Man Edition"
echo " With FULL Wit, Sarcasm, and Humor!"
echo "================================================================================"
echo ""

# Navigate to project directory
cd /Users/rishabhbharadwajr/Desktop/Misc/proj

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source jarvis_env/bin/activate

# Verify configuration
echo "📊 Verifying personality configuration..."
python3 -c "
import config
assert config.BANTER_MODE == True, 'Banter mode must be enabled!'
assert config.WIT_LEVEL == 'sarcastic', 'Wit level must be sarcastic!'
assert config.PERSONALITY_ENGINE_ENABLED == True, 'Personality engine must be enabled!'
print('   ✅ Banter Mode: ACTIVE')
print('   ✅ Wit Level: SARCASTIC (Maximum!)')
print('   ✅ Personality Engine: ACTIVE')
"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Configuration error! Check config.py"
    exit 1
fi

echo ""
echo "================================================================================"
echo " 🚀 JARVIS is ready!"
echo "================================================================================"
echo ""
echo "Choose your interface:"
echo ""
echo "  1) Enhanced Main (Full features)"
echo "  2) Simple Mode (Clean interface)"
echo "  3) Classic JARVIS (Original)"
echo "  4) Run Tests First"
echo ""
read -p "Enter your choice (1-4): " choice

echo ""

case $choice in
    1)
        echo "🚀 Starting Enhanced JARVIS..."
        echo ""
        python jarvis_enhanced_main.py
        ;;
    2)
        echo "🚀 Starting Simple JARVIS..."
        echo ""
        python jarvis_simple.py
        ;;
    3)
        echo "🚀 Starting Classic JARVIS..."
        echo ""
        python jarvis.py
        ;;
    4)
        echo "🧪 Running personality tests..."
        echo ""
        python test_jarvis_full_personality.py
        echo ""
        echo "Tests complete! Rerun this script to start JARVIS."
        ;;
    *)
        echo "❌ Invalid choice. Exiting."
        exit 1
        ;;
esac

echo ""
echo "================================================================================"
echo " 👋 JARVIS session ended"
echo "================================================================================"

