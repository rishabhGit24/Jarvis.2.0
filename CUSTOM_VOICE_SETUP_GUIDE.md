# 🎤 JARVIS Custom Voice Setup Guide

## Overview
This guide will help you create a custom voice for JARVIS using your own voice recordings. The system will use your recorded phrases to provide natural-sounding responses.

## Prerequisites
- Good quality microphone
- Quiet recording environment
- 30-45 minutes for complete recording
- Python virtual environment

## Step-by-Step Setup

### 1. Install Dependencies
```bash
# Make sure you're in the project directory
cd /Users/rishabhbharadwajr/Desktop/Misc/proj

# Activate virtual environment
source venv/bin/activate

# Install voice dependencies
./install_voice_dependencies.sh
```

### 2. Record Your Voice
```bash
# Start voice recording
python voice_recording_setup.py
```

**Recording Tips:**
- Speak clearly and naturally
- Maintain consistent tone and volume
- Record in a quiet environment
- Take breaks between phrases if needed
- Review recordings for quality

### 3. Train TTS Model
```bash
# Train the TTS model with your recordings
python tts_training_script.py
```

### 4. Test Your Custom Voice
```bash
# Test the custom voice
python -c "from jarvis_custom_voice import test_custom_voice; test_custom_voice()"
```

### 5. Integrate with JARVIS
The custom voice will automatically be available in JARVIS. To use it:

```python
# In your JARVIS code
from jarvis_custom_voice import speak_with_custom_voice, is_custom_voice_available

if is_custom_voice_available():
    speak_with_custom_voice("Hello, this is your custom JARVIS voice!")
```

## File Structure
```
proj/
├── voice_recording_setup.py          # Voice recording script
├── tts_training_script.py            # TTS training script
├── jarvis_custom_voice.py            # Custom voice integration
├── install_voice_dependencies.sh     # Dependency installer
├── voice_recordings/                 # Your recorded voice samples
│   ├── phrase_001_20241201_120000.wav
│   ├── phrase_002_20241201_120030.wav
│   └── ...
├── custom_tts_model/                 # Trained model files
│   ├── voice_profile.json
│   ├── voice_mapping.json
│   └── custom_voice_integration.py
└── CUSTOM_VOICE_SETUP_GUIDE.md      # This guide
```

## Recording Phrases
The system includes 50+ phrases covering:
- Basic greetings and responses
- Time and date responses
- JARVIS personality phrases
- Technical responses
- Conversational phrases
- Numbers and common words
- Emotional expressions
- Error handling

## Voice Quality Tips
1. **Consistent Environment**: Record in the same quiet room
2. **Consistent Distance**: Keep the same distance from the microphone
3. **Natural Speech**: Speak naturally, not robotically
4. **Clear Pronunciation**: Enunciate clearly
5. **Consistent Tone**: Maintain the same tone throughout

## Troubleshooting

### Audio Issues
- Check microphone permissions
- Ensure audio drivers are up to date
- Test with system audio settings

### Recording Quality
- Reduce background noise
- Use a pop filter if available
- Adjust microphone gain levels

### Model Training
- Ensure all recordings are valid
- Check file formats (WAV, 22050 Hz)
- Verify metadata files are created

## Advanced Customization

### Adding More Phrases
Edit `voice_recording_setup.py` and add phrases to the `training_phrases` list:

```python
self.training_phrases = [
    # Your existing phrases...
    "Your new custom phrase here.",
    "Another phrase for JARVIS.",
]
```

### Voice Matching
The system uses intelligent matching to find the best voice sample for each response. You can customize the matching logic in `jarvis_custom_voice.py`.

### Integration with JARVIS
To fully integrate with JARVIS, modify the voice system in `jarvis_voice.py` or `jarvis_advanced_voice.py` to use your custom voice.

## Performance Notes
- Voice samples are loaded into memory for fast access
- Audio playback is non-blocking by default
- Fallback to system TTS if custom voice fails
- Supports both synchronous and asynchronous playback

## Next Steps
1. Record your voice samples
2. Train the TTS model
3. Test voice quality
4. Integrate with JARVIS
5. Fine-tune as needed

## Support
If you encounter issues:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure audio files are valid
4. Check system audio settings

---

**Ready to create your custom JARVIS voice? Start with Step 1!** 🚀
