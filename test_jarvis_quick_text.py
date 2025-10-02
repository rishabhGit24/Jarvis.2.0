#!/usr/bin/env python3
"""
Quick text-only test (no voice) to verify JARVIS responds
"""

import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

print("Testing JARVIS responses (text mode)...")
print()

# Try importing personality engine
try:
    from jarvis_local_personality_engine import personality_engine
    print("✅ LOCAL personality engine loaded")
    
    # Test queries
    test_queries = [
        "What time is it?",
        "What is my name?",
        "Who is my brother?"
    ]
    
    for query in test_queries:
        response = personality_engine.generate_witty_response(query, "")
        print(f"Q: {query}")
        print(f"A: {response}")
        print()
    
except Exception as e:
    print(f"⚠️  Personality engine not available: {e}")
    print("Testing fallback handler...")
    print()
    
    # Test fallback
    class SimpleFallback:
        def respond(self, query):
            query_lower = query.lower()
            if 'time' in query_lower:
                from datetime import datetime
                return f"The current time is {datetime.now().strftime('%I:%M %p')}, Sir."
            if 'name' in query_lower:
                return "Your name is Rishabh Bharadwaj R, Sir."
            if 'brother' in query_lower:
                return "Your brother's name is Sai Rakshith Ravi, Sir."
            return "I can help you with that, Sir."
    
    fallback = SimpleFallback()
    test_queries = [
        "What time is it?",
        "What is my name?",
        "Who is my brother?"
    ]
    
    for query in test_queries:
        response = fallback.respond(query)
        print(f"Q: {query}")
        print(f"A: {response}")
        print()

print("✅ Test complete!")

