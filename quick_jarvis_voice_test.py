#!/usr/bin/env python3
"""
Quick JARVIS Voice Test with Realistic Google TTS
"""
import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

from jarvis_voice import JarvisVoice
import config

print("="*70)
print(" 🤖 JARVIS Integrated Voice Test")
print("="*70)
print()

print("✅ Configuration:")
print(f"   Advanced Voice: {config.USE_ADVANCED_VOICE}")
print(f"   Engine: {config.ADVANCED_VOICE_ENGINE}")
print(f"   Voice: {config.ADVANCED_VOICE_DESCRIPTION}")
print(f"   Slow Mode: {config.GTTS_SLOW}")
print()

# Initialize JARVIS voice (this is what jarvis_enhanced_main.py uses)
print("🎤 Initializing JARVIS voice system...")
voice = JarvisVoice()
print()

# Test with realistic voice
test_phrases = [
    "Good afternoon, Mr. Bharadwaj Sir. All systems operational.",
    "I am now using high-quality Google Text to Speech.",
    "The voice quality is significantly improved.",
    "Ready for your commands, sir."
]

print("🔊 Testing realistic voice output:")
print()

for i, phrase in enumerate(test_phrases, 1):
    print(f"{i}. {phrase}")
    voice.speak(phrase)
    print()

print("="*70)
print("✅ Voice Integration Test Completed!")
print()
print("If you heard clear, natural speech, the realistic voice is working! ✅")
print()
print("Now run: python jarvis_enhanced_main.py")
print("JARVIS will use this high-quality voice!")

