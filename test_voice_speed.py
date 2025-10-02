#!/usr/bin/env python3
"""
Quick Voice Speed Test
Tests the new slower voice rate
"""
import sys
import config

print("="*70)
print(" JARVIS Voice Speed Test")
print("="*70)
print()
print(f"✅ Config VOICE_RATE is set to: {config.VOICE_RATE}")
print(f"✅ Config VOICE_VOLUME is set to: {config.VOICE_VOLUME}")
print()

try:
    from jarvis_voice import JarvisVoice
    
    print("🎤 Initializing voice system...")
    voice = JarvisVoice()
    
    print(f"🔊 Testing speech at rate {config.VOICE_RATE}...")
    print()
    
    test_phrases = [
        "Hello Mr. Bharadwaj Sir, testing the new slower voice speed.",
        "This should be noticeably slower and more deliberate.",
        "Every word should be clear and easy to understand."
    ]
    
    for i, phrase in enumerate(test_phrases, 1):
        print(f"{i}. Speaking: {phrase}")
        voice.speak(phrase)
        print()
    
    print("✅ Voice speed test completed!")
    print()
    print("If the speech was still too fast, edit config.py:")
    print(f"   VOICE_RATE = 80  (even slower)")
    print(f"   VOICE_RATE = 50  (very slow)")
    print()
    print("If it was too slow:")
    print(f"   VOICE_RATE = 120 (slightly faster)")
    print(f"   VOICE_RATE = 150 (moderate)")
    
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

