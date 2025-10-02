"""
Enhanced JARVIS Main System - Phases 1-4 Integrated
Iron Man-level JARVIS experience with wit, proactivity, advanced intelligence, and multi-modal UI
Architecture: Enhanced personality + Proactive agent + LangChain + Holographic UI
"""
# Suppress warnings first
import warnings
warnings.filterwarnings('ignore', category=DeprecationWarning)
warnings.filterwarnings('ignore')

import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

import sys
import time
import threading
import random
from datetime import datetime
from typing import Dict, List, Any, Optional, Callable
import config

# Core imports
from jarvis_memory import JarvisMemory
from jarvis_voice import JarvisVoice

# Brain (optional - for fallback processing)
try:
    from jarvis_brain import JarvisBrain
    BRAIN_AVAILABLE = True
except ImportError as e:
    print(f"⚠️  Brain module not available: {e}")
    BRAIN_AVAILABLE = False

# Phase 1: Enhanced Personality & Wit (LOCAL - NO CLOUD!)
try:
    from jarvis_local_personality_engine import personality_engine, enhance_response
    PERSONALITY_ENGINE_AVAILABLE = True
    print("✅ JARVIS Personality Engine ACTIVE - MCU-level wit, sarcasm & humor enabled!")
except ImportError as e:
    print(f"⚠️  Personality engine not available: {e}")
    PERSONALITY_ENGINE_AVAILABLE = False

# AI-Powered Personality Engine (NEW!)
try:
    from jarvis_ai_personality_engine import ai_personality_engine, enhance_response_with_ai
    AI_PERSONALITY_AVAILABLE = True
    print("✅ AI Personality Engine ACTIVE - Local LLM-powered wit and intelligence!")
except ImportError as e:
    print(f"⚠️  AI Personality engine not available: {e}")
    AI_PERSONALITY_AVAILABLE = False

# Web Search Engine (NEW!)
try:
    from jarvis_web_search import web_search_engine
    WEB_SEARCH_AVAILABLE = True
    print("✅ Web Search Engine ACTIVE - Complex query handling enabled!")
except ImportError as e:
    print(f"⚠️  Web Search engine not available: {e}")
    WEB_SEARCH_AVAILABLE = False

# Phase 2: Proactive Agent (DISABLED for now - focusing on core personality)
PROACTIVE_AGENT_AVAILABLE = False
proactive_agent = None

# Phase 3: Advanced Intelligence (Using LOCAL models for speed)
LANGCHAIN_AGENT_AVAILABLE = False

# ML Router (optional - not required for personality)
try:
    from jarvis_ml_router import ml_router_system
    ML_ROUTER_AVAILABLE = True
except ImportError:
    ML_ROUTER_AVAILABLE = False
    ml_router_system = None

# Phase 4: Holographic UI (optional - not required for personality)
try:
    from jarvis_hologram_ui import hologram_ui, initialize_hologram_ui, log_to_hologram, set_hologram_task
    HOLOGRAM_UI_AVAILABLE = True
except ImportError:
    HOLOGRAM_UI_AVAILABLE = False

# Existing enhanced UI (optional)
try:
    from jarvis_enhanced_ui import enhanced_ui
    ENHANCED_UI_AVAILABLE = True
except ImportError:
    ENHANCED_UI_AVAILABLE = False

# Brain for fallback
try:
    from jarvis_brain import JarvisBrain
    BRAIN_AVAILABLE = True
except ImportError:
    BRAIN_AVAILABLE = False

