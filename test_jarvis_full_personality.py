#!/usr/bin/env python3
"""
Test JARVIS with FULL MCU-level personality integration
Tests the complete system: Brain + Wit + Sarcasm + Humor
"""
import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

# Silence warnings
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print(" 🎭 JARVIS FULL PERSONALITY TEST")
print(" Testing: Brain + Local Wit Engine + Local Sarcasm Engine")
print("="*80)
print()

# Import the brain (which now has personality integrated!)
from jarvis_brain import JarvisBrain
import config

# Verify config
print("📊 Configuration:")
print(f"   ✅ Banter Mode: {config.BANTER_MODE}")
print(f"   ✅ Wit Level: {config.WIT_LEVEL}")
print(f"   ✅ Maximum Wit: {config.MAXIMUM_WIT}")
print(f"   ✅ Personality Engine: {config.PERSONALITY_ENGINE_ENABLED}")
print()

# Initialize JARVIS
print("🚀 Initializing JARVIS Brain with full personality...")
jarvis = JarvisBrain()
print("   ✅ Brain initialized!")
print("   ✅ Personality engine loaded!")
print()

# Test scenarios
test_queries = [
    {
        "query": "Hello Jarvis",
        "description": "Greeting (should be witty and time-aware)"
    },
    {
        "query": "Jarvis, are you smart?",
        "description": "Confidence question (should be sarcastic and confident)"
    },
    {
        "query": "What time is it?",
        "description": "Simple query (should add witty commentary)"
    },
    {
        "query": "Are you better than Alexa?",
        "description": "Comparison (should be humorously dismissive)"
    },
    {
        "query": "Can you help me?",
        "description": "Help request (should show wit and confidence)"
    },
    {
        "query": "What's 2+2?",
        "description": "Obvious question (should be sarcastic)"
    },
]

print("🎤 Testing JARVIS Responses:")
print()

for i, test in enumerate(test_queries, 1):
    print(f"{i}. {test['description']}")
    print(f"   You: \"{test['query']}\"")
    
    # Process through brain (with personality!)
    try:
        response = jarvis.process_command(test['query'])
        print(f"   🤖 JARVIS: \"{response}\"")
        
        # Check if response has personality markers
        personality_markers = [
            'sir', 'mr. bharadwaj', 'indeed', 'certainly', 'naturally',
            'splendid', 'brilliant', 'excellent', 'flawless', 'rather'
        ]
        
        has_personality = any(marker in response.lower() for marker in personality_markers)
        
        if has_personality:
            print("   ✅ Personality ACTIVE!")
        else:
            print("   ⚠️  Response may lack personality")
            
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print()

print("="*80)
print(" 🎭 Personality Integration Test Complete!")
print()
print(" If you see witty, sarcastic responses above, JARVIS is working perfectly!")
print(" Run the full system with: python jarvis_enhanced_main.py")
print(" Or simple version: python jarvis_simple.py")
print("="*80)

