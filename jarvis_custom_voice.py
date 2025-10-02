"""
JARVIS Custom Voice Integration
Integrates your custom voice with the JARVIS system
"""

import os
import json
import random
import pygame
import time
from pathlib import Path
from typing import Optional, List
import config
import hashlib
import subprocess
import shlex

try:
    # Coqui TTS for voice cloning fallback (local, no cloud)
    from TTS.api import TTS as CoquiTTS
except Exception:
    CoquiTTS = None

try:
    from pydub import AudioSegment
except Exception:
    AudioSegment = None

class JarvisCustomVoice:
    def __init__(self):
        self.model_dir = "custom_tts_model"
        self.voice_mapping = {}
        self.voice_profile = {}
        self.fallback_phrases = {}
        self.generated_dir = os.path.join(self.model_dir, "generated")
        os.makedirs(self.generated_dir, exist_ok=True)
        self.clone_tts = None  # Lazy-loaded Coqui TTS model
        self.clone_language = "en"
        self._normalized_index = {}
        self._speaker_wavs_cache: List[str] = []
        self.load_voice_data()
        
        # Initialize pygame for audio playback
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
            self.audio_available = True
        except Exception as e:
            print(f"⚠️  Audio initialization failed: {e}")
            self.audio_available = False
        
        print("✅ JARVIS Custom Voice initialized")
    
    def load_voice_data(self):
        """Load voice mapping and profile"""
        try:
            # Load voice mapping
            mapping_path = os.path.join(self.model_dir, 'voice_mapping.json')
            if os.path.exists(mapping_path):
                with open(mapping_path, 'r') as f:
                    self.voice_mapping = json.load(f)
                # Build normalized index for robust exact matches (case/punct insensitive)
                self._normalized_index = {}
                for phrase, audio_path in self.voice_mapping.items():
                    self._normalized_index[self._normalize_text(phrase)] = audio_path
            
            # Load voice profile
            profile_path = os.path.join(self.model_dir, 'voice_profile.json')
            if os.path.exists(profile_path):
                with open(profile_path, 'r') as f:
                    self.voice_profile = json.load(f)
            
            print(f"✅ Loaded {len(self.voice_mapping)} voice samples")
            
            # Create fallback phrases for common responses
            self.create_fallback_phrases()
            # Prime speaker wavs cache (use a subset of available samples)
            self._speaker_wavs_cache = self._collect_speaker_wavs(max_count=12)
            
        except Exception as e:
            print(f"⚠️  Error loading voice data: {e}")
    
    def create_fallback_phrases(self):
        """Create fallback phrases for common JARVIS responses"""
        self.fallback_phrases = {
            # Time responses
            "time": ["The current time is", "It is", "The time is"],
            "date": ["Today is", "The date is", "It is"],
            "day": ["Today is", "It is"],
            "month": ["It is", "The month is"],
            "year": ["It is", "The year is"],
            
            # Greetings
            "greeting": ["Good morning", "Good afternoon", "Good evening", "At your service"],
            "acknowledgment": ["Certainly", "Naturally", "Of course", "I understand"],
            
            # Responses
            "processing": ["Processing", "Analyzing", "Calculating", "Working on it"],
            "complete": ["Complete", "Done", "Finished", "Ready"],
            "error": ["I apologize", "Let me try", "Error occurred", "Please try again"],
        }
    
    def find_best_match(self, text: str) -> Optional[str]:
        """Find the best matching voice sample for the given text"""
        text_lower = text.lower()
        
        # Direct match
        if text in self.voice_mapping:
            return self.voice_mapping[text]
        # Case/punctuation-insensitive exact-equivalent match
        norm = self._normalize_text(text)
        if norm in self._normalized_index:
            return self._normalized_index[norm]
        
        # Smart matching for common JARVIS responses
        smart_matches = {
            # Time responses
            "the current time is": "The current time is",
            "current time is": "The current time is", 
            "time is": "The current time is",
            
            # Date responses
            "today is": "Today is",
            "the date is": "Today is",
            "date is": "Today is",
            
            # Day responses
            "it is": "Today is",  # For "It is Thursday"
            "the day is": "Today is",
            "day is": "Today is",
            
            # Month responses
            "the month is": "It is",
            "month is": "It is",
            
            # Year responses
            "the year is": "It is",
            "year is": "It is",
            
            # Greetings
            "good morning": "Good morning, Sir.",
            "good afternoon": "Good afternoon, Mr. Bharadwaj.",
            "good evening": "Good evening, Sir.",
            "at your service": "At your service, as always.",
            
            # Acknowledgments
            "certainly": "Certainly, Mr. Bharadwaj Sir.",
            "naturally": "Naturally, Mr. Bharadwaj.",
            "of course": "Certainly, Mr. Bharadwaj Sir.",
            "i understand": "I understand your request.",
            
            # Processing
            "processing": "Processing your request.",
            "analyzing": "I'm analyzing the data.",
            "calculating": "Calculating the results.",
            "working on it": "Processing your request.",
            
            # Status
            "all systems operational": "All systems operational.",
            "ready to assist": "Ready to assist you.",
            "system status": "System status: operational.",
            
            # Errors
            "i apologize": "I apologize for the inconvenience.",
            "let me try": "Let me try a different approach.",
            "error occurred": "I'm experiencing technical difficulties.",
            "please try again": "Please try again.",
        }
        
        # Check for smart matches first
        for key, phrase in smart_matches.items():
            if key in text_lower:
                if phrase in self.voice_mapping:
                    return self.voice_mapping[phrase]
        
        # Fallback to partial match with improved scoring
        best_match = None
        best_score = 0
        
        for phrase, audio_path in self.voice_mapping.items():
            phrase_lower = phrase.lower()
            
            # Calculate similarity score
            score = 0
            words = text_lower.split()
            phrase_words = phrase_lower.split()
            
            # Word overlap score (weighted by word importance)
            for word in words:
                if word in phrase_words:
                    # Give higher weight to important words
                    if word in ['time', 'date', 'day', 'month', 'year', 'current', 'today']:
                        score += 3
                    elif word in ['is', 'the', 'it']:
                        score += 1
                    else:
                        score += 2
            
            # Length similarity bonus
            length_diff = abs(len(words) - len(phrase_words))
            if length_diff == 0:
                score += 5
            elif length_diff <= 2:
                score += 3
            elif length_diff <= 4:
                score += 1
            
            # Exact phrase start bonus
            if text_lower.startswith(phrase_lower.split()[0]) if phrase_words else False:
                score += 2
            
            if score > best_score:
                best_score = score
                best_match = audio_path
        
        return best_match
    
    def find_fallback_match(self, text: str) -> Optional[str]:
        """Find a fallback voice sample for the given text"""
        text_lower = text.lower()
        
        # Check for specific patterns
        for category, phrases in self.fallback_phrases.items():
            if any(phrase.lower() in text_lower for phrase in phrases):
                # Find a sample that contains this category
                for phrase, audio_path in self.voice_mapping.items():
                    if category in phrase.lower() or any(p.lower() in phrase.lower() for p in phrases):
                        return audio_path
        
        return None
    
    def speak(self, text: str, wait_for_completion: bool = True) -> bool:
        """Speak the given text using your custom voice"""
        if not self.audio_available:
            print("⚠️  Audio not available")
            return False
        
        try:
            # 1) Play ONLY if we have an exact or exact-equivalent match
            exact_path = None
            if text in self.voice_mapping:
                exact_path = self.voice_mapping[text]
            else:
                norm = self._normalize_text(text)
                exact_path = self._normalized_index.get(norm)

            if exact_path and os.path.exists(exact_path):
                pygame.mixer.music.load(exact_path)
                pygame.mixer.music.play()
                if wait_for_completion:
                    while pygame.mixer.music.get_busy():
                        time.sleep(0.1)
                print(f"🔊 Custom voice (sample): {text}")
                return True

            # 2) Try prefix assembly: reuse recorded prefix + synthesize tail in your voice
            assembled_path = self._assemble_with_prefix(text)
            if assembled_path and os.path.exists(assembled_path):
                pygame.mixer.music.load(assembled_path)
                pygame.mixer.music.play()
                if wait_for_completion:
                    while pygame.mixer.music.get_busy():
                        time.sleep(0.1)
                print(f"🔊 Custom voice (assembled): {text}")
                return True

            # 3) No exact/assembled → synthesize with cloned voice for FULL text
            gen_path = self._synthesize_with_cloned_voice(text)
            if gen_path and os.path.exists(gen_path):
                pygame.mixer.music.load(gen_path)
                pygame.mixer.music.play()
                if wait_for_completion:
                    while pygame.mixer.music.get_busy():
                        time.sleep(0.1)
                print(f"🔊 Custom voice (cloned): {text}")
                return True
            
            print(f"⚠️  Could not synthesize custom voice for: {text}")
            return False
                
        except Exception as e:
            print(f"❌ Error speaking: {e}")
            return False
    
    def speak_async(self, text: str) -> bool:
        """Speak text asynchronously (non-blocking)"""
        return self.speak(text, wait_for_completion=False)
    
    def is_available(self) -> bool:
        """Check if custom voice is available"""
        return len(self.voice_mapping) > 0 and self.audio_available
    
    def get_voice_info(self) -> dict:
        """Get information about the custom voice"""
        return {
            'available': self.is_available(),
            'samples_count': len(self.voice_mapping),
            'total_duration': self.voice_profile.get('total_duration', 0),
            'sample_rate': self.voice_profile.get('sample_rate', 22050),
            'audio_available': self.audio_available
        }
    
    def test_voice(self):
        """Test the custom voice with sample phrases"""
        if not self.is_available():
            print("❌ Custom voice not available")
            return
        
        test_phrases = [
            "Good morning, Sir.",
            "At your service, as always.",
            "The current time is",
            "Today is",
            "Processing your request."
        ]
        
        print("🎤 Testing custom voice...")
        for phrase in test_phrases:
            print(f"Testing: {phrase}")
            success = self.speak(phrase)
            if success:
                print("✅ Success")
            else:
                print("❌ Failed")
            time.sleep(1)
        
        print("🎉 Voice test complete!")

    # -------------------------- Internal helpers ---------------------------
    def _normalize_text(self, text: str) -> str:
        import re
        return re.sub(r"[^a-z0-9 ]+", "", text.lower()).strip()

    def _collect_speaker_wavs(self, max_count: int = 12) -> List[str]:
        # Prefer clean, neutral phrases for voice cloning
        preferred_keys = [
            "Good morning, Sir.",
            "Good afternoon, Mr. Bharadwaj.",
            "Good evening, Sir.",
            "At your service, as always.",
            "Processing your request.",
            "I'm analyzing the data.",
            "All systems operational.",
            "Ready to assist you.",
            "Certainly, Mr. Bharadwaj Sir.",
            "I understand your request.",
        ]
        paths: List[str] = []
        for key in preferred_keys:
            ap = self.voice_mapping.get(key)
            if ap and os.path.exists(ap):
                paths.append(ap)
        # Fill up to max_count with any remaining samples
        if len(paths) < max_count:
            for ap in self.voice_mapping.values():
                if ap not in paths and os.path.exists(ap):
                    paths.append(ap)
                if len(paths) >= max_count:
                    break
        return paths

    def _ensure_clone_model(self):
        if self.clone_tts is not None:
            return
        if CoquiTTS is None:
            print("⚠️  Coqui TTS not available in current environment. Will try external CLI if configured.")
            return
        try:
            # XTTS v2 is robust and supports speaker_wav cloning
            model_name = getattr(config, 'CUSTOM_TTS_CLONE_MODEL',
                                 'tts_models/multilingual/multi-dataset/xtts_v2')
            self.clone_tts = CoquiTTS(model_name=model_name)
            print(f"✅ Loaded voice cloning model: {model_name}")
        except Exception as e:
            print(f"⚠️  Failed to load cloning model: {e}")
            self.clone_tts = None

    def _synthesize_with_cloned_voice(self, text: str) -> Optional[str]:
        try:
            self._ensure_clone_model()
            if self.clone_tts is None:
                # Try external CLI path (separate venv with compatible Python)
                return self._synthesize_with_external_cli(text)
            if not self._speaker_wavs_cache:
                self._speaker_wavs_cache = self._collect_speaker_wavs(max_count=12)
            if not self._speaker_wavs_cache:
                print("⚠️  No speaker WAVs available for cloning.")
                return None
            # Cache by text hash
            key = hashlib.md5(text.encode('utf-8')).hexdigest()
            out_path = os.path.join(self.generated_dir, f"gen_{key}.wav")
            if not os.path.exists(out_path):
                # Generate audio
                self.clone_tts.tts_to_file(
                    text=text,
                    speaker_wav=self._speaker_wavs_cache,
                    language=self.clone_language,
                    file_path=out_path
                )
            return out_path
        except Exception as e:
            print(f"❌ Voice cloning synthesis failed: {e}")
            return None

    def _assemble_with_prefix(self, text: str) -> Optional[str]:
        """If text starts with a recorded prefix (e.g., 'The current time is', 'Today is', 'It is'),
        reuse that prefix sample and synthesize the rest in user's voice, then concatenate.
        """
        try:
            # Require pydub for clean concatenation
            if AudioSegment is None:
                return None

            lower = text.strip()
            candidate_prefixes = [
                "The current time is",
                "Today is",
                "It is",
                "The date is",
                "The time is",
            ]

            prefix = None
            for p in candidate_prefixes:
                if lower.lower().startswith(p.lower()):
                    prefix = p
                    break
            if not prefix:
                return None

            # Resolve recorded prefix path via normalized index or exact key
            prefix_path = self.voice_mapping.get(prefix)
            if not prefix_path:
                norm = self._normalize_text(prefix)
                prefix_path = self._normalized_index.get(norm)
            if not prefix_path or not os.path.exists(prefix_path):
                return None

            tail_text = text[len(prefix):].strip()
            if not tail_text:
                return None

            tail_path = self._synthesize_with_cloned_voice(tail_text)
            if not tail_path or not os.path.exists(tail_path):
                return None

            # Load and make mono 22.05kHz for both
            prefix_seg = AudioSegment.from_file(prefix_path).set_channels(1).set_frame_rate(22050)
            tail_seg = AudioSegment.from_file(tail_path).set_channels(1).set_frame_rate(22050)

            # Add tiny pause between prefix and tail for naturalness
            pause_ms = 60
            assembled = prefix_seg + AudioSegment.silent(duration=pause_ms) + tail_seg

            key = hashlib.md5(text.encode('utf-8')).hexdigest()
            out_path = os.path.join(self.generated_dir, f"assembled_{key}.wav")
            assembled.export(out_path, format="wav")
            return out_path
        except Exception as e:
            print(f"⚠️  Prefix assembly failed: {e}")
            return None

    def _synthesize_with_external_cli(self, text: str) -> Optional[str]:
        """Use external Python (3.10/3.11) environment to run Coqui TTS via CLI script."""
        try:
            # Resolve python path for external env
            python_path = os.environ.get('CUSTOM_TTS_PYTHON') or 'python3'
            cli_path = os.path.join(self.model_dir, 'tts_cli.py')
            if not os.path.exists(cli_path):
                print("⚠️  External TTS CLI not found. Expected at custom_tts_model/tts_cli.py")
                return None

            if not self._speaker_wavs_cache:
                self._speaker_wavs_cache = self._collect_speaker_wavs(max_count=12)
            if not self._speaker_wavs_cache:
                print("⚠️  No speaker WAVs available for external cloning.")
                return None

            key = hashlib.md5(text.encode('utf-8')).hexdigest()
            out_path = os.path.join(self.generated_dir, f"gen_{key}.wav")
            if os.path.exists(out_path):
                return out_path

            # Build command
            speaker_args = ' '.join(shlex.quote(p) for p in self._speaker_wavs_cache)
            cmd = f"{shlex.quote(python_path)} {shlex.quote(cli_path)} --text {shlex.quote(text)} --out {shlex.quote(out_path)} --language {shlex.quote(self.clone_language)} --speaker_wav {speaker_args}"
            print(f"🎙️  Running external TTS CLI...")
            result = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            if result.returncode != 0:
                print(f"❌ External TTS failed: {result.stderr.strip()}")
                return None
            return out_path if os.path.exists(out_path) else None
        except Exception as e:
            print(f"❌ External TTS invocation failed: {e}")
            return None

# Global instance
custom_voice = JarvisCustomVoice()

def speak_with_custom_voice(text: str) -> bool:
    """Speak text using custom voice"""
    return custom_voice.speak(text)

def is_custom_voice_available() -> bool:
    """Check if custom voice is available"""
    return custom_voice.is_available()

def get_custom_voice_info() -> dict:
    """Get custom voice information"""
    return custom_voice.get_voice_info()

def test_custom_voice():
    """Test the custom voice"""
    custom_voice.test_voice()
