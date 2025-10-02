#!/usr/bin/env python3
"""
JARVIS LOCAL - Simple Version
NO Cloud APIs, NO Gemini, INSTANT Responses
With STT (Speech-to-Text) and TTS (Text-to-Speech)
"""

import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

import warnings
warnings.filterwarnings('ignore')

from jarvis_local_personality_engine import personality_engine
from jarvis_voice import JarvisVoice
import config

print("="*80)
print(" 🚀 JARVIS LOCAL MODE")
print(" ⚡ NO Cloud APIs | INSTANT Responses | LOCAL Processing")
print("="*80)
print()

# Initialize voice system
print("Initializing voice system...")
voice = JarvisVoice()
print("✅ Voice system ready (STT + TTS)")
print()

# Greeting
greeting = personality_engine.get_contextual_greeting()
print(greeting)
voice.speak(greeting)
print()

print("🎤 Ready for commands! Say 'exit' or 'quit' to stop.")
print("="*80)
print()

# Main loop
while True:
    try:
        print("\n🎤 Listening...")
        
        # Get speech input (STT)
        user_input = voice.listen()
        
        if not user_input or user_input == "None":
            continue
        
        print(f"You said: {user_input}")
        
        # Check for exit commands
        if any(word in user_input.lower() for word in ['exit', 'quit', 'goodbye', 'stop']):
            farewell = "Goodbye, Mr. Bharadwaj. Until next time, Sir."
            print(farewell)
            voice.speak(farewell)
            break
        
        # Process with LOCAL personality engine (INSTANT!)
        response = personality_engine.generate_witty_response(
            query=user_input,
            base_response=""
        )
        
        if not response:
            response = "I'm not quite sure how to help with that, Sir."
        
        # Speak response (TTS)
        print(f"\n🤖 JARVIS: {response}")
        voice.speak(response)
        
    except KeyboardInterrupt:
        print("\n\n🛑 Interrupted by user")
        break
    except Exception as e:
        print(f"\n❌ Error: {e}")
        continue

print("\n👋 JARVIS LOCAL MODE terminated")
print("="*80)

