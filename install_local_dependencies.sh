#!/bin/bash
# Install LOCAL personality engine dependencies
# NO cloud APIs needed - pure local processing!

echo "=================================="
echo " 🚀 Installing LOCAL Dependencies"
echo " ⚡ ULTRA FAST - NO CLOUD APIs!"
echo "=================================="
echo ""

# Install fuzzywuzzy and speed optimization
pip install fuzzywuzzy>=0.18.0
pip install python-Levenshtein>=0.21.0

echo ""
echo "=================================="
echo " ✅ Installation Complete!"
echo " 🎯 Local Models Ready!"
echo "=================================="
echo ""
echo "Run test with:"
echo "  python test_jarvis_wit_sarcasm.py"
echo ""

