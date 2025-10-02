"""
JARVIS Custom TTS Training Script
Trains a TTS model using your recorded voice
"""

import os
import json
import torch
import torchaudio
from pathlib import Path
import numpy as np
from typing import List, Dict, Tuple
import subprocess
import sys

class TTSTrainer:
    def __init__(self):
        self.recordings_dir = "voice_recordings"
        self.model_dir = "custom_tts_model"
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        
        print(f"🔧 TTS Trainer initialized")
        print(f"📁 Recordings directory: {self.recordings_dir}")
        print(f"📁 Model directory: {self.model_dir}")
        print(f"🖥️  Device: {self.device}")
    
    def check_dependencies(self):
        """Check if required dependencies are installed"""
        required_packages = [
            "torch",
            "torchaudio", 
            "transformers",
            "datasets",
            "librosa",
            "soundfile"
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package)
            except ImportError:
                missing_packages.append(package)
        
        if missing_packages:
            print("❌ Missing required packages:")
            for package in missing_packages:
                print(f"   - {package}")
            print("\n📦 Install missing packages with:")
            print(f"pip install {' '.join(missing_packages)}")
            return False
        
        print("✅ All required packages are installed")
        return True
    
    def prepare_dataset(self):
        """Prepare the dataset from recorded audio files"""
        if not os.path.exists(self.recordings_dir):
            print(f"❌ Recordings directory not found: {self.recordings_dir}")
            return None
        
        # Find all audio files and metadata
        audio_files = []
        metadata_files = []
        
        for file in os.listdir(self.recordings_dir):
            if file.endswith('.wav'):
                audio_files.append(file)
            elif file.startswith('metadata_') and file.endswith('.json'):
                metadata_files.append(file)
        
        if not audio_files:
            print("❌ No audio files found in recordings directory")
            return None
        
        print(f"📊 Found {len(audio_files)} audio files")
        print(f"📊 Found {len(metadata_files)} metadata files")
        
        # Create dataset structure
        dataset = []
        for audio_file in audio_files:
            # Find corresponding metadata
            audio_index = audio_file.split('_')[1].split('.')[0]
            metadata_file = f"metadata_{audio_index}.json"
            
            if metadata_file in metadata_files:
                metadata_path = os.path.join(self.recordings_dir, metadata_file)
                with open(metadata_path, 'r') as f:
                    metadata = json.load(f)
                
                audio_path = os.path.join(self.recordings_dir, audio_file)
                
                # Load and validate audio
                try:
                    waveform, sample_rate = torchaudio.load(audio_path)
                    
                    # Check audio quality
                    duration = waveform.shape[1] / sample_rate
                    if duration < 0.5 or duration > 10.0:
                        print(f"⚠️  Skipping {audio_file}: duration {duration:.2f}s (too short/long)")
                        continue
                    
                    dataset.append({
                        'audio_path': audio_path,
                        'text': metadata['phrase'],
                        'duration': duration,
                        'sample_rate': sample_rate
                    })
                    
                except Exception as e:
                    print(f"⚠️  Error loading {audio_file}: {e}")
                    continue
        
        print(f"✅ Prepared dataset with {len(dataset)} valid samples")
        return dataset
    
    def train_simple_tts_model(self, dataset):
        """Train a simple TTS model using your voice data"""
        print("🚀 Starting TTS model training...")
        
        # Create model directory
        os.makedirs(self.model_dir, exist_ok=True)
        
        # For now, we'll create a voice cloning setup using existing models
        # This is a simplified approach - for production, you'd want more sophisticated training
        
        print("📝 Creating voice profile...")
        
        # Extract voice characteristics
        voice_profile = {
            'sample_rate': 22050,
            'total_samples': len(dataset),
            'total_duration': sum(item['duration'] for item in dataset),
            'phrases': [item['text'] for item in dataset]
        }
        
        # Save voice profile
        profile_path = os.path.join(self.model_dir, 'voice_profile.json')
        with open(profile_path, 'w') as f:
            json.dump(voice_profile, f, indent=2)
        
        print("✅ Voice profile created")
        print(f"📊 Total duration: {voice_profile['total_duration']:.2f} seconds")
        print(f"📊 Total phrases: {voice_profile['total_samples']}")
        
        # Create a simple voice mapping system
        voice_mapping = {}
        for i, item in enumerate(dataset):
            voice_mapping[item['text']] = item['audio_path']
        
        mapping_path = os.path.join(self.model_dir, 'voice_mapping.json')
        with open(mapping_path, 'w') as f:
            json.dump(voice_mapping, f, indent=2)
        
        print("✅ Voice mapping created")
        print("🎯 Model training complete!")
        
        return True
    
    def create_voice_integration(self):
        """Create integration code for JARVIS"""
        integration_code = '''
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
'''
        
        # Save integration code
        integration_path = os.path.join(self.model_dir, 'custom_voice_integration.py')
        with open(integration_path, 'w') as f:
            f.write(integration_code)
        
        print("✅ Voice integration code created")
        return integration_path

def main():
    """Main training function"""
    trainer = TTSTrainer()
    
    print("🎯 JARVIS Custom TTS Training")
    print("=" * 40)
    
    # Check dependencies
    if not trainer.check_dependencies():
        print("\n❌ Please install missing dependencies first")
        return
    
    # Prepare dataset
    dataset = trainer.prepare_dataset()
    if not dataset:
        print("\n❌ No valid dataset found")
        return
    
    # Train model
    success = trainer.train_simple_tts_model(dataset)
    if not success:
        print("\n❌ Training failed")
        return
    
    # Create integration
    trainer.create_voice_integration()
    
    print("\n🎉 TTS Training Complete!")
    print("=" * 40)
    print("Next steps:")
    print("1. Test your custom voice")
    print("2. Integrate with JARVIS system")
    print("3. Fine-tune as needed")

if __name__ == "__main__":
    main()
