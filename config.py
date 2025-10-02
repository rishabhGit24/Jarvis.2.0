"""
Configuration settings for Jarvis Personal Assistant
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY', '')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')  # Cloud models disabled
GROK_API_KEY = os.getenv('GROK_API_KEY', '')      # Cloud models disabled
NEWS_API_KEY = os.getenv('NEWS_API_KEY', '')  # For proactive tech news updates

# User Settings
USER_NAME = os.getenv('USER_NAME', 'Mr. Bharadwaj')
USER_LOCATION = os.getenv('USER_LOCATION', 'Bangalore')

# Voice Settings
VOICE_RATE = 180  # Speaking rate (drastically reduced for slower speech)
VOICE_VOLUME = 0.9  # Volume level (0.0 to 1.0)
BRITISH_VOICE_ID = 1  # British accent voice selection

# Voice Accent Settings
# Options: 'british', 'american', 'australian', 'indian', 'irish', 'scottish'
VOICE_ACCENT = 'british'  # Change this to your preferred accent

# Specific Voice Selection (optional - leave empty for auto-selection)
# British Female: serena, kate, emily, chloe, zoe, stephanie
# British Male: daniel, oliver
# American Female: victoria, allison, ava, samantha, susan, zoe, kathy
# American Male: alex, fred, tom, bruce, ralph
# Australian Female: karen, catherine, nicole, hayley
# Australian Male: lee
# Indian Female: veena, lekha, priya, kavya
# Indian Male: rishi
# Irish Female: fiona, moira, siobhan, niamh
# French Female: aurelie, amelie, celine, marie
# German Female: anna, petra, marlene
# Spanish Female: monica, carmen, esperanza
# Italian Female: alice, federica, paola
PREFERRED_VOICE = 'daniel'  # Set specific voice name or leave empty (British male)

# Conversation Realism Settings
NATURAL_SPEECH_PATTERNS = True  # Enable ultra-realistic conversation patterns
EMOTIONAL_RESPONSES = True      # Enable emotional expressions in speech
ACCENT_SPECIFIC_EXPRESSIONS = True  # Use accent-specific natural expressions

# File Search Settings
SEARCH_DIRECTORIES = [
    os.path.expanduser('~/Desktop'),
    os.path.expanduser('~/Documents'),
    os.path.expanduser('~/Downloads'),
    '/Users/rishabhbharadwajr/Desktop/Misc/proj'
]

# Memory Settings
MEMORY_FILE = 'jarvis_memory.json'
CONVERSATION_HISTORY_LIMIT = 100

# Weather Settings
WEATHER_UNITS = 'metric'  # metric, imperial, or kelvin

# Ultra-Realistic Voice Configuration
USE_ADVANCED_VOICE = False  # Keep off; we want custom voice first
ADVANCED_VOICE_ENGINE = 'system'  # Only used if custom voice disabled
ADVANCED_VOICE_DESCRIPTION = 'English (UK) - Male'  # British male voice
SELECTED_MALE_VOICE = 'English (UK) - Male'
GTTS_LANG = 'en'  # Language code
GTTS_TLD = 'co.uk'  # Top-level domain: 'com' for US, 'co.uk' for UK, 'com.au' for AU
GTTS_SLOW = False  # Enable slow speech mode for better clarity
GTTS_FAST = True  # Enable fast speech mode for speed
GTTS_RATE = 180  # Speech rate (words per minute)

# Custom Voice Enforcement
REQUIRE_CUSTOM_VOICE = True  # If True, never fall back to system voice
EXTERNAL_CLONE_PYTHON = os.getenv('CUSTOM_TTS_PYTHON', '')  # Optional override

# SPEED OPTIMIZATION SETTINGS
VOICE_RATE = 180  # Drastically slower speech rate (more understandable)
VOICE_VOLUME = 0.9  # Standard volume for clarity

# Response Speed Settings
FAST_RESPONSE_MODE = False  # Disable ultra-fast responses for more natural pacing
MAX_RESPONSE_LENGTH = 300  # Allow longer responses for better quality
QUICK_ACKNOWLEDGMENT = False  # Disable immediate acknowledgment for more natural flow

# AI Processing Speed
GEMINI_TEMPERATURE = 0.4  # Higher temperature for more natural, varied responses
GEMINI_MAX_TOKENS = 300  # Allow more tokens for better quality responses
GEMINI_TIMEOUT = 10  # Longer timeout for better responses

# System Speed Settings
SKIP_VERBOSE_LOGGING = True  # Reduce logging overhead
FAST_STARTUP_MODE = True  # Skip non-essential initialization
PARALLEL_PROCESSING = True  # Enable parallel task processing

# LAYERED AI MODEL SETTINGS
# Layer 1: Local Model Settings
LAYER1_ENABLED = True  # Enable local model for simple tasks
LAYER1_RESPONSE_TIME_LIMIT = 0.5  # Max response time for Layer 1 (seconds)

# Layer 2: Stalling Model Settings
LAYER2_ENABLED = False  # Disable stalling model for more responsive assistant
LAYER2_MAX_STALL_TIME = 10.0  # Maximum stalling time (seconds)
LAYER2_ENGAGEMENT_INTERVAL = 2.0  # Interval between engagement messages (seconds)

# Layer 3: Gemini Model Settings (DISABLED - Using local models)
LAYER3_ENABLED = False  # DISABLED - Local models are faster!
LAYER3_TIMEOUT = 15.0  # Timeout for Gemini requests (seconds)
LAYER3_CACHE_SIZE = 100  # Maximum cache size for responses
LAYER3_PERSONAL_CONTEXT = True  # Enable personal context from bio

# Personal Bio Analysis Settings
PERSONAL_BIO_FILE = 'personal_info.txt'  # Path to personal bio file
BIO_ANALYSIS_CACHE = 'personal_bio_analysis.json'  # Cache file for bio analysis
SENTIMENT_ANALYSIS_ENABLED = True  # Enable sentiment analysis
PERSONALITY_TRAITS_ENABLED = True  # Enable personality trait extraction

# Smart Routing Settings
SMART_ROUTING_ENABLED = True  # Enable smart routing between layers
ROUTING_DECISION_THRESHOLD = 0.7  # Confidence threshold for routing decisions
FALLBACK_TO_LAYER3 = True  # Fallback to Layer 3 if other layers fail

# 🎭 PHASE 1: MCU JARVIS PERSONALITY SETTINGS (MAXIMUM WIT & SARCASM!)
BANTER_MODE = True  # Enable witty, sarcastic responses (REQUIRED for JARVIS personality!)
WIT_LEVEL = 'sarcastic'  # Options: 'formal', 'witty', 'sarcastic' - SET TO MAXIMUM! 🔥
PERSONALITY_ENGINE_ENABLED = True  # Use LOCAL personality engine (ULTRA FAST!)
USE_LOCAL_PERSONALITY = True  # Use local wit/sarcasm engines - NO Gemini, NO cloud (INSTANT!)
USE_GROK_FOR_WIT = False  # DISABLED - Using ultra-fast local wit engine
USE_GEMINI_FOR_WIT = False  # DISABLED - Using ultra-fast local wit engine
SENTIMENT_RESPONSE_ADAPTATION = True  # Adapt responses based on user sentiment
MAXIMUM_WIT = True  # 🎯 MAXIMUM wit and sarcasm mode (Full Iron Man JARVIS level!)

# PHASE 2: PROACTIVITY SETTINGS
PROACTIVE_MODE = True  # Enable proactive suggestions and monitoring
PROACTIVE_CHECK_INTERVAL = 30  # Minutes between proactive checks
WORKOUT_REMINDER_TIME = '18:00'  # Daily workout reminder time
TECH_NEWS_INTERVAL = 60  # Minutes between tech news checks
ML_PREDICTION_ENABLED = True  # Use ML to predict user needs

# PHASE 3: ADVANCED INTELLIGENCE SETTINGS
USE_LANGCHAIN_AGENT = False  # No cloud agentic workflows
ENABLE_PHYSICS_SIMULATIONS = True  # Enable SymPy for physics/math
ENABLE_WEB_SEARCH = True  # Web search allowed (non-LLM)
GROK_FOR_REASONING = False  # No Grok usage

# PHASE 4: MULTI-MODAL & INTEGRATION SETTINGS
HOLOGRAM_UI_ENABLED = False  # Enable PyQt5 holographic dashboard (set True when ready)
IOT_INTEGRATION_ENABLED = False  # Enable IoT device control (set True when configured)
CALENDAR_INTEGRATION_ENABLED = False  # Enable Google Calendar (set True when OAuth configured)
