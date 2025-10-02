#!/usr/bin/env python3
"""
Test Realistic High-Quality Voice with Google TTS
"""
import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

import config
from jarvis_advanced_voice import AdvancedVoiceSystem

print("="*70)
print(" 🎤 JARVIS Realistic Voice Test (Google TTS)")
print("="*70)
print()

# Show configuration
print("✅ Voice Configuration:")
print(f"   Engine: {config.ADVANCED_VOICE_ENGINE}")
print(f"   Voice: {config.ADVANCED_VOICE_DESCRIPTION}")
print(f"   Language: {config.GTTS_LANG}")
print(f"   Accent: {config.GTTS_TLD}")
print(f"   Slow Mode: {config.GTTS_SLOW} (for clarity)")
print()

# Initialize voice system
print("🎭 Initializing advanced voice system...")
voice = AdvancedVoiceSystem()
print()

# Set to UK female voice
voice.set_voice('gtts', 'English (UK) - Female')
print()

# Test phrases
test_phrases = [
    "Good afternoon, Mr. Bharadwaj Sir. This is JARVIS speaking with a high-quality British accent.",
    "I am now using Google Text to Speech for much more natural and realistic voice output.",
    "The speech rate has been configured for clarity and understanding.",
    "How may I assist you today, sir?"
]

print("🔊 JARVIS will now speak with the new realistic voice:")
print()

for i, phrase in enumerate(test_phrases, 1):
    print(f"{i}. {phrase}")
    voice.speak(phrase)
    print()

print("="*70)
print("✅ Realistic Voice Test Completed!")
print()
print("Voice Options:")
print("  • UK Female: 'English (UK) - Female' (current)")
print("  • US Female: 'English (US) - Female'")
print("  • AU Female: 'English (AU) - Female'")
print()
print("To change, edit config.py → ADVANCED_VOICE_DESCRIPTION")
print("To adjust speed, edit config.py → GTTS_SLOW (True=slow, False=fast)")

