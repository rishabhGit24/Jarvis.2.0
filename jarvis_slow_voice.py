"""
Slow Voice Module for macOS
Uses native macOS 'say' command which supports very slow speech rates
"""
import subprocess
import platform
import config

def speak_slow(text: str, rate: int = None):
    """
    Speak using macOS native 'say' command with custom rate
    
    Args:
        text: Text to speak
        rate: Speech rate in words per minute (10-500, default from config)
              Lower values = slower speech
              
    Note: macOS 'say' command supports rates as low as 10 wpm
    """
    if platform.system() != 'Darwin':
        print("⚠️  This slow voice module only works on macOS")
        return False
    
    rate = rate or config.VOICE_RATE
    
    try:
        # Use 'say' command with custom rate
        # -r sets the rate (words per minute)
        # -v selects the voice (Samantha is default American female voice)
        
        voice = "Samantha"  # or "Daniel" for male, "Serena" for British
        
        # You can also use British voices: "Kate", "Serena", "Oliver", "Daniel"
        if hasattr(config, 'VOICE_ACCENT'):
            if config.VOICE_ACCENT == 'british':
                voice = "Serena"  # British female
            elif config.VOICE_ACCENT == 'american':
                voice = "Samantha"  # American female
        
        cmd = ['say', '-v', voice, '-r', str(rate), text]
        subprocess.run(cmd, check=True)
        return True
        
    except Exception as e:
        print(f"❌ Error using macOS say command: {e}")
        return False


if __name__ == "__main__":
    print("="*70)
    print(" macOS Native Slow Voice Test")
    print("="*70)
    print()
    print(f"✅ Using rate: {config.VOICE_RATE} words per minute")
    print()
    
    test_phrases = [
        "Hello Mr. Bharadwaj Sir, testing extremely slow speech.",
        "This uses the native macOS say command.",
        "It can go as slow as 10 words per minute."
    ]
    
    for phrase in test_phrases:
        print(f"🔊 Speaking: {phrase}")
        speak_slow(phrase)
        print()
    
    print("✅ Test completed!")
    print()
    print("Rate guide:")
    print("  200-300: Normal speech")
    print("  150-200: Slightly slow")
    print("  100-150: Slow")
    print("   50-100: Very slow")
    print("   10-50:  Extremely slow")

