
"""
JARVIS Custom Voice Integration
Uses your recorded voice for TTS
"""

import os
import json
import random
import torchaudio
import pygame
from pathlib import Path
from typing import Optional

class CustomVoiceTTS:
    def __init__(self):
        self.model_dir = "custom_tts_model"
        self.voice_mapping = {}
        self.voice_profile = {}
        self.load_voice_data()
        
        # Initialize pygame for audio playback
        pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
        
        print("✅ Custom Voice TTS initialized")
    
    def load_voice_data(self):
        """Load voice mapping and profile"""
        try:
            # Load voice mapping
            mapping_path = os.path.join(self.model_dir, 'voice_mapping.json')
            if os.path.exists(mapping_path):
                with open(mapping_path, 'r') as f:
                    self.voice_mapping = json.load(f)
            
            # Load voice profile
            profile_path = os.path.join(self.model_dir, 'voice_profile.json')
            if os.path.exists(profile_path):
                with open(profile_path, 'r') as f:
                    self.voice_profile = json.load(f)
            
            print(f"✅ Loaded {len(self.voice_mapping)} voice samples")
            
        except Exception as e:
            print(f"⚠️  Error loading voice data: {e}")
    
    def find_best_match(self, text: str) -> Optional[str]:
        """Find the best matching voice sample for the given text"""
        text_lower = text.lower()
        
        # Direct match
        if text in self.voice_mapping:
            return self.voice_mapping[text]
        
        # Partial match
        best_match = None
        best_score = 0
        
        for phrase, audio_path in self.voice_mapping.items():
            phrase_lower = phrase.lower()
            
            # Calculate similarity score
            score = 0
            words = text_lower.split()
            phrase_words = phrase_lower.split()
            
            for word in words:
                if word in phrase_words:
                    score += 1
            
            if score > best_score:
                best_score = score
                best_match = audio_path
        
        return best_match
    
    def speak(self, text: str):
        """Speak the given text using your custom voice"""
        try:
            # Find best matching audio
            audio_path = self.find_best_match(text)
            
            if audio_path and os.path.exists(audio_path):
                # Load and play audio
                pygame.mixer.music.load(audio_path)
                pygame.mixer.music.play()
                
                # Wait for playback to complete
                while pygame.mixer.music.get_busy():
                    pygame.time.wait(100)
                
                print(f"🔊 Spoke: {text}")
                return True
            else:
                print(f"⚠️  No voice sample found for: {text}")
                return False
                
        except Exception as e:
            print(f"❌ Error speaking: {e}")
            return False
    
    def is_available(self) -> bool:
        """Check if custom voice is available"""
        return len(self.voice_mapping) > 0

# Global instance
custom_voice_tts = CustomVoiceTTS()
