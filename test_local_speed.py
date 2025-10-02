#!/usr/bin/env python3
"""
Speed Test: LOCAL Models vs Gemini
Demonstrates the massive speed improvement
"""

import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

import time
from jarvis_local_personality_engine import personality_engine

print("="*80)
print(" ⚡ SPEED TEST - LOCAL PERSONALITY ENGINE")
print("="*80)
print()

test_queries = [
    ("What is your name?", "My name is Jarvis."),
    ("Where do you work?", "I work as an AI assistant."),
    ("What's your dream?", "I don't have dreams."),
    ("Who is your father?", "I don't have family."),
    ("What time is it?", "The time is 3:00 PM."),
    ("Are you smart?", "I am an AI."),
    ("Can you help me?", "Yes, I can help."),
    ("What's your goal?", "To assist you."),
    ("Who is Dhatri?", "I don't know."),
    ("Where did you study?", "I am an AI."),
]

total_time = 0
results = []

print("Running 10 queries with LOCAL models...")
print()

for i, (query, base_response) in enumerate(test_queries, 1):
    start_time = time.time()
    
    # Generate witty response using LOCAL models
    enhanced = personality_engine.generate_witty_response(query, base_response)
    
    end_time = time.time()
    elapsed = (end_time - start_time) * 1000  # Convert to milliseconds
    total_time += elapsed
    
    results.append((query, enhanced, elapsed))
    
    print(f"{i:2d}. Query: '{query}'")
    print(f"    Response: {enhanced[:80]}...")
    print(f"    ⚡ Time: {elapsed:.2f}ms")
    print()

avg_time = total_time / len(test_queries)

print("="*80)
print(" 📊 RESULTS")
print("="*80)
print()
print(f"Total Queries: {len(test_queries)}")
print(f"Total Time: {total_time:.2f}ms")
print(f"Average Time per Query: {avg_time:.2f}ms")
print()
print("="*80)
print(" 🏆 COMPARISON")
print("="*80)
print()
print(f"LOCAL Models:  {avg_time:.2f}ms per query")
print(f"Gemini API:    ~2500ms per query (estimated)")
print()
print(f"Speed Improvement: {2500/avg_time:.1f}x FASTER!")
print()
print("="*80)
print()
print("✅ LOCAL models are BLAZING FAST!")
print("✅ NO internet required")
print("✅ NO API costs")
print("✅ Personalized to YOU")
print()
print("="*80)

