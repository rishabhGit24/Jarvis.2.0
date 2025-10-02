#!/bin/bash
# Start JARVIS LOCAL - Clean and Fast!

echo "========================================"
echo " 🚀 Starting JARVIS LOCAL MODE"
echo " ⚡ NO Gemini | LOCAL Only | INSTANT"
echo "========================================"
echo ""

cd /Users/rishabhbharadwajr/Desktop/Misc/proj

# Check if we're in a virtual environment
if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "Activating environment..."
    source jarvis_env/bin/activate 2>/dev/null || source venv/bin/activate 2>/dev/null || echo "⚠️  No venv found, using system Python"
    echo ""
fi

# Check dependencies
echo "Checking dependencies..."
python -c "import fuzzywuzzy" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing missing dependencies..."
    pip install fuzzywuzzy python-Levenshtein -q
    echo "✅ Dependencies installed"
else
    echo "✅ Dependencies OK"
fi
echo ""

# Run JARVIS
echo "Starting JARVIS..."
echo "========================================"
echo ""

python jarvis_local_simple.py

echo ""
echo "========================================"
echo " 👋 JARVIS Terminated"
echo "========================================"

