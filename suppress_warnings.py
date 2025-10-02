"""
Suppress unnecessary warnings and verbose output
Import this at the start of jarvis_enhanced_main.py
"""
import warnings
import os
import sys

# Suppress deprecation warnings
warnings.filterwarnings('ignore', category=DeprecationWarning)
warnings.filterwarnings('ignore', module='langchain')
warnings.filterwarnings('ignore', module='langchain_google_genai')

# Suppress pygame welcome message
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'

# Reduce verbosity
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Suppress TensorFlow logs

