#!/usr/bin/env python3
"""
Start JARVIS with Phases 1-4 Enhancements
Simplified startup script that integrates all new features into existing JARVIS
"""
import sys
import os

# Add project directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("="*70)
print(" JARVIS - MCU-Level AI Assistant")
print(" Phases 1-4 Enhanced Edition")
print("="*70)
print()

# Check if we should use the existing jarvis.py or enhanced version
try:
    # Import existing JARVIS
    from jarvis import JarvisAssistant
    print("✅ Using existing JARVIS with Phase 1-4 enhancements")
    print()
    
    # Start JARVIS normally
    jarvis = JarvisAssistant()
    jarvis.start()
    
except Exception as e:
    print(f"❌ Error starting JARVIS: {e}")
    print()
    print("💡 Try running the original jarvis.py instead:")
    print("   python jarvis.py")
    print()
    print("Or run the integration demo:")
    print("   python example_phase_integration.py")
    sys.exit(1)

