#!/bin/bash
# Verify all fixes are working

cd /Users/rishabhbharadwajr/Desktop/Misc/proj
source jarvis_env/bin/activate

echo "================================================================================"
echo " 🔍 VERIFICATION - ALL FIXES"
echo "================================================================================"
echo ""

echo "1️⃣  Testing Import (No errors expected)..."
python -c "
from jarvis_enhanced_main import JarvisEnhancedMain
print('   ✅ jarvis_enhanced_main.py imports successfully!')
" 2>&1 | grep -E "✅|❌|Error" | tail -1

echo ""
echo "2️⃣  Testing Brain Personality..."
python -c "
from jarvis_brain import JarvisBrain
brain = JarvisBrain()
response = brain.process_command('Are you smart?')
if 'bharadwaj' in response.lower() or 'sir' in response.lower():
    print('   ✅ Brain has PERSONALITY!')
else:
    print('   ⚠️  Personality may be missing')
" 2>&1 | grep -E "✅|⚠️" | tail -1

echo ""
echo "3️⃣  Testing Configuration..."
python -c "
import config
if config.BANTER_MODE and config.WIT_LEVEL == 'sarcastic' and config.PERSONALITY_ENGINE_ENABLED:
    print('   ✅ Configuration is PERFECT!')
else:
    print('   ⚠️  Configuration needs adjustment')
" 2>&1 | grep -E "✅|⚠️"

echo ""
echo "================================================================================"
echo " 🎉 VERIFICATION COMPLETE"
echo "================================================================================"
echo ""
echo "If all checks show ✅, your JARVIS is ready with full personality!"
echo ""
echo "Start JARVIS:"
echo "   ./START_JARVIS_WITH_PERSONALITY.sh"
echo ""

