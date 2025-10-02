"""
Generate Additional Voice Samples for JARVIS
Creates more complete phrases by combining existing recordings
"""

import os
import json
import random
from pathlib import Path
import pygame
import time

class VoiceSampleGenerator:
    def __init__(self):
        self.recordings_dir = "voice_recordings"
        self.model_dir = "custom_tts_model"
        self.voice_mapping = {}
        self.load_voice_mapping()
        
        # Initialize pygame for audio playback
        pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
        
        print("🎤 Voice Sample Generator initialized")
    
    def load_voice_mapping(self):
        """Load existing voice mapping"""
        try:
            mapping_path = os.path.join(self.model_dir, 'voice_mapping.json')
            if os.path.exists(mapping_path):
                with open(mapping_path, 'r') as f:
                    self.voice_mapping = json.load(f)
                print(f"✅ Loaded {len(self.voice_mapping)} existing voice samples")
        except Exception as e:
            print(f"⚠️  Error loading voice mapping: {e}")
    
    def play_audio(self, audio_path: str):
        """Play audio file"""
        try:
            if os.path.exists(audio_path):
                pygame.mixer.music.load(audio_path)
                pygame.mixer.music.play()
                while pygame.mixer.music.get_busy():
                    time.sleep(0.1)
                return True
        except Exception as e:
            print(f"Error playing audio: {e}")
        return False
    
    def create_combined_phrases(self):
        """Create additional phrases by combining existing recordings"""
        
        # Define phrase combinations that JARVIS commonly uses
        additional_phrases = [
            # Complete time responses
            "The current time is 12:00 PM",
            "The current time is 3:30 PM", 
            "The current time is 9:15 AM",
            "The current time is 6:45 PM",
            
            # Complete date responses
            "Today is Monday, January 1st, 2024",
            "Today is Tuesday, February 15th, 2024",
            "Today is Wednesday, March 20th, 2024",
            "Today is Thursday, April 10th, 2024",
            "Today is Friday, May 25th, 2024",
            "Today is Saturday, June 30th, 2024",
            "Today is Sunday, July 14th, 2024",
            
            # Complete day responses
            "Today is Monday",
            "Today is Tuesday", 
            "Today is Wednesday",
            "Today is Thursday",
            "Today is Friday",
            "Today is Saturday",
            "Today is Sunday",
            
            # Complete month responses
            "It is January",
            "It is February",
            "It is March",
            "It is April",
            "It is May",
            "It is June",
            "It is July",
            "It is August",
            "It is September",
            "It is October",
            "It is November",
            "It is December",
            
            # Complete year responses
            "It is 2024",
            "It is 2025",
            
            # JARVIS personality phrases
            "My ambitious Sir, I acknowledge your query. The current time is 12:00 PM",
            "My ambitious Sir, I acknowledge your query. Today is Monday",
            "My ambitious Sir, I acknowledge your query. It is January",
            "My ambitious Sir, I acknowledge your query. It is 2024",
            
            # System status phrases
            "All systems operational and ready to assist",
            "System status: operational and functioning normally",
            "Ready to assist you with your requests",
            "All components functioning normally and efficiently",
            
            # Processing phrases
            "Processing your request with precision",
            "Analyzing the data and calculating results",
            "Working on your request with advanced algorithms",
            "Calculating the results with maximum accuracy",
            
            # Error handling phrases
            "I apologize for the inconvenience, let me try a different approach",
            "I'm experiencing technical difficulties, please try again",
            "Let me try a different approach to solve this",
            "Please try again, I'm working to resolve this issue",
            
            # Greeting combinations
            "Good morning, Sir. All systems operational",
            "Good afternoon, Mr. Bharadwaj. Ready to assist you",
            "Good evening, Sir. At your service, as always",
            "Hello, Sir. How may I assist you today?",
            
            # Acknowledgment combinations
            "Certainly, Mr. Bharadwaj Sir. I understand your request",
            "Naturally, Mr. Bharadwaj. Processing with precision",
            "Of course, Sir. I'm analyzing the data now",
            "I understand your request completely, Sir",
            
            # JARVIS signature phrases
            "Your Mercedes awaits such brilliance, Sir",
            "Perfection is rather effortless for me, Mr. Bharadwaj",
            "An intriguing query, Sir. Let me process this",
            "My sophisticated algorithms are working on this",
        ]
        
        print(f"📝 Generated {len(additional_phrases)} additional phrases")
        return additional_phrases
    
    def record_additional_phrases(self):
        """Record the additional phrases"""
        additional_phrases = self.create_combined_phrases()
        
        print("\n🎯 Recording Additional Voice Samples")
        print("=" * 50)
        print("Instructions:")
        print("1. Read each phrase clearly and naturally")
        print("2. Press Enter to start recording")
        print("3. Speak the complete phrase")
        print("4. Press Enter again to stop recording")
        print("5. These phrases will improve JARVIS's voice coverage")
        print("=" * 50)
        
        recorded_files = []
        start_index = len(self.voice_mapping)
        
        for i, phrase in enumerate(additional_phrases):
            print(f"\n📝 Additional Phrase {i+1}/{len(additional_phrases)}")
            print(f"Text: '{phrase}'")
            print("Press Enter to start recording...")
            input()
            
            # Use the existing recording system
            from voice_recording_setup import VoiceRecorder
            recorder = VoiceRecorder()
            
            # Start recording
            recorder.start_recording(start_index + i)
            
            # Save recording
            filepath = recorder.save_recording(phrase, start_index + i)
            recorded_files.append(filepath)
            
            print(f"✅ Recorded additional phrase {i+1}")
            
            # Ask if user wants to continue
            if i < len(additional_phrases) - 1:
                continue_recording = input("Continue to next phrase? (y/n): ").lower()
                if continue_recording != 'y':
                    print("Recording session paused.")
                    break
        
        print(f"\n🎉 Additional recording session complete!")
        print(f"📁 Total additional files recorded: {len(recorded_files)}")
        
        return recorded_files
    
    def update_voice_mapping(self):
        """Update the voice mapping with new recordings"""
        try:
            # Reload the voice mapping to include new recordings
            mapping_path = os.path.join(self.model_dir, 'voice_mapping.json')
            if os.path.exists(mapping_path):
                with open(mapping_path, 'r') as f:
                    self.voice_mapping = json.load(f)
                
                print(f"✅ Updated voice mapping with {len(self.voice_mapping)} total samples")
                return True
        except Exception as e:
            print(f"❌ Error updating voice mapping: {e}")
            return False
    
    def test_improved_voice(self):
        """Test the improved voice system"""
        print("\n🎤 Testing Improved Voice System")
        print("=" * 40)
        
        test_phrases = [
            "The current time is 12:00 PM",
            "Today is Monday",
            "It is January",
            "It is 2024",
            "All systems operational",
            "Processing your request",
        ]
        
        for phrase in test_phrases:
            print(f"Testing: {phrase}")
            audio_path = self.voice_mapping.get(phrase)
            if audio_path and os.path.exists(audio_path):
                print("✅ Found matching audio")
                self.play_audio(audio_path)
            else:
                print("❌ No matching audio found")
            time.sleep(1)
        
        print("🎉 Voice testing complete!")

def main():
    """Main function"""
    generator = VoiceSampleGenerator()
    
    print("🎤 JARVIS Additional Voice Sample Generator")
    print("This will create more complete phrases for better voice coverage")
    
    proceed = input("\nReady to record additional phrases? (y/n): ").lower()
    if proceed == 'y':
        recorded_files = generator.record_additional_phrases()
        
        if recorded_files:
            # Update voice mapping
            generator.update_voice_mapping()
            
            # Test improved voice
            generator.test_improved_voice()
            
            print("\n🎯 Next Steps:")
            print("1. Retrain the TTS model with new recordings")
            print("2. Test JARVIS with improved voice coverage")
            print("3. Fine-tune as needed")
        else:
            print("No additional recordings were made.")
    else:
        print("Additional recording cancelled.")

if __name__ == "__main__":
    main()
