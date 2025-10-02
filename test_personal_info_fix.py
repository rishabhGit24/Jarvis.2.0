#!/usr/bin/env python3
"""
Test that JARVIS knows user location correctly
"""
import sys
sys.path.insert(0, '/Users/rishabhbharadwajr/Desktop/Misc/proj')

print("Testing JARVIS Personal Information...")
print()

# Test 1: Check personal bio analyzer
print("1. Testing Personal Bio Analyzer:")
try:
    from jarvis_personal_bio import personal_bio_analyzer
    profile = personal_bio_analyzer.get_personality_profile()
    print(f"   Name: {profile.get('name', 'Not found')}")
    print(f"   Location: {profile.get('location', 'Not found')}")
    print(f"   Current Role: {profile.get('current_role', 'Not found')}")
    print("   ✅ Bio Analyzer Working!")
except Exception as e:
    print(f"   ❌ Error: {e}")

print()

# Test 2: Check config location
print("2. Testing Config Location:")
try:
    import config
    print(f"   USER_NAME: {config.USER_NAME}")
    print(f"   USER_LOCATION: {config.USER_LOCATION}")
    print("   ✅ Config Working!")
except Exception as e:
    print(f"   ❌ Error: {e}")

print()

# Test 3: Check LangChain agent personal context
print("3. Testing LangChain Agent Personal Context:")
try:
    from jarvis_langchain_agent import JarvisLangChainAgent
    agent = JarvisLangChainAgent()
    
    # Test the personal info tool directly
    if agent.langchain_available:
        personal_info = agent._personal_info_tool("where does user live?")
        print(f"   Personal Info Tool Response:")
        print(f"   {personal_info}")
        if "Bangalore" in personal_info or "bangalore" in personal_info.lower():
            print("   ✅ Agent knows user is in Bangalore!")
        else:
            print("   ❌ Agent doesn't know correct location!")
    else:
        print("   ⚠️  LangChain not available")
except Exception as e:
    print(f"   ❌ Error: {e}")

print()
print("="*70)
print("Summary:")
print("If all tests passed, JARVIS should now know you live in Bangalore!")
print("Run: python jarvis_enhanced_main.py")
print("Then ask: 'Jarvis, where do I stay?'")
print("Expected: JARVIS should say 'Bangalore, India'")

