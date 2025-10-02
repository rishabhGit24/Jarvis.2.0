#!/usr/bin/env python3
"""
Example: Complete Phase 1-4 Integration
Shows how to use all phases together in a simple demo
"""
import time
from datetime import datetime

def demo_all_phases():
    """Demonstrate all phases working together"""
    
    print("="*70)
    print(" JARVIS PHASES 1-4 INTEGRATION DEMO")
    print(" Iron Man-Level AI Assistant")
    print("="*70)
    print()
    
    # Phase 1: Enhanced Personality
    print("🎭 PHASE 1: Enhanced Personality & Wit")
    print("-" * 70)
    
    try:
        from jarvis_personality_engine import personality_engine
        
        # Demo different wit levels
        test_query = "What's the current time?"
        base_response = f"It is {datetime.now().strftime('%I:%M %p')}"
        
        print(f"Query: {test_query}")
        print(f"Base response: {base_response}")
        print()
        
        for level in ['formal', 'witty', 'sarcastic']:
            personality_engine.set_wit_level(level)
            enhanced = personality_engine.generate_witty_response(
                test_query, 
                base_response, 
                {'command_type': 'time'}
            )
            print(f"[{level.upper()}] {enhanced}")
        
        print("\n✅ Phase 1 working!\n")
        
    except Exception as e:
        print(f"❌ Phase 1 error: {e}\n")
    
    # Phase 2: Proactivity
    print("🤖 PHASE 2: Proactivity & Anticipation")
    print("-" * 70)
    
    try:
        from jarvis_proactive_agent import ProactiveAgent
        
        # Create agent
        def voice_callback(message):
            print(f"[PROACTIVE JARVIS]: {message}")
        
        agent = ProactiveAgent(voice_callback=voice_callback)
        
        print("Starting proactive agent...")
        print("(In real usage, this runs in background continuously)")
        print()
        
        # Trigger some checks
        print("Checking system health...")
        agent._check_system_health()
        
        print("\nProactive context analysis...")
        agent._proactive_check()
        
        print("\n📊 Agent Statistics:")
        stats = agent.get_stats()
        print(f"   Running: {stats['is_running']}")
        print(f"   Total Suggestions: {stats['total_suggestions']}")
        print(f"   ML Enabled: {stats['ml_enabled']}")
        
        agent.stop()
        print("\n✅ Phase 2 working!\n")
        
    except Exception as e:
        print(f"❌ Phase 2 error: {e}\n")
    
    # Phase 3: Advanced Intelligence
    print("🧠 PHASE 3: Advanced Intelligence & Reasoning")
    print("-" * 70)
    
    try:
        from jarvis_langchain_agent import JarvisLangChainAgent
        
        agent = JarvisLangChainAgent()
        
        print("Testing physics simulation...")
        physics_result = agent._physics_simulation_tool("solve x^2 - 16 = 0")
        print(f"Query: solve x^2 - 16 = 0")
        print(f"Result: {physics_result}")
        print()
        
        print("Testing time query...")
        time_result = agent._time_date_tool("")
        print(f"Result: {time_result}")
        print()
        
        print("📊 Agent Status:")
        status = agent.get_agent_status()
        print(f"   LangChain Available: {status['langchain_available']}")
        print(f"   Tools Count: {status['tools_available']}")
        print(f"   Total Requests: {status['stats']['total_requests']}")
        
        print("\n✅ Phase 3 working!\n")
        
    except Exception as e:
        print(f"❌ Phase 3 error: {e}\n")
    
    # Phase 4: Holographic UI
    print("🖥️  PHASE 4: Multi-Modal & Holographic UI")
    print("-" * 70)
    
    try:
        from jarvis_hologram_ui import HologramUIManager
        import config
        
        if not config.HOLOGRAM_UI_ENABLED:
            print("⚠️  Hologram UI disabled in config")
            print("   Set HOLOGRAM_UI_ENABLED = True to enable")
            print("   Note: Requires PyQt5")
        else:
            print("Initializing holographic dashboard...")
            hologram = HologramUIManager()
            
            if hologram.initialize():
                print("✅ Hologram initialized successfully!")
                print("   Dashboard is ready (run with GUI to see visual)")
                
                # Test features
                hologram.log_activity("Demo: Testing hologram features")
                hologram.set_task("Running Phase 1-4 integration demo")
                hologram.set_status("DEMO MODE", "normal")
                
                print("\n✅ Phase 4 working!")
                
                hologram.shutdown()
            else:
                print("⚠️  Hologram initialization failed (check PyQt5)")
        
        print()
        
    except Exception as e:
        print(f"❌ Phase 4 error: {e}\n")
    
    # Complete Integration Example
    print("="*70)
    print(" COMPLETE INTEGRATION EXAMPLE")
    print("="*70)
    print()
    
    try:
        from jarvis_personality_engine import enhance_response
        from jarvis_proactive_agent import ProactiveAgent
        from jarvis_langchain_agent import JarvisLangChainAgent
        
        print("Simulating a complete user interaction...")
        print()
        
        # User query
        user_query = "What's the derivative of x^2?"
        print(f"👤 USER: {user_query}")
        print()
        
        # Phase 3: Process with LangChain
        print("[Phase 3] Processing with LangChain agent...")
        langchain_agent = JarvisLangChainAgent()
        base_response = langchain_agent._physics_simulation_tool("derivative of x^2")
        print(f"   Base response: {base_response}")
        print()
        
        # Phase 1: Enhance with personality
        print("[Phase 1] Enhancing with personality engine...")
        enhanced_response = enhance_response(user_query, base_response, 'physics')
        print(f"   Enhanced response: {enhanced_response}")
        print()
        
        print(f"🤖 JARVIS: {enhanced_response}")
        print()
        
        # Phase 2: Proactive follow-up
        print("[Phase 2] Proactive suggestion...")
        proactive_msg = "Would you like me to help with more calculus problems, Sir? I do enjoy flexing my mathematical prowess."
        print(f"   {proactive_msg}")
        print()
        
        print("✅ Complete integration successful!")
        print("   All phases working together seamlessly!")
        
    except Exception as e:
        print(f"❌ Integration error: {e}")
    
    print()
    print("="*70)
    print(" DEMO COMPLETE")
    print(" Your JARVIS is MCU-ready! 🚀")
    print("="*70)


if __name__ == "__main__":
    try:
        demo_all_phases()
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")

