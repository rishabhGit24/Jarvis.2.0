"""
LangChain Agent Integration for JARVIS - Phase 3 Enhanced
Agentic workflow with advanced memory management and tool chaining
Enables proactive, multi-step reasoning like Iron Man's JARVIS
PHASE 3 ENHANCEMENTS: SymPy physics simulations, web search, Grok integration
"""
import os
import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Callable
import config
from jarvis_memory import JarvisMemory
from jarvis_butler_personality import JarvisButlerPersonality

# Phase 3: SymPy for physics/math simulations
try:
    import sympy as sp
    from sympy import symbols, solve, simplify, diff, integrate, latex
    SYMPY_AVAILABLE = True
except ImportError:
    SYMPY_AVAILABLE = False
    print("[PHASE3] SymPy not available. Physics simulations disabled.")

# Phase 3: Web search capability
try:
    import requests
    from bs4 import BeautifulSoup
    WEB_SEARCH_AVAILABLE = True
except ImportError:
    WEB_SEARCH_AVAILABLE = False
    print("[PHASE3] Web search dependencies not available.")

# LangChain imports (with fallbacks)
try:
    from langchain.agents import initialize_agent, AgentType, Tool
    from langchain.memory import ConversationBufferMemory, ConversationSummaryMemory
    from langchain.schema import BaseMessage, HumanMessage, AIMessage
    from langchain_core.callbacks import BaseCallbackHandler
    from langchain.callbacks.manager import CallbackManager
    LANGCHAIN_AVAILABLE = True
except ImportError as e:
    LANGCHAIN_AVAILABLE = False
    print(f"[LANGCHAIN] LangChain not available. Using fallback implementation. Error: {e}")
    
    # Define dummy classes for when LangChain isn't available
    class BaseCallbackHandler:
        pass
    class CallbackManager:
        def __init__(self, handlers):
            pass

# Google Gemini integration
try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    GEMINI_LANGCHAIN_AVAILABLE = True
except ImportError:
    GEMINI_LANGCHAIN_AVAILABLE = False
    print("[LANGCHAIN] Google Gemini LangChain integration not available.")

class JarvisCallbackHandler(BaseCallbackHandler):
    """Custom callback handler for JARVIS agent"""
    
    def __init__(self):
        self.actions = []
        self.observations = []
    
    def on_agent_action(self, action, **kwargs):
        """Called when agent takes an action"""
        self.actions.append(action)
        print(f"[LANGCHAIN] Agent action: {action.tool} - {action.tool_input}")
    
    def on_agent_finish(self, finish, **kwargs):
        """Called when agent finishes"""
        print(f"[LANGCHAIN] Agent finished: {finish.return_values}")
    
    def on_tool_start(self, serialized, input_str, **kwargs):
        """Called when tool starts"""
        print(f"[LANGCHAIN] Tool started: {serialized['name']}")
    
    def on_tool_end(self, output, **kwargs):
        """Called when tool ends"""
        self.observations.append(output)
        print(f"[LANGCHAIN] Tool output: {output}")

