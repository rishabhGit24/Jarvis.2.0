#!/usr/bin/env python3
"""
Quick TTS Demo - Shows that Text-to-Speech is working
Type text and hear JARVIS speak!
"""
import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

from jarvis_voice import JarvisVoice
import config

print("="*70)
print(" JARVIS TTS (Text-to-Speech) Demo")
print("="*70)
print()
print(f"✅ Voice Rate: {config.VOICE_RATE} words/minute")
print(f"✅ Voice Accent: {config.VOICE_ACCENT}")
print()

# Initialize voice
print("🎤 Initializing voice system...")
voice = JarvisVoice()
print("✅ Voice initialized!")
print()

# Demo phrases
phrases = [
    "Good afternoon, Mr. Bharadwaj Sir. JARVIS at your service.",
    "The current time is 1:30 PM.",
    "All systems are operational, sir.",
    "Would you like me to proceed with the analysis?"
]

print("🔊 JARVIS will now speak these phrases:")
print()

for i, phrase in enumerate(phrases, 1):
    print(f"{i}. {phrase}")
    voice.speak(phrase)
    print()

print("="*70)
print("✅ TTS Demo completed!")
print()
print("Did you hear JARVIS speak? If yes, TTS is working! ✅")
print()
print("Note: Voice speed is ~200 wpm due to macOS minimum")
print("      For slower speed, use: python jarvis_slow_voice.py")