class JarvisEnhancedMain:
    """Enhanced JARVIS main system with Phases 1-4 integrated"""
    
    def __init__(self):
        # Core components
        self.memory = JarvisMemory()
        self.voice = JarvisVoice() if config.VOICE_ACCENT else None
        self.brain = JarvisBrain() if BRAIN_AVAILABLE else None
        
        # Phase 1: Personality Engine
        self.personality_engine = personality_engine if PERSONALITY_ENGINE_AVAILABLE else None
        
        # Phase 2: Proactive Agent
        self.proactive_agent = None  # Initialized later with voice callback
        
        # Phase 3: LangChain Agent (DISABLED - Using LOCAL models)
        self.langchain_agent = None  # DISABLED - No cloud APIs!
        
        # ML Router (optional advanced routing)
        self.ml_router = ml_router_system if ML_ROUTER_AVAILABLE else None
        
        # Omnipresent Integrations (optional IoT, calendar, etc.)
        self.integrations = None  # Not yet implemented in Phase 1-4
        
        # Reliability System (Phase 5 - not yet implemented)
        self.reliability = None  # Phase 5 feature
        
        # Phase 4: Holographic UI
        self.hologram_ui = hologram_ui if HOLOGRAM_UI_AVAILABLE else None
        
        # Enhanced UI
        self.ui = enhanced_ui if ENHANCED_UI_AVAILABLE else None
        
        # System state
        self.system_state = {
            'initialized': False,
            'running': False,
            'mode': 'enhanced',  # enhanced, basic, emergency
            'last_interaction': None,
            'session_start': datetime.now(),
            'total_interactions': 0
        }
        
        # Configuration (LOCAL MODE - Cloud APIs DISABLED!)
        self.config = {
            'use_voice': True,
            'use_ui': True,
            'use_proactive': False,  # DISABLED - No cloud
            'use_ml_routing': False,  # DISABLED - Using simple local routing
            'use_langchain': False,  # DISABLED - No Gemini!
            'use_integrations': False,  # DISABLED for now
            'use_reliability': False,  # DISABLED for now
            'auto_start_proactive': False,
            'auto_start_integrations': False,
            'auto_start_reliability': False
        }
        
        # Performance tracking
        self.stats = {
            'total_requests': 0,
            'successful_responses': 0,
            'failed_responses': 0,
            'proactive_suggestions': 0,
            'integration_usage': 0,
            'fallback_usage': 0,
            'average_response_time': 0,
            'response_times': [],
            'session_duration': 0
        }
        
        # Initialize system
        self._initialize_system()
    
    def _initialize_system(self):
        """Initialize the enhanced JARVIS system"""
        print("🚀 Initializing Enhanced JARVIS System...")
        
        try:
            # Initialize core components
            self._initialize_core_components()
            
            # Initialize enhanced components
            self._initialize_enhanced_components()
            
            # Start background services
            self._start_background_services()
            
            # Mark as initialized
            self.system_state['initialized'] = True
            
            print("✅ Enhanced JARVIS System initialized successfully!")
            print(f"🎯 Mode: {self.system_state['mode'].title()}")
            print(f"🔧 Components: {self._get_active_components()}")
            
        except Exception as e:
            print(f"❌ System initialization error: {e}")
            self.system_state['mode'] = 'emergency'
            self._initialize_emergency_mode()
    
    def _initialize_core_components(self):
        """Initialize core JARVIS components"""
        print("🔧 Initializing core components...")
        
        # Memory system
        if self.memory:
            print("  ✓ Memory system initialized")
        
        # Personality system
        if self.personality_engine:
            print("  ✓ Enhanced personality system initialized")
        
        # Voice system
        if self.voice and self.config['use_voice']:
            print("  ✓ Voice system initialized")
        
        # UI system
        if self.ui and self.config['use_ui']:
            print("  ✓ Enhanced UI system initialized")
    
    def _initialize_enhanced_components(self):
        """Initialize enhanced JARVIS components"""
        print("🚀 Initializing enhanced components...")
        
        # Proactive agent (Layer 0)
        if self.proactive_agent and self.config['use_proactive']:
            print("  ✓ Layer 0: Proactive Agent initialized")
        
        # ML Router
        if self.ml_router and self.config['use_ml_routing']:
            print("  ✓ ML-based Router initialized")
        
        # LangChain Agent
        if self.langchain_agent and self.config['use_langchain']:
            print("  ✓ LangChain Agent initialized")
        
        # Omnipresent Integrations
        if self.integrations and self.config['use_integrations']:
            print("  ✓ Omnipresent Integrations initialized")
        
        # Reliability System
        if self.reliability and self.config['use_reliability']:
            print("  ✓ Reliability System initialized")
    
    def _start_background_services(self):
        """Start background services"""
        print("🔄 Starting background services...")
        
        # Start proactive agent
        if self.config['use_proactive'] and self.config['auto_start_proactive']:
            try:
                self.proactive_agent.start_monitoring(self._handle_proactive_suggestion)
                print("  ✓ Proactive monitoring started")
            except Exception as e:
                print(f"  ⚠️ Proactive monitoring error: {e}")
        
        # Start integrations
        if self.config['use_integrations'] and self.config['auto_start_integrations']:
            try:
                self.integrations.start_background_monitoring()
                print("  ✓ Integration monitoring started")
            except Exception as e:
                print(f"  ⚠️ Integration monitoring error: {e}")
        
        # Start reliability monitoring
        if self.config['use_reliability'] and self.config['auto_start_reliability']:
            try:
                self.reliability.start_monitoring()
                print("  ✓ Reliability monitoring started")
            except Exception as e:
                print(f"  ⚠️ Reliability monitoring error: {e}")
    
    def _initialize_emergency_mode(self):
        """Initialize emergency mode"""
        print("🚨 Initializing emergency mode...")
        
        # Disable enhanced features
        self.config['use_proactive'] = False
        self.config['use_ml_routing'] = False
        self.config['use_langchain'] = False
        self.config['use_integrations'] = False
        
        # Keep only essential components
        self.config['use_reliability'] = True
        
        print("  ✓ Emergency mode activated")
    
    def _get_active_components(self) -> List[str]:
        """Get list of active components"""
        active = []
        
        if self.config['use_proactive'] and self.proactive_agent:
            active.append("Proactive Agent")
        if self.config['use_ml_routing'] and self.ml_router:
            active.append("ML Router")
        if self.config['use_langchain'] and self.langchain_agent:
            active.append("LangChain Agent")
        if self.config['use_integrations'] and self.integrations:
            active.append("Integrations")
        if self.config['use_reliability'] and self.reliability:
            active.append("Reliability System")
        
        return active
    
    def start(self):
        """Start the enhanced JARVIS system"""
        if not self.system_state['initialized']:
            print("❌ System not initialized. Please initialize first.")
            return
        
        self.system_state['running'] = True
        print("🎯 Enhanced JARVIS System started!")
        
        # Display startup message
        startup_message = self._get_startup_message()
        print(f"\n{startup_message}\n")
        
        # Start main interaction loop
        self._main_interaction_loop()
    
    def _get_startup_message(self) -> str:
        """Get startup message with enhanced personality"""
        if self.personality_engine:
            greeting = self.personality_engine.get_contextual_greeting()
        else:
            greeting = f"Good day, {config.USER_NAME}. How may I assist you?"
        
        # Add system status
        system_status = self._get_system_status_summary()
        
        return f"{greeting}\n\n{system_status}"
    
    def _get_system_status_summary(self) -> str:
        """Get system status summary"""
        active_components = self._get_active_components()
        mode = self.system_state['mode'].title()
        
        summary = f"System Status: {mode} Mode\n"
        summary += f"Active Components: {', '.join(active_components)}\n"
        
        if self.reliability:
            health_status = self.reliability._get_overall_health_status()
            summary += f"Health Status: {health_status.title()}\n"
        
        if self.integrations:
            integration_count = self.integrations.get_integration_status()['available_count']
            summary += f"Integrations: {integration_count} active\n"
        
        return summary
    
    def _main_interaction_loop(self):
        """Main interaction loop"""
        print("🎤 Ready for interaction. Speak or type your request...")
        
        while self.system_state['running']:
            try:
                # Get user input
                user_input = self._get_user_input()
                
                if not user_input or user_input.lower() in ['exit', 'quit', 'goodbye']:
                    self._handle_exit()
                    break
                
                # Process request
                response = self._process_request(user_input)
                
                # Display response
                self._display_response(response)
                
                # Update statistics
                self._update_statistics()
                
            except KeyboardInterrupt:
                print("\n🛑 Interrupted by user")
                self._handle_exit()
                break
            except Exception as e:
                print(f"❌ Interaction error: {e}")
                self._handle_error(e)
    
    def _get_user_input(self) -> str:
        """Get user input from voice or text"""
        try:
            if self.config['use_voice'] and self.voice:
                # Try voice input first
                user_input = self.voice.listen_once(timeout=5)
                if user_input:
                    return user_input
            
            # Fallback to text input
            return input("You: ").strip()
            
        except Exception as e:
            print(f"Input error: {e}")
            return input("You: ").strip()
    
    def _process_request(self, user_input: str) -> str:
        """Process user request using enhanced system"""
        start_time = time.time()
        self.stats['total_requests'] += 1
        
        try:
            # Update system state
            self.system_state['last_interaction'] = datetime.now()
            self.system_state['total_interactions'] += 1
            
            # Route request through enhanced system
            if self.system_state['mode'] == 'enhanced':
                response = self._process_enhanced_request(user_input)
            elif self.system_state['mode'] == 'basic':
                response = self._process_basic_request(user_input)
            else:  # emergency
                response = self._process_emergency_request(user_input)
            
            # Track response time
            response_time = time.time() - start_time
            self.stats['response_times'].append(response_time)
            self.stats['average_response_time'] = sum(self.stats['response_times']) / len(self.stats['response_times'])
            
            if response:
                self.stats['successful_responses'] += 1
            else:
                self.stats['failed_responses'] += 1
            
            return response or "I apologize, Mr. Bharadwaj Sir, but I couldn't process that request."
            
        except Exception as e:
            self.stats['failed_responses'] += 1
            print(f"Request processing error: {e}")
            return "I encountered an error processing your request, Mr. Bharadwaj Sir. Please try again."
    
    def _detect_context_type(self, user_input: str) -> str:
        """Detect the context type of the user input"""
        query_lower = user_input.lower()
        
        # Math/calculation queries
        if any(word in query_lower for word in ['solve', 'equation', 'derivative', 'integral', 'calculate', 'math', 'what is']):
            if any(word in query_lower for word in ['+', '-', '*', '/', '=', '^', 'x^', 'derivative', 'integral']):
                return 'math'
        
        # Personal questions
        if any(phrase in query_lower for phrase in ['who am i', 'who are you', 'my name', 'my age', 'my birthday', 'my parents', 'my family', 'my friends']):
            return 'personal'
        
        # Joke/humor requests
        if any(word in query_lower for word in ['joke', 'funny', 'humor', 'laugh', 'make me laugh']):
            return 'joke'
        
        # Time/date queries
        if any(word in query_lower for word in ['time', 'date', 'clock', 'hour', 'minute', 'today', 'tomorrow', 'yesterday']):
            return 'time'
        
        # Web search queries
        if any(word in query_lower for word in ['latest', 'recent', 'news', 'current', 'what is', 'who is', 'when did', 'where is', 'how does']):
            return 'web_search'
        
        return 'general'
    
    def _try_local_personal_info(self, query: str) -> Optional[str]:
        """Try to answer using LOCAL personality engine - INSTANT responses with wit!"""
        try:
            # Use the LOCAL personality engine (fast + witty!)
            if self.personality_engine:
                # Generate witty response using local models
                response = self.personality_engine.generate_witty_response(
                    query=query,
                    base_response="",  # Let it generate from scratch
                    context={'query_type': 'voice_command'}
                )
                
                # If we got a meaningful response, return it
                if response and len(response) > 10:
                    return response
            
            return None
        except Exception as e:
            print(f"[LOCAL INFO] Error: {e}")
            return None
    
    def _process_enhanced_request(self, user_input: str) -> str:
        """Process request using enhanced system WITH AI-POWERED PERSONALITY! 🎭"""
        try:
            # Handle time/date queries directly first (before web search)
            query_lower = user_input.lower()
            if any(word in query_lower for word in ['time', 'date', 'day', 'month', 'year', 'clock', 'hour', 'minute', 'today', 'tomorrow', 'yesterday']):
                # Direct time/date handling
                from datetime import datetime
                now = datetime.now()
                
                if 'time' in query_lower:
                    time_str = now.strftime('%I:%M %p')
                    if AI_PERSONALITY_AVAILABLE:
                        return enhance_response_with_ai(user_input, f"The current time is {time_str}", 'time')
                    return f"The current time is {time_str}, Sir."
                elif 'date' in query_lower:
                    date_str = now.strftime('%A, %B %d, %Y')
                    if AI_PERSONALITY_AVAILABLE:
                        return enhance_response_with_ai(user_input, f"Today is {date_str}", 'date')
                    return f"Today is {date_str}, Sir."
                elif 'day' in query_lower:
                    day_str = now.strftime('%A')
                    if AI_PERSONALITY_AVAILABLE:
                        return enhance_response_with_ai(user_input, f"Today is {day_str}", 'day')
                    return f"Today is {day_str}, Sir."
                elif 'month' in query_lower:
                    month_str = now.strftime('%B')
                    if AI_PERSONALITY_AVAILABLE:
                        return enhance_response_with_ai(user_input, f"It is {month_str}", 'month')
                    return f"It is {month_str}, Sir."
                elif 'year' in query_lower:
                    year_str = now.strftime('%Y')
                    if AI_PERSONALITY_AVAILABLE:
                        return enhance_response_with_ai(user_input, f"It is {year_str}", 'year')
                    return f"It is {year_str}, Sir."
            
            # Check if this is a complex query that needs web search
            if WEB_SEARCH_AVAILABLE and web_search_engine.is_complex_query(user_input):
                print("🌐 Complex query detected - using web search...")
                web_response = web_search_engine.search_with_progress(user_input)
                if web_response and "couldn't find" not in web_response.lower():
                    # Enhance web search result with AI personality
                    if AI_PERSONALITY_AVAILABLE:
                        return enhance_response_with_ai(user_input, web_response, 'web_search')
                    return web_response
            
            # Try AI-powered personality engine first (NEW!)
            if AI_PERSONALITY_AVAILABLE:
                # Determine context type
                context_type = self._detect_context_type(user_input)
                
                # Get base response from existing systems
                base_response = None
                
                # Try local personal info first
                local_response = self._try_local_personal_info(user_input)
                if local_response:
                    base_response = local_response
                # Try brain
                elif self.brain and BRAIN_AVAILABLE:
                    brain_response = self.brain.process_command(user_input)
                    if brain_response and brain_response.strip():
                        base_response = brain_response
                # Try simple fallback
                else:
                    base_response = self._simple_fallback_handler(user_input)
                
                # Enhance with AI personality
                if base_response:
                    return enhance_response_with_ai(user_input, base_response, context_type)
                else:
                    # Generate pure AI response
                    return enhance_response_with_ai(user_input, "", context_type)
            
            # Fallback to original system if AI not available
            # Try local personal info first (instant, no API needed)
            local_response = self._try_local_personal_info(user_input)
            if local_response:
                return local_response
            
            # ✨ USE THE BRAIN! (Has full personality integration!)
            # This is the key - the brain has wit, sarcasm, and humor!
            if self.brain and BRAIN_AVAILABLE:
                response = self.brain.process_command(user_input)
                if response and response.strip():
                    return response
            
            # Simple fallback for basic queries (when brain isn't available)
            fallback_response = self._simple_fallback_handler(user_input)
            if fallback_response:
                return fallback_response
            
            # Try LangChain agent (if available)
            if self.config['use_langchain'] and self.langchain_agent and self.langchain_agent.is_available():
                response = self.langchain_agent.process_request(user_input)
                if response and "technical difficulties" not in response.lower():
                    return response
            
            # Try ML router
            if self.config['use_ml_routing'] and self.ml_router and self.ml_router.is_available():
                response = self.ml_router.route_request(user_input)
                if response:
                    return response
            
            # Fallback to reliability system
            if self.config['use_reliability'] and self.reliability:
                response = self.reliability.handle_request(user_input)
                if response:
                    return response
            
            return None
            
        except Exception as e:
            print(f"Enhanced request processing error: {e}")
            return None
    
    def _simple_fallback_handler(self, query: str) -> Optional[str]:
        """Simple fallback when personality engine isn't loaded"""
        try:
            query_lower = query.lower()
            
            # Joke (ensure humor even without full personality)
            if any(k in query_lower for k in ['joke', 'make me laugh', 'funny']):
                jokes = [
                    "I would tell you a concurrency joke, Sir, but you'd get it at the same time as I do.",
                    "Why did the developer go broke? Because he used up all his cache—naturally.",
                    "I tried to debug life, Mr. Bharadwaj. Turns out it's a feature, not a bug.",
                ]
                return random.choice(jokes)

            # Time
            if 'time' in query_lower:
                from datetime import datetime
                return f"The current time is {datetime.now().strftime('%I:%M %p')}, Sir."
            
            # Date
            if 'date' in query_lower or 'today' in query_lower:
                from datetime import datetime
                return f"Today is {datetime.now().strftime('%A, %B %d, %Y')}, Sir."
            
            # Name
            if 'my name' in query_lower or 'what is my name' in query_lower:
                return "Your name is Rishabh Bharadwaj R, Sir."
            
            # Brother
            if 'brother' in query_lower:
                return "Your brother's name is Sai Rakshith Ravi, Sir. He is 5 years older than you."
            
            # Work/Job
            if 'work' in query_lower or 'job' in query_lower:
                return "You work at SpeakUp as a Software Engineer, Sir."
            
            # Father
            if 'father' in query_lower or 'dad' in query_lower:
                return "Your father is Ravi Krishnamurthy, an Electronics Engineer, Sir."
            
            # Mother
            if 'mother' in query_lower or 'mom' in query_lower:
                return "Your mother is R S Roopa, who holds a double degree in MA Kannada, Sir."
            
            # Family
            if 'family' in query_lower:
                return "Your family consists of your father Ravi Krishnamurthy, mother R S Roopa, and elder brother Sai Rakshith Ravi, Sir."
            
            # Age
            if 'age' in query_lower or 'old' in query_lower:
                return "You are 22 years old, Sir. You were born on October 31, 2003."
            
            # Friends
            if 'friend' in query_lower:
                return "Your closest friends are Dhatri and Shashank B R, Sir."
            
            # Goal/Dream
            if 'goal' in query_lower or 'dream' in query_lower:
                return "Your goals are to reach the epitome of success and buy Mercedes cars, Sir."
            
            return None
        except:
            return None
    
    def _process_basic_request(self, user_input: str) -> str:
        """Process request using basic system WITH PERSONALITY! 🎭"""
        try:
            # ✨ USE THE BRAIN! (Has full personality!)
            if self.brain and BRAIN_AVAILABLE:
                response = self.brain.process_command(user_input)
                if response and response.strip():
                    return response
            
            # Fallback: Use reliability system for basic processing
            if self.reliability:
                return self.reliability.handle_request(user_input)
            
            return None
            
        except Exception as e:
            print(f"Basic request processing error: {e}")
            return None
    
    def _process_emergency_request(self, user_input: str) -> str:
        """Process request using emergency mode"""
        try:
            # Use reliability system emergency mode
            if self.reliability:
                return self.reliability.handle_request(user_input)
            
            return "Emergency mode: Limited functionality available."
            
        except Exception as e:
            print(f"Emergency request processing error: {e}")
            return "Emergency mode error."
    
    def _display_response(self, response: str):
        """Display response to user"""
        try:
            # Display in UI
            if self.config['use_ui'] and self.ui:
                self.ui.display_jarvis_response(response, status="completed")
            else:
                print(f"JARVIS: {response}")
            
            # Speak response (TTS)
            if self.config['use_voice'] and self.voice:
                self.voice.speak(response)
            
        except Exception as e:
            print(f"Response display error: {e}")
            print(f"JARVIS: {response}")
    
    def _handle_proactive_suggestion(self, suggestion: str, suggestion_type: str):
        """Handle proactive suggestion from Layer 0"""
        try:
            self.stats['proactive_suggestions'] += 1
            
            # Display proactive suggestion
            print(f"\n💡 Proactive Suggestion ({suggestion_type}): {suggestion}\n")
            
            # Optionally speak the suggestion
            if self.config['use_voice'] and self.voice:
                self.voice.speak(suggestion)
            
        except Exception as e:
            print(f"Proactive suggestion error: {e}")
    
    def _update_statistics(self):
        """Update system statistics"""
        try:
            # Update session duration
            session_duration = datetime.now() - self.system_state['session_start']
            self.stats['session_duration'] = session_duration.total_seconds()
            
        except Exception as e:
            print(f"Statistics update error: {e}")
    
    def _handle_exit(self):
        """Handle system exit"""
        print("\n🛑 Shutting down Enhanced JARVIS System...")
        
        # Stop background services
        self._stop_background_services()
        
        # Display session summary
        self._display_session_summary()
        
        # Mark as not running
        self.system_state['running'] = False
        
        print("👋 Goodbye, Mr. Bharadwaj Sir. Enhanced JARVIS System shut down.")
    
    def _stop_background_services(self):
        """Stop background services"""
        try:
            # Stop proactive agent
            if self.proactive_agent:
                self.proactive_agent.stop_monitoring()
            
            # Stop integrations
            if self.integrations:
                self.integrations.stop_background_monitoring()
            
            # Stop reliability monitoring
            if self.reliability:
                self.reliability.stop_monitoring()
            
            print("  ✓ Background services stopped")
            
        except Exception as e:
            print(f"  ⚠️ Error stopping background services: {e}")
    
    def _display_session_summary(self):
        """Display session summary"""
        try:
            session_duration = self.stats['session_duration']
            total_requests = self.stats['total_requests']
            successful_responses = self.stats['successful_responses']
            proactive_suggestions = self.stats['proactive_suggestions']
            
            print(f"\n📊 Session Summary:")
            print(f"  Duration: {session_duration:.1f} seconds")
            print(f"  Total Requests: {total_requests}")
            print(f"  Successful Responses: {successful_responses}")
            print(f"  Proactive Suggestions: {proactive_suggestions}")
            
            if total_requests > 0:
                success_rate = (successful_responses / total_requests) * 100
                print(f"  Success Rate: {success_rate:.1f}%")
            
        except Exception as e:
            print(f"Session summary error: {e}")
    
    def _handle_error(self, error: Exception):
        """Handle system errors"""
        try:
            print(f"System error: {error}")
            
            # Update error statistics
            self.stats['failed_responses'] += 1
            
            # Check if we need to switch to emergency mode
            if self.stats['failed_responses'] > 5:
                print("🚨 Too many errors. Switching to emergency mode...")
                self.system_state['mode'] = 'emergency'
                self._initialize_emergency_mode()
            
        except Exception as e:
            print(f"Error handling error: {e}")
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get comprehensive system status"""
        return {
            'system_state': self.system_state,
            'config': self.config,
            'stats': self.stats,
            'active_components': self._get_active_components(),
            'component_status': {
                'proactive_agent': self.proactive_agent.get_stats() if self.proactive_agent else None,
                'ml_router': self.ml_router.get_routing_stats() if self.ml_router else None,
                'langchain_agent': self.langchain_agent.get_agent_status() if self.langchain_agent else None,
                'integrations': self.integrations.get_integration_status() if self.integrations else None,
                'reliability': self.reliability.get_system_status() if self.reliability else None
            }
        }
    
    def get_enhanced_summary(self) -> str:
        """Get enhanced system summary"""
        summary = f"Enhanced JARVIS System Summary:\n"
        summary += f"Mode: {self.system_state['mode'].title()}\n"
        summary += f"Session Duration: {self.stats['session_duration']:.1f} seconds\n"
        summary += f"Total Interactions: {self.system_state['total_interactions']}\n"
        summary += f"Success Rate: {(self.stats['successful_responses'] / max(self.stats['total_requests'], 1)) * 100:.1f}%\n"
        summary += f"Proactive Suggestions: {self.stats['proactive_suggestions']}\n"
        summary += f"Active Components: {', '.join(self._get_active_components())}\n"
        
        return summary
    
    def is_running(self) -> bool:
        """Check if system is running"""
        return self.system_state['running']
    
    def is_initialized(self) -> bool:
        """Check if system is initialized"""
        return self.system_state['initialized']

def main():
    """Main entry point for Enhanced JARVIS"""
    print("🚀 Starting Enhanced JARVIS System...")
    
    try:
        # Create enhanced JARVIS instance
        jarvis = JarvisEnhancedMain()
        
        # Start the system
        jarvis.start()
        
    except KeyboardInterrupt:
        print("\n🛑 Enhanced JARVIS System interrupted by user")
    except Exception as e:
        print(f"❌ Enhanced JARVIS System error: {e}")
    finally:
        print("👋 Enhanced JARVIS System terminated")

if __name__ == "__main__":
    main()
