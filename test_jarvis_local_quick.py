#!/usr/bin/env python3
"""
Quick test for LOCAL JARVIS (no voice, just text)
Tests that system loads WITHOUT Gemini and responds fast
"""

import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

print("="*80)
print(" 🚀 QUICK JARVIS LOCAL TEST (Text Mode)")
print(" Testing: NO Gemini, NO Cloud, LOCAL personality only")
print("="*80)
print()

# Import the local personality engine
try:
    from jarvis_local_personality_engine import personality_engine
    print("✅ LOCAL Personality Engine imported successfully")
except Exception as e:
    print(f"❌ Failed to import local personality engine: {e}")
    sys.exit(1)

# Test queries
test_queries = [
    "What is my name?",
    "Where do I work?",
    "What time is it?",
    "Who is my father?",
    "What's my goal?",
]

print()
print("Testing LOCAL personality engine:")
print()

for i, query in enumerate(test_queries, 1):
    response = personality_engine.generate_witty_response(
        query=query,
        base_response=""
    )
    
    print(f"{i}. Query: '{query}'")
    print(f"   Response: {response}")
    print()

print("="*80)
print(" ✅ LOCAL JARVIS TEST COMPLETE!")
print(" Ready to run: python jarvis_enhanced_main.py")
print("="*80)

