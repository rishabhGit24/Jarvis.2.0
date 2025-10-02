#!/usr/bin/env python3
"""
Test TTS (Text-to-Speech) and STT (Speech-to-Text)
"""
import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

from jarvis_voice import JarvisVoice
import config

print("="*70)
print(" JARVIS Voice Test (TTS + STT)")
print("="*70)
print()

# Initialize voice system
print("🎤 Initializing voice system...")
voice = JarvisVoice()
print("✅ Voice system initialized!")
print()

# Test TTS (Text-to-Speech)
print("🔊 Testing TTS (Text-to-Speech)...")
print("   This will speak out loud...")
voice.speak("Hello Mr. Bharadwaj Sir. This is JARVIS testing text to speech at a slower rate.")
print("✅ TTS test completed!")
print()

# Test STT (Speech-to-Text)
print("🎙️  Testing STT (Speech-to-Text)...")
print("   Please speak after the beep...")
print("   Say something like: 'What time is it?'")
print()

try:
    user_input = voice.listen_once(timeout=5)
    if user_input:
        print(f"✅ You said: '{user_input}'")
        print()
        print("🔊 JARVIS will now respond...")
        response = f"I heard you say: {user_input}"
        voice.speak(response)
        print(f"✅ Response: {response}")
    else:
        print("⚠️  No speech detected or couldn't understand")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("="*70)
print("✅ Voice test completed!")
print()
print("If you heard JARVIS speak: TTS is working ✅")
print("If JARVIS understood you: STT is working ✅")

