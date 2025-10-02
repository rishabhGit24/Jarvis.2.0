#!/bin/bash
# Quick test to verify wit is working

cd /Users/rishabhbharadwajr/Desktop/Misc/proj
source jarvis_env/bin/activate

echo "================================================================================"
echo " 🎭 QUICK WIT TEST"
echo "================================================================================"
echo ""

python3 -c "
from jarvis_brain import JarvisBrain
print('🧠 Testing Brain Wit:')
print()
brain = JarvisBrain()

queries = [
    'Hello Jarvis',
    'Are you smart?',
    'What time is it?'
]

for q in queries:
    print(f'You: {q}')
    r = brain.process_command(q)
    print(f'JARVIS: {r}')
    print()
" 2>&1 | grep -v "LAYERED AI\|LAYER 1\|FALLBACK\|process_command\|Processing\|Transitioning\|⠋\|⠙\|⠹\|⠸\|⠼\|⠴\|⠦\|⠧\|⠇\|⠏\|━\|╸\|⚡" | head -30

echo "================================================================================"
echo " ✅ If you see witty responses above, personality is WORKING!"
echo "================================================================================"