class JarvisLangChainAgent:
    """LangChain-powered agent for JARVIS with advanced capabilities"""
    
    def __init__(self):
        self.memory = JarvisMemory()
        self.butler_personality = JarvisButlerPersonality()
        self.langchain_available = LANGCHAIN_AVAILABLE
        self.gemini_available = GEMINI_LANGCHAIN_AVAILABLE
        
        # Agent components
        self.llm = None
        self.agent = None
        self.memory_buffer = None
        self.tools = []
        self.callback_handler = JarvisCallbackHandler()
        
        # Agent configuration
        self.agent_config = {
            'max_iterations': 15,  # Increased to handle complex queries
            'verbose': False,  # Reduced verbosity for cleaner output
            'return_intermediate_steps': False,  # Cleaner terminal output
            'handle_parsing_errors': True
        }
        
        # Performance tracking
        self.stats = {
            'total_requests': 0,
            'successful_responses': 0,
            'tool_usage': {},
            'average_response_time': 0,
            'response_times': [],
            'agent_iterations': 0
        }
        
        # Initialize agent if LangChain is available
        if self.langchain_available:
            self._initialize_agent()
        else:
            print("[LANGCHAIN] LangChain not available. Using fallback implementation.")
    
    def _initialize_agent(self):
        """Initialize LangChain agent with tools and memory"""
        try:
            # Initialize LLM
            if self.gemini_available:
                self.llm = ChatGoogleGenerativeAI(
                    model="gemini-2.0-flash-exp",
                    temperature=0.4,
                    max_tokens=300,
                    google_api_key=config.GEMINI_API_KEY
                )
            else:
                print("[LANGCHAIN] Gemini not available. Agent initialization failed.")
                return
            
            # Initialize memory
            self.memory_buffer = ConversationBufferMemory(
                memory_key="chat_history",
                return_messages=True,
                output_key="output"
            )
            
            # Define tools
            self._define_tools()
            
            # Initialize agent
            self.agent = initialize_agent(
                tools=self.tools,
                llm=self.llm,
                agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
                memory=self.memory_buffer,
                verbose=True,
                max_iterations=self.agent_config['max_iterations'],
                return_intermediate_steps=self.agent_config['return_intermediate_steps'],
                handle_parsing_errors=self.agent_config['handle_parsing_errors'],
                callback_manager=CallbackManager([self.callback_handler])
            )
            
            # Reduced verbosity
            if os.getenv('JARVIS_DEBUG', 'false').lower() == 'true':
                print("[LANGCHAIN] Agent initialized successfully.")
            
        except Exception as e:
            print(f"[LANGCHAIN] Error initializing agent: {e}")
            self.langchain_available = False
    
    def _define_tools(self):
        """Define tools for the agent"""
        try:
            # Weather tool
            weather_tool = Tool(
                name="Weather",
                description="Get current weather information and forecasts",
                func=self._weather_tool
            )
            
            # System status tool
            system_tool = Tool(
                name="SystemStatus",
                description="Check system performance, CPU, memory, and other system metrics",
                func=self._system_status_tool
            )
            
            # File search tool
            file_search_tool = Tool(
                name="FileSearch",
                description="Search for files and directories on the system",
                func=self._file_search_tool
            )
            
            # Web search tool
            web_search_tool = Tool(
                name="WebSearch",
                description="Search the internet for information",
                func=self._web_search_tool
            )
            
            # Calendar tool
            calendar_tool = Tool(
                name="Calendar",
                description="Manage calendar events and schedules",
                func=self._calendar_tool
            )
            
            # Personal Info tool
            personal_info_tool = Tool(
                name="PersonalInfo",
                description="Get personal information about the user (name, location, interests, etc.). IMPORTANT: User lives in Bangalore, India.",
                func=self._personal_info_tool
            )
            
            # Personal notes tool
            notes_tool = Tool(
                name="PersonalNotes",
                description="Manage personal notes and reminders",
                func=self._personal_notes_tool
            )
            
            # Calculator tool
            calculator_tool = Tool(
                name="Calculator",
                description="Perform mathematical calculations",
                func=self._calculator_tool
            )
            
            # Time and date tool
            time_tool = Tool(
                name="TimeDate",
                description="Get current time, date, and timezone information",
                func=self._time_date_tool
            )
            
            # PHASE 3: Physics simulation tool (SymPy)
            physics_tool = Tool(
                name="PhysicsSimulation",
                description="Solve physics equations, calculus problems, and mathematical simulations using SymPy. Perfect for quantum physics and astrophysics queries.",
                func=self._physics_simulation_tool
            )
            
            # PHASE 3: Enhanced web search with scraping
            enhanced_web_search_tool = Tool(
                name="EnhancedWebSearch",
                description="Advanced web search with content extraction for real-time information on AI, technology, and emerging trends",
                func=self._enhanced_web_search_tool
            )
            
            self.tools = [
                weather_tool,
                system_tool,
                file_search_tool,
                web_search_tool,
                calendar_tool,
                personal_info_tool,
                notes_tool,
                calculator_tool,
                time_tool,
                physics_tool if SYMPY_AVAILABLE and config.ENABLE_PHYSICS_SIMULATIONS else None,
                enhanced_web_search_tool if WEB_SEARCH_AVAILABLE and config.ENABLE_WEB_SEARCH else None
            ]
            
            # Filter out None tools
            self.tools = [tool for tool in self.tools if tool is not None]
            
            # Reduced verbosity - only print in debug mode
            if os.getenv('JARVIS_DEBUG', 'false').lower() == 'true':
                print(f"[LANGCHAIN] Defined {len(self.tools)} tools for the agent.")
            
        except Exception as e:
            print(f"[LANGCHAIN] Error defining tools: {e}")
            self.tools = []
    
    def _weather_tool(self, query: str) -> str:
        """Weather information tool"""
        try:
            from jarvis_weather import JarvisWeather
            weather = JarvisWeather()
            return weather.get_weather_summary()
        except Exception as e:
            return f"Error getting weather information: {e}"
    
    def _system_status_tool(self, query: str) -> str:
        """System status tool"""
        try:
            import psutil
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            status = f"System Status:\n"
            status += f"CPU: {cpu_percent}%\n"
            status += f"Memory: {memory.percent}% ({memory.used // (1024**3)} GB / {memory.total // (1024**3)} GB)\n"
            status += f"Disk: {disk.percent}% ({disk.used // (1024**3)} GB / {disk.total // (1024**3)} GB)"
            
            return status
        except Exception as e:
            return f"Error getting system status: {e}"
    
    def _file_search_tool(self, query: str) -> str:
        """File search tool"""
        try:
            from jarvis_files import JarvisFileManager
            file_manager = JarvisFileManager()
            files = file_manager.find_files(query)
            
            if not files:
                return f"No files found matching '{query}'"
            
            if len(files) == 1:
                return f"Found file: {files[0]}"
            else:
                result = f"Found {len(files)} files:\n"
                for i, file_path in enumerate(files[:5], 1):
                    result += f"{i}. {file_path}\n"
                if len(files) > 5:
                    result += f"... and {len(files) - 5} more files"
                return result
        except Exception as e:
            return f"Error searching files: {e}"
    
    def _web_search_tool(self, query: str) -> str:
        """Web search tool"""
        try:
            import requests
            from bs4 import BeautifulSoup
            
            # Simple web search implementation
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(search_url, headers=headers)
            if response.status_code == 200:
                return f"Web search completed for: {query}"
            else:
                return f"Web search failed for: {query}"
        except Exception as e:
            return f"Error performing web search: {e}"
    
    def _calendar_tool(self, query: str) -> str:
        """Calendar management tool"""
        try:
            # This would integrate with Google Calendar API in a real implementation
            return f"Calendar functionality would be implemented here for: {query}"
        except Exception as e:
            return f"Error with calendar: {e}"
    
    def _personal_info_tool(self, query: str) -> str:
        """Get comprehensive personal information about the user"""
        try:
            # Load complete bio from file
            with open('personal_info.txt', 'r', encoding='utf-8') as f:
                bio_text = f.read()
            
            # Extract key information
            info = f"""
            User: Rishabh Bharadwaj R
            Location: Bangalore, India (born and raised here)
            Age: 22 (born October 31, 2003)
            Current Role: Software Engineer at SpeakUp
            Education: Global Academy of Technology, Information Science
            
            Best Friends from School: Dhatri, Amrita, Prerana, Anagha, Ananya, Varsha
            Best Friends from College: Shashank B R, Namratha Rao (past romantic interest)
            Close Friends: Aditya, Ishwar (from PUC)
            
            Family:
            - Father: Ravi Krishnamurthy (Electronics Engineer)
            - Mother: R S Roopa (MA Kannada)
            - Brother: Sai Rakshith Ravi (5 years older, Cricket player)
            - Cousins: Mohit Sharma, Sudhi, Vismay, Vanditha
            
            Mentor: Mr. Anand Panduranga (helped with branch change)
            
            Interests: AI, Astrophysics, Quantum Physics, Time Travel, Coding, Fitness
            Role Models: Albert Einstein, Elon Musk, Steve Jobs, Stephen Hawking, Nikola Tesla
            Goals: Success in technology, buy Mercedes cars, help the world
            
            Schools: Little Flower Public School, Jain College (PUC)
            
            Note: User lives in BANGALORE, INDIA. Always use Bangalore as default location.
            
            Full bio excerpt: {bio_text[:500]}...
            """
            return info
        except Exception as e:
            return f"User: Rishabh Bharadwaj R. Lives in Bangalore, India. Best friends: Dhatri, Shashank B R. Family: Ravi, Roopa, Sai Rakshith. Software Engineer at SpeakUp."
    
    def _personal_notes_tool(self, query: str) -> str:
        """Personal notes and memory retrieval tool"""
        try:
            # Try to retrieve relevant information from memory
            context = self.memory.get_user_context()
            if context and len(context) > 10:
                return f"Retrieved from memory: {context}"
            else:
                # If no memory, return a helpful message
                return "No specific notes found in memory. Use PersonalInfo tool for user information."
        except Exception as e:
            return f"Memory retrieval: No notes available. Use PersonalInfo tool instead."
    
    def _calculator_tool(self, query: str) -> str:
        """Calculator tool"""
        try:
            # Simple calculator implementation
            result = eval(query)
            return f"Calculation result: {result}"
        except Exception as e:
            return f"Error in calculation: {e}"
    
    def _time_date_tool(self, query: str) -> str:
        """Time and date tool"""
        try:
            now = datetime.now()
            return f"Current time: {now.strftime('%I:%M %p on %A, %B %d, %Y')}"
        except Exception as e:
            return f"Error getting time: {e}"
    
    def _physics_simulation_tool(self, query: str) -> str:
        """
        PHASE 3: Physics and math simulation using SymPy
        Handles equations, calculus, quantum physics, etc.
        """
        if not SYMPY_AVAILABLE:
            return "Physics simulation tool not available. SymPy not installed."
        
        try:
            # Parse query for physics/math operations
            query_lower = query.lower()
            
            # Example: "solve x^2 + 2x + 1 = 0"
            if 'solve' in query_lower and '=' in query:
                # Extract equation
                equation_str = query.split('solve')[-1].strip()
                
                # Define symbols
                x, y, z, t = symbols('x y z t')
                
                # Parse and solve equation
                # Simple substitution for basic equations
                equation_str = equation_str.replace('=', '-(') + ')'
                equation_str = equation_str.replace('^', '**')
                
                try:
                    expr = sp.sympify(equation_str)
                    solutions = solve(expr, x)
                    return f"Solutions: {solutions}"
                except Exception:
                    return f"Could not parse equation: {equation_str}"
            
            # Derivative: "derivative of x^2 + 3x"
            elif 'derivative' in query_lower or 'differentiate' in query_lower:
                expr_str = query_lower.split('of')[-1].strip() if 'of' in query_lower else query
                expr_str = expr_str.replace('^', '**')
                
                try:
                    x = symbols('x')
                    expr = sp.sympify(expr_str)
                    derivative = diff(expr, x)
                    return f"Derivative: {derivative} (LaTeX: {latex(derivative)})"
                except Exception as e:
                    return f"Error computing derivative: {e}"
            
            # Integral: "integrate x^2"
            elif 'integrate' in query_lower or 'integral' in query_lower:
                expr_str = query_lower.split('integrate')[-1].strip() if 'integrate' in query_lower else query.split('integral')[-1].strip()
                expr_str = expr_str.replace('^', '**')
                
                try:
                    x = symbols('x')
                    expr = sp.sympify(expr_str)
                    integral = integrate(expr, x)
                    return f"Integral: {integral} (LaTeX: {latex(integral)})"
                except Exception as e:
                    return f"Error computing integral: {e}"
            
            # Simplify expressions
            elif 'simplify' in query_lower:
                expr_str = query_lower.split('simplify')[-1].strip()
                expr_str = expr_str.replace('^', '**')
                
                try:
                    expr = sp.sympify(expr_str)
                    simplified = simplify(expr)
                    return f"Simplified: {simplified}"
                except Exception as e:
                    return f"Error simplifying: {e}"
            
            # Quantum physics constants
            elif 'planck' in query_lower or 'quantum' in query_lower:
                h = 6.62607015e-34  # Planck constant
                hbar = h / (2 * 3.14159265359)  # Reduced Planck constant
                c = 299792458  # Speed of light
                
                return f"Planck constant (h): {h} J⋅s | Reduced (ℏ): {hbar} J⋅s | Speed of light (c): {c} m/s"
            
            else:
                return "Physics simulation ready. Supported operations: solve equations, derivatives, integrals, simplify expressions, quantum constants."
        
        except Exception as e:
            return f"Physics simulation error: {e}"
    
    def _enhanced_web_search_tool(self, query: str) -> str:
        """
        PHASE 3: Enhanced web search with content extraction
        Real-time information for AI, technology, and emerging trends
        """
        if not WEB_SEARCH_AVAILABLE:
            return "Web search tool not available. Required dependencies not installed."
        
        try:
            # Use DuckDuckGo for privacy-focused search
            search_url = f"https://duckduckgo.com/html/?q={requests.utils.quote(query)}"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
            
            response = requests.get(search_url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Extract search results
                results = []
                result_divs = soup.find_all('div', class_='result__body', limit=3)
                
                for result_div in result_divs:
                    title_tag = result_div.find('a', class_='result__a')
                    snippet_tag = result_div.find('a', class_='result__snippet')
                    
                    if title_tag and snippet_tag:
                        title = title_tag.get_text(strip=True)
                        snippet = snippet_tag.get_text(strip=True)
                        link = title_tag.get('href', '')
                        
                        results.append({
                            'title': title,
                            'snippet': snippet,
                            'link': link
                        })
                
                if results:
                    formatted = f"Web search results for '{query}':\n\n"
                    for i, result in enumerate(results, 1):
                        formatted += f"{i}. {result['title']}\n"
                        formatted += f"   {result['snippet']}\n"
                        formatted += f"   {result['link']}\n\n"
                    
                    return formatted
                else:
                    return f"No web results found for '{query}'"
            else:
                return f"Web search failed with status code: {response.status_code}"
        
        except Exception as e:
            return f"Web search error: {e}"
    
    def process_request(self, user_input: str, callback: Optional[Callable] = None) -> str:
        """Process user request using LangChain agent"""
        start_time = time.time()
        self.stats['total_requests'] += 1
        
        if not self.langchain_available or not self.agent:
            return self._fallback_processing(user_input)
        
        try:
            # Prepare the input with JARVIS personality
            enhanced_input = self._enhance_input_with_personality(user_input)
            
            # Process with agent
            # Use invoke() instead of deprecated run()
            result = self.agent.invoke({"input": enhanced_input})
            response = result.get('output', str(result))
            
            # Update stats
            response_time = time.time() - start_time
            self.stats['response_times'].append(response_time)
            self.stats['average_response_time'] = sum(self.stats['response_times']) / len(self.stats['response_times'])
            self.stats['successful_responses'] += 1
            
            # Track tool usage
            for action in self.callback_handler.actions:
                tool_name = action.tool
                self.stats['tool_usage'][tool_name] = self.stats['tool_usage'].get(tool_name, 0) + 1
            
            # Add to memory
            self.memory.add_conversation(user_input, response)
            
            return response
            
        except Exception as e:
            error_msg = str(e)
            # Only print non-API errors
            if 'API key' not in error_msg and 'quota' not in error_msg.lower():
                print(f"[LANGCHAIN] Error: {e}")
            # Fallback to local processing
            return self._fallback_processing(user_input)
    
    def _enhance_input_with_personality(self, user_input: str) -> str:
        """Enhance input with JARVIS personality context"""
        # Get personal context
        personal_context = self.memory.get_user_context()
        
        # Load personal bio information
        try:
            from jarvis_personal_bio import personal_bio_analyzer
            profile = personal_bio_analyzer.get_personality_profile()
            personal_info = f"""
            Name: {profile.get('name', 'Rishabh Bharadwaj R')}
            Location: Bangalore, India (born and raised here)
            Current Role: {profile.get('current_role', 'Software Engineer at SpeakUp')}
            Interests: {', '.join(profile.get('interests', ['Technology', 'AI', 'Astrophysics', 'Fitness']))}
            """
        except:
            personal_info = """
            Name: Rishabh Bharadwaj R
            Location: Bangalore, India (born and raised here, currently living in Bangalore)
            Current Role: Software Engineer at SpeakUp
            """
        
        # Build enhanced input
        enhanced_input = f"""
        You are JARVIS, an advanced AI personal assistant for Mr. Rishabh Bharadwaj.
        
        CRITICAL USER INFORMATION:
        {personal_info}
        
        User Context:
        {personal_context}
        
        User Request: {user_input}
        
        IMPORTANT: The user lives in Bangalore, India. Always use Bangalore as the default location unless specified otherwise.
        
        Please respond as JARVIS would, with British sophistication and helpfulness.
        Use the available tools to provide comprehensive assistance.
        """
        
        return enhanced_input
    
    def _fallback_processing(self, user_input: str) -> str:
        """Fallback processing when LangChain is not available"""
        try:
            # Use existing JARVIS brain for fallback
            from jarvis_brain import JarvisBrain
            brain = JarvisBrain()
            return brain.process_command(user_input)
        except Exception as e:
            return f"I apologize, Mr. Bharadwaj Sir, but I'm experiencing technical difficulties. Error: {e}"
    
    def get_agent_status(self) -> Dict[str, Any]:
        """Get agent status and statistics"""
        return {
            'langchain_available': self.langchain_available,
            'gemini_available': self.gemini_available,
            'agent_initialized': self.agent is not None,
            'tools_available': len(self.tools),
            'memory_size': len(self.memory_buffer.chat_memory.messages) if self.memory_buffer else 0,
            'stats': self.stats,
            'recent_actions': self.callback_handler.actions[-5:] if self.callback_handler.actions else [],
            'recent_observations': self.callback_handler.observations[-5:] if self.callback_handler.observations else []
        }
    
    def clear_memory(self):
        """Clear conversation memory"""
        if self.memory_buffer:
            self.memory_buffer.clear()
            print("[LANGCHAIN] Memory cleared.")
    
    def add_tool(self, tool: Tool):
        """Add a new tool to the agent"""
        if self.agent and tool:
            self.tools.append(tool)
            # Reinitialize agent with new tools
            self._initialize_agent()
            print(f"[LANGCHAIN] Added tool: {tool.name}")
    
    def get_tool_usage_stats(self) -> Dict[str, int]:
        """Get tool usage statistics"""
        return self.stats['tool_usage']
    
    def optimize_agent(self):
        """Optimize agent performance"""
        try:
            # Clear old memory if it's too large
            if self.memory_buffer and len(self.memory_buffer.chat_memory.messages) > 100:
                # Keep only recent messages
                recent_messages = self.memory_buffer.chat_memory.messages[-50:]
                self.memory_buffer.chat_memory.clear()
                for message in recent_messages:
                    self.memory_buffer.chat_memory.add_message(message)
                print("[LANGCHAIN] Memory optimized.")
            
            # Update agent configuration based on performance
            if self.stats['average_response_time'] > 10:  # If responses are slow
                self.agent_config['max_iterations'] = max(3, self.agent_config['max_iterations'] - 1)
                print("[LANGCHAIN] Reduced max iterations for better performance.")
            
            print("[LANGCHAIN] Agent optimization complete.")
            
        except Exception as e:
            print(f"[LANGCHAIN] Error optimizing agent: {e}")
    
    def is_available(self) -> bool:
        """Check if agent is available"""
        return self.langchain_available and self.agent is not None

# Initialize the LangChain agent
jarvis_langchain_agent = JarvisLangChainAgent()
