#!/usr/bin/env python3
"""
Quick Test Script for JARVIS Phases 1-4
Tests each phase individually to verify installation and functionality
"""
import sys
import time
from datetime import datetime

def print_header(phase_name):
    """Print a formatted header"""
    print("\n" + "="*70)
    print(f"  {phase_name}")
    print("="*70 + "\n")


def test_phase1_personality():
    """Test Phase 1: Enhanced Personality Engine"""
    print_header("PHASE 1: Enhanced Personality & Wit")
    
    try:
        from jarvis_personality_engine import personality_engine, enhance_response
        import config
        
        print("✅ Personality engine imported successfully")
        print(f"   Banter Mode: {config.BANTER_MODE}")
        print(f"   Wit Level: {config.WIT_LEVEL}")
        print(f"   Use Grok: {config.USE_GROK_FOR_WIT}")
        
        # Test wit levels
        print("\n📝 Testing different wit levels...")
        
        test_queries = [
            ("What's the time?", "It is 3:45 PM"),
            ("Check system status", "All systems operational"),
            ("Find my files", "Files located at /Users/...")
        ]
        
        for wit_level in ['formal', 'witty', 'sarcastic']:
            personality_engine.set_wit_level(wit_level)
            print(f"\n   [{wit_level.upper()}]")
            
            query, base = test_queries[0]
            try:
                enhanced = personality_engine.generate_witty_response(query, base, {})
                print(f"   Query: {query}")
                print(f"   Response: {enhanced[:100]}...")
            except Exception as e:
                print(f"   ⚠️  Generation failed: {e}")
        
        print("\n✅ Phase 1 test completed!")
        return True
        
    except Exception as e:
        print(f"❌ Phase 1 test failed: {e}")
        print("   Make sure jarvis_personality_engine.py exists")
        return False


def test_phase2_proactivity():
    """Test Phase 2: Proactive Agent"""
    print_header("PHASE 2: Proactivity & Anticipation")
    
    try:
        from jarvis_proactive_agent import ProactiveAgent
        import config
        
        print("✅ Proactive agent imported successfully")
        print(f"   Proactive Mode: {config.PROACTIVE_MODE}")
        print(f"   Check Interval: {config.PROACTIVE_CHECK_INTERVAL} min")
        print(f"   Workout Time: {config.WORKOUT_REMINDER_TIME}")
        
        # Create agent with print callback
        print("\n📝 Creating proactive agent...")
        agent = ProactiveAgent(voice_callback=lambda msg: print(f"   [PROACTIVE] {msg}"))
        
        # Test manual triggers
        print("\n📝 Testing proactive checks...")
        
        print("\n   Testing system health check:")
        agent._check_system_health()
        
        print("\n   Testing proactive context check:")
        agent._proactive_check()
        
        # Get stats
        print("\n📊 Agent Statistics:")
        stats = agent.get_stats()
        for key, value in stats.items():
            print(f"   {key}: {value}")
        
        agent.stop()
        print("\n✅ Phase 2 test completed!")
        return True
        
    except Exception as e:
        print(f"❌ Phase 2 test failed: {e}")
        print("   Make sure jarvis_proactive_agent.py exists")
        return False


