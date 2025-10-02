#!/bin/bash

echo "🎤 Installing JARVIS Custom Voice Dependencies"
echo "=============================================="

# Check if we're in a virtual environment
if [[ "$VIRTUAL_ENV" != "" ]]; then
    echo "✅ Virtual environment detected: $VIRTUAL_ENV"
else
    echo "⚠️  No virtual environment detected. Consider using one."
fi

# Install Python packages
echo "📦 Installing Python packages..."
pip install --upgrade pip

# Core audio processing
pip install pyaudio
pip install torch torchaudio
pip install librosa
pip install soundfile

# TTS and voice processing
pip install transformers
pip install datasets
pip install accelerate

# Audio playback
pip install pygame

# Additional utilities
pip install numpy
pip install scipy
pip install matplotlib

echo "✅ Python packages installed"

# Check for system dependencies
echo "🔍 Checking system dependencies..."

# Check for ffmpeg
if command -v ffmpeg &> /dev/null; then
    echo "✅ ffmpeg found"
else
    echo "⚠️  ffmpeg not found. Installing..."
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        if command -v brew &> /dev/null; then
            brew install ffmpeg
        else
            echo "❌ Homebrew not found. Please install ffmpeg manually."
        fi
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        sudo apt-get update
        sudo apt-get install -y ffmpeg
    else
        echo "❌ Unsupported OS. Please install ffmpeg manually."
    fi
fi

# Check for espeak (for fallback TTS)
if command -v espeak &> /dev/null; then
    echo "✅ espeak found"
else
    echo "⚠️  espeak not found. Installing..."
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        if command -v brew &> /dev/null; then
            brew install espeak
        else
            echo "❌ Homebrew not found. Please install espeak manually."
        fi
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        sudo apt-get install -y espeak
    else
        echo "❌ Unsupported OS. Please install espeak manually."
    fi
fi

echo ""
echo "🎉 Installation Complete!"
echo "========================="
echo "Next steps:"
echo "1. Run: python voice_recording_setup.py"
echo "2. Record your voice samples"
echo "3. Run: python tts_training_script.py"
echo "4. Test your custom voice"
echo ""
echo "📝 Note: Make sure you have a good quality microphone"
echo "📝 Note: Record in a quiet environment for best results"
