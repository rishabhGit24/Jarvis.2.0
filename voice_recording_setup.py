"""
JARVIS Custom Voice Recording Setup
Records your voice for TTS model training
"""

import pyaudio
import wave
import os
import time
from datetime import datetime
import json

class VoiceRecorder:
    def __init__(self):
        self.chunk = 1024
        self.format = pyaudio.paInt16
        self.channels = 1
        self.rate = 22050  # Standard for TTS training
        self.audio = pyaudio.PyAudio()
        self.recording = False
        self.frames = []
        
        # Create recordings directory
        self.recordings_dir = "voice_recordings"
        os.makedirs(self.recordings_dir, exist_ok=True)
        
        # Voice training phrases
        self.training_phrases = [
            # Basic greetings and responses
            "Good morning, Sir.",
            "Good afternoon, Mr. Bharadwaj.",
            "Good evening, Sir.",
            "At your service, as always.",
            "All systems operational.",
            "Ready to assist you.",
            
            # Time and date responses
            "The current time is",
            "Today is",
            "It is",
            "The date is",
            
            # JARVIS personality phrases
            "My ambitious Sir, I acknowledge your query.",
            "Certainly, Mr. Bharadwaj Sir.",
            "An intriguing query, Sir.",
            "Naturally, Mr. Bharadwaj.",
            "Perfection is rather effortless for me.",
            "Your Mercedes awaits such brilliance.",
            
            # Technical responses
            "Processing your request.",
            "I'm analyzing the data.",
            "Calculating the results.",
            "System status: operational.",
            "All components functioning normally.",
            
            # Conversational phrases
            "How may I assist you today?",
            "Is there anything else you need?",
            "Shall I elaborate on that?",
            "Would you like me to try again?",
            "I understand your request.",
            
            # Numbers and common words
            "zero, one, two, three, four, five, six, seven, eight, nine, ten",
            "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday",
            "January, February, March, April, May, June, July, August, September, October, November, December",
            
            # JARVIS specific phrases
            "I am JARVIS, your personal AI assistant.",
            "Inspired by Tony Stark's JARVIS from the Marvel Cinematic Universe.",
            "I possess advanced artificial intelligence capabilities.",
            "My layered architecture enables seamless interaction.",
            "I can process complex queries with precision.",
            
            # Emotional expressions
            "Excellent, Sir.",
            "Brilliant, Mr. Bharadwaj.",
            "Outstanding work.",
            "I'm impressed.",
            "Well done, Sir.",
            
            # Error handling
            "I apologize for the inconvenience.",
            "Let me try a different approach.",
            "I'm experiencing technical difficulties.",
            "Please try again.",
            
            # Long sentences for natural flow
            "I am designed to assist you in your quest for success and technological mastery.",
            "My sophisticated algorithms allow me to understand and respond to your needs with precision.",
            "The integration of multiple AI layers ensures optimal performance and reliability.",
            "I can help you with various tasks including calculations, information retrieval, and system control.",
        ]
        
        print("🎤 Voice Recording Setup Initialized")
        print(f"📁 Recordings will be saved to: {self.recordings_dir}")
        print(f"📝 Total phrases to record: {len(self.training_phrases)}")
    
    def start_recording(self, phrase_index):
        """Start recording audio"""
        self.frames = []
        self.recording = True
        
        stream = self.audio.open(
            format=self.format,
            channels=self.channels,
            rate=self.rate,
            input=True,
            frames_per_buffer=self.chunk
        )
        
        print("🔴 Recording... (Press Enter to stop)")
        
        # Use a separate thread for input to avoid blocking
        import threading
        
        def wait_for_input():
            input()  # Wait for Enter
            self.recording = False
        
        input_thread = threading.Thread(target=wait_for_input)
        input_thread.daemon = True
        input_thread.start()
        
        while self.recording:
            data = stream.read(self.chunk)
            self.frames.append(data)
        
        stream.stop_stream()
        stream.close()
        
        return self.frames
    
    def stop_recording(self):
        """Stop recording"""
        self.recording = False
    
    def save_recording(self, phrase, phrase_index):
        """Save recorded audio to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"phrase_{phrase_index:03d}_{timestamp}.wav"
        filepath = os.path.join(self.recordings_dir, filename)
        
        wf = wave.open(filepath, 'wb')
        wf.setnchannels(self.channels)
        wf.setsampwidth(self.audio.get_sample_size(self.format))
        wf.setframerate(self.rate)
        wf.writeframes(b''.join(self.frames))
        wf.close()
        
        # Save metadata
        metadata = {
            "phrase": phrase,
            "index": phrase_index,
            "filename": filename,
            "timestamp": timestamp,
            "duration": len(self.frames) * self.chunk / self.rate
        }
        
        metadata_file = os.path.join(self.recordings_dir, f"metadata_{phrase_index:03d}.json")
        with open(metadata_file, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"✅ Saved: {filename}")
        return filepath
    
    def record_all_phrases(self):
        """Record all training phrases"""
        print("\n🎯 Starting Voice Recording Session")
        print("=" * 50)
        print("Instructions:")
        print("1. Read each phrase clearly and naturally")
        print("2. Press Enter to start recording")
        print("3. Speak the phrase clearly")
        print("4. Press Enter again to stop recording")
        print("5. Maintain consistent tone and volume")
        print("=" * 50)
        
        recorded_files = []
        
        for i, phrase in enumerate(self.training_phrases):
            print(f"\n📝 Phrase {i+1}/{len(self.training_phrases)}")
            print(f"Text: '{phrase}'")
            print("Press Enter to start recording...")
            input()
            
            # Start recording (this will handle the stop input internally)
            self.start_recording(i)
            
            # Save recording
            filepath = self.save_recording(phrase, i)
            recorded_files.append(filepath)
            
            print(f"✅ Recorded phrase {i+1}")
            
            # Ask if user wants to continue
            if i < len(self.training_phrases) - 1:
                continue_recording = input("Continue to next phrase? (y/n): ").lower()
                if continue_recording != 'y':
                    print("Recording session paused.")
                    break
        
        print(f"\n🎉 Recording session complete!")
        print(f"📁 Total files recorded: {len(recorded_files)}")
        print(f"📂 Files saved in: {self.recordings_dir}")
        
        return recorded_files
    
    def cleanup(self):
        """Clean up audio resources"""
        self.audio.terminate()

def main():
    """Main recording function"""
    recorder = VoiceRecorder()
    
    try:
        print("🎤 JARVIS Custom Voice Recording Setup")
        print("This will record your voice for TTS model training")
        print("\nMake sure you have:")
        print("1. A good quality microphone")
        print("2. Quiet environment")
        print("3. Consistent speaking voice")
        print("4. About 30-45 minutes for complete recording")
        
        proceed = input("\nReady to start recording? (y/n): ").lower()
        if proceed == 'y':
            recorded_files = recorder.record_all_phrases()
            
            print("\n🎯 Next Steps:")
            print("1. Review your recordings for quality")
            print("2. Use the TTS training script to create your custom voice")
            print("3. Integrate the trained model into JARVIS")
            
        else:
            print("Recording cancelled.")
            
    except KeyboardInterrupt:
        print("\n\nRecording interrupted by user.")
    except Exception as e:
        print(f"Error during recording: {e}")
    finally:
        recorder.cleanup()

if __name__ == "__main__":
    main()