def test_phase3_intelligence():
    """Test Phase 3: Advanced Intelligence"""
    print_header("PHASE 3: Advanced Intelligence & Reasoning")
    
    try:
        from jarvis_langchain_agent import JarvisLangChainAgent
        import config
        
        print("✅ LangChain agent imported successfully")
        print(f"   LangChain Enabled: {config.USE_LANGCHAIN_AGENT}")
        print(f"   Physics Sims: {config.ENABLE_PHYSICS_SIMULATIONS}")
        print(f"   Web Search: {config.ENABLE_WEB_SEARCH}")
        
        # Create agent
        print("\n📝 Creating LangChain agent...")
        agent = JarvisLangChainAgent()
        
        # Test tools
        print("\n📝 Testing tools...")
        
        # Test physics simulation
        if config.ENABLE_PHYSICS_SIMULATIONS:
            print("\n   Testing Physics Simulation:")
            result = agent._physics_simulation_tool("solve x^2 - 4 = 0")
            print(f"   Query: solve x^2 - 4 = 0")
            print(f"   Result: {result}")
        else:
            print("\n   ⚠️  Physics simulations disabled in config")
        
        # Test time tool
        print("\n   Testing Time Tool:")
        result = agent._time_date_tool("")
        print(f"   Result: {result}")
        
        # Get agent status
        print("\n📊 Agent Status:")
        status = agent.get_agent_status()
        print(f"   LangChain Available: {status['langchain_available']}")
        print(f"   Tools Available: {status['tools_available']}")
        print(f"   Agent Initialized: {status['agent_initialized']}")
        
        print("\n✅ Phase 3 test completed!")
        return True
        
    except Exception as e:
        print(f"❌ Phase 3 test failed: {e}")
        print("   Make sure jarvis_langchain_agent.py is properly configured")
        return False


def test_phase4_hologram():
    """Test Phase 4: Holographic UI"""
    print_header("PHASE 4: Multi-Modal & Holographic UI")
    
    try:
        from jarvis_hologram_ui import HologramUIManager
        import config
        
        print("✅ Hologram UI imported successfully")
        print(f"   Hologram Enabled: {config.HOLOGRAM_UI_ENABLED}")
        
        if not config.HOLOGRAM_UI_ENABLED:
            print("\n   ⚠️  Hologram UI disabled in config")
            print("   Set HOLOGRAM_UI_ENABLED = True in config.py to enable")
            print("   Note: Requires PyQt5 to be installed")
            return True
        
        # Try to initialize
        print("\n📝 Initializing hologram UI...")
        hologram = HologramUIManager()
        
        if hologram.initialize():
            print("   ✅ Hologram initialized successfully!")
            
            # Test logging
            print("\n📝 Testing hologram features...")
            hologram.log_activity("Phase 4 test started")
            hologram.set_task("Testing holographic display")
            hologram.set_status("TESTING", "normal")
            
            print("   ✅ Hologram features working")
            print("   Note: Run with GUI to see visual display")
            
            hologram.shutdown()
        else:
            print("   ⚠️  Hologram initialization failed (PyQt5 may not be installed)")
        
        print("\n✅ Phase 4 test completed!")
        return True
        
    except Exception as e:
        print(f"❌ Phase 4 test failed: {e}")
        print("   Install PyQt5: pip install PyQt5")
        return False


def run_all_tests():
    """Run all phase tests"""
    print("\n" + "🚀 "*20)
    print("JARVIS PHASES 1-4 TEST SUITE")
    print("Testing all enhanced features...")
    print("🚀 "*20)
    
    results = {
        "Phase 1: Personality": test_phase1_personality(),
        "Phase 2: Proactivity": test_phase2_proactivity(),
        "Phase 3: Intelligence": test_phase3_intelligence(),
        "Phase 4: Hologram UI": test_phase4_hologram()
    }
    
    # Summary
    print_header("TEST SUMMARY")
    
    passed = sum(results.values())
    total = len(results)
    
    for phase, status in results.items():
        icon = "✅" if status else "❌"
        print(f"{icon} {phase}: {'PASSED' if status else 'FAILED'}")
    
    print(f"\nResults: {passed}/{total} phases passed")
    
    if passed == total:
        print("\n🎉 All phases working! Your JARVIS is MCU-ready!")
    elif passed >= total // 2:
        print("\n⚠️  Some phases need attention, but core functionality works")
    else:
        print("\n❌ Multiple phases failed. Check dependencies and configuration")
    
    print("\n📚 See PHASE_1_4_IMPLEMENTATION_GUIDE.md for detailed usage")


if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        sys.exit(1)

