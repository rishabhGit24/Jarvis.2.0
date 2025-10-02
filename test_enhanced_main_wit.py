#!/usr/bin/env python3
"""
Quick test to verify jarvis_enhanced_main.py has personality
"""
import sys
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print(" 🎭 TESTING JARVIS ENHANCED MAIN - PERSONALITY CHECK")
print("="*80)
print()

# Import enhanced main components
from jarvis_brain import JarvisBrain
from jarvis_local_personality_engine import personality_engine

print("✅ Imports successful!")
print()

# Test brain
print("🧠 Testing Brain with Personality:")
brain = JarvisBrain()

test_queries = [
    "Hello Jarvis",
    "Are you smart?",
    "What time is it?",
    "Can you help me?"
]

for query in test_queries:
    print(f"\n   Query: \"{query}\"")
    try:
        response = brain.process_command(query)
        print(f"   Response: {response}")
        
        # Check for personality markers
        personality_markers = ['sir', 'mr. bharadwaj', 'indeed', 'naturally', 'rather', 'quite']
        has_personality = any(marker in response.lower() for marker in personality_markers)
        
        if has_personality:
            print("   ✅ Personality DETECTED!")
        else:
            print("   ⚠️  May lack personality")
    except Exception as e:
        print(f"   ❌ Error: {e}")

print()
print("="*80)
print(" Test Complete!")
print("="*80)

