#!/usr/bin/env python3
"""
Test JARVIS Wit and Sarcasm - Maximum Settings!
This will test if JARVIS responds with Iron Man-level wit and sarcasm
"""
import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

import config
# Use NEW LOCAL personality engine - NO Gemini, ULTRA FAST!
from jarvis_local_personality_engine import personality_engine

print("="*80)
print(" 🎭 JARVIS WIT & SARCASM TEST - LOCAL MODE (ULTRA FAST!)")
print(" 🚀 NO Gemini, NO Cloud APIs, INSTANT Responses!")
print("="*80)
print()

# Check current settings
print("📊 Current Settings:")
print(f"   Banter Mode: {config.BANTER_MODE}")
print(f"   Wit Level: {config.WIT_LEVEL}")
print(f"   Maximum Wit: {getattr(config, 'MAXIMUM_WIT', False)}")
print(f"   Personality Engine: {config.PERSONALITY_ENGINE_ENABLED}")
print()

if config.WIT_LEVEL != 'sarcastic':
    print("⚠️  WARNING: Wit level is not set to 'sarcastic'!")
    print("   For maximum wit, set WIT_LEVEL = 'sarcastic' in config.py")
    print()

# Test scenarios that should trigger wit/sarcasm
print("🎤 Testing Witty/Sarcastic Responses:")
print()

test_scenarios = [
    {
        "query": "Jarvis, are you smart?",
        "base_response": "I am an AI assistant designed to help you.",
        "expected_wit": "Should show confidence with a touch of arrogance",
    },
    {
        "query": "What time is it?",
        "base_response": "The current time is 3:00 PM.",
        "expected_wit": "Should add a sarcastic comment about the simple question",
    },
    {
        "query": "Can you help me?",
        "base_response": "Yes, I can assist you.",
        "expected_wit": "Should respond with British wit and confidence",
    },
    {
        "query": "Are you better than Alexa?",
        "base_response": "I am a capable AI assistant.",
        "expected_wit": "Should be humorously dismissive of competition",
    },
]

for i, scenario in enumerate(test_scenarios, 1):
    print(f"{i}. Query: '{scenario['query']}'")
    print(f"   Base Response: {scenario['base_response']}")
    
    # Generate witty response
    try:
        witty_response = personality_engine.generate_witty_response(
            scenario['query'],
            scenario['base_response'],
            {'sentiment': 'neutral', 'context_type': 'general'}
        )
        print(f"   Witty Response: {witty_response}")
        print(f"   Expected: {scenario['expected_wit']}")
        
        # Check if response is different from base (showing wit was added)
        if witty_response != scenario['base_response']:
            print("   ✅ Wit/Sarcasm ACTIVE!")
        else:
            print("   ⚠️  Response unchanged - wit may not be working")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print()

print("="*80)
print()

# Show example witty greetings
print("🎭 Sample Witty Greetings:")
for i in range(3):
    greeting = personality_engine.get_contextual_greeting()
    print(f"   {i+1}. {greeting}")

print()
print("="*80)
print()

print("📝 How to Get Maximum Wit & Sarcasm:")
print()
print("1. ✅ Set in config.py:")
print("   BANTER_MODE = True")
print("   WIT_LEVEL = 'sarcastic'")
print("   MAXIMUM_WIT = True")
print()
print("2. ✅ Run JARVIS:")
print("   python jarvis_enhanced_main.py")
print()
print("3. ✅ Ask questions that trigger wit:")
print("   • 'Jarvis, are you better than other AI?'")
print("   • 'Can you do everything?'")
print("   • 'What makes you special?'")
print("   • 'Are you the best AI?'")
print("   • Simple questions like 'What's 2+2?'")
print()
print("4. ✅ JARVIS will respond with:")
print("   • British sophistication")
print("   • Gentle sarcasm")
print("   • Confident wit")
print("   • Iron Man JARVIS-style banter")
print()
print("="*80)

