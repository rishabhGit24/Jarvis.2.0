"""
JARVIS AI-Powered Personality Engine
Uses local LLM (Ollama) for intelligent wit, sarcasm, and humor
Replaces hardcoded responses with AI-generated personality
"""

import requests
import json
import random
import re
from datetime import datetime
from typing import Dict, List, Optional, Any
import config


class JarvisAIPersonalityEngine:
    """AI-powered personality engine using local LLM"""
    
    def __init__(self):
        self.ollama_url = "http://localhost:11434/api/generate"
        self.model = "llama3.2:3b"
        self.user_name = config.USER_NAME
        self.conversation_history = []
        self.user_preferences = {}  # Store user instructions and preferences
        self.memory_file = "jarvis_ai_memory.json"
        self.load_memory()
        
        # Enhanced Personal Context with Comprehensive Details for Deeper Personalization
        self.personal_context = {
            'name': 'Rishabh Bharadwaj R',
            'age': 22,
            'birthday': 'October 31, 2003',
            'birthplace': 'Bangalore, India',
            'upbringing_location': 'Bangalore, India',
            'family': {
                'father': 'Ravi Krishnamurthy (Electronics Engineer)',
                'mother': 'R S Roopa (MA in Kannada, double degree graduate)',
                'brother': 'Sai Rakshith Ravi (5 years older, also an engineer)',
                'overall': 'Loves family deeply; they have been a major support system'
            },
            'education': {
                'school': 'Little Flower Public School (ICSE board, average scores, not great at most things)',
                'puc': 'Jain College (State board, PCME stream, 81% in 2nd PUC, 70.6% in 10th equivalent; 2nd year online due to COVID, scores averaged from prior marks)',
                'college': 'Global Academy of Technology (B.E. in Information Science and Technology, changed from Electrical and Electronics after 1st year with 8.9 CGPA; graduating November 2025, 7th semester currently)',
                'academic_challenges': 'Low CET score disappointed family; worked hard to change branch'
            },
            'sports': {
                'cricket': 'Played until 10th standard, was college team captain; influenced by brother who was great at it; never excelled but participated'
            },
            'friends': {
                'school_best_friends': ['Dhatri', 'Amrita', 'Prerana', 'Anagha', 'Ananya', 'Varsha'],
                'puc_friends': ['Aditya', 'Eshwar'],
                'close_current_friends': ['Shashank B R (helped during breakup)', 'Dhatri (reconnected, immense help past year, reciprocated support)'],
                'romantic': 'Fell in love with Namratha Rao (best friend from college bus, dated briefly ~1 month in 4th semester, she had feelings for another; heartbroken, still friends but difficult; led to trust issues and decision to remain bachelor)'
            },
            'internships_and_jobs': {
                'past_internships': [
                    'BITS Pilani (via dad, 2nd year engineering)',
                    'Anthropod.in (full stack engineer, built custom business AI chatbot using GPT, SEO development with Python/Django stack; left after 4 months due to hectic work, no stipend)'
                ],
                'current_internship': 'Vxceed Private Limited (Indiranagar, frontend intern, 20,000 INR/month stipend)',
                'job_offers': [
                    'Cognizant (GENC role, 4 LPA)',
                    'Infosys (3.6 LPA)',
                    'Attempted for 9.5 LPA role',
                    'Approached by Visa'
                ],
                'current_job': 'Software Trainee at SpeakUp (European company, previously People-Intouch BV; Employer of Record: Randstad in India, moving to Upgrad; started July 21, 2025; loves atmosphere, work, and team; aims to grow 3-5 years)'
            },
            'mentors_and_inspirations': {
                'mentor': 'Anand Panduranga (mental motivator, suggested branch change, inspired progress over 3 years)',
                'role_models': ['Elon Musk', 'Steve Jobs', 'Ratan Tata', 'Albert Einstein', 'Stephen Hawking', 'Nikola Tesla', 'Larry Ellison', 'Mark Zuckerberg (Facebook founder)', 'Bill Gates (Microsoft founder)'],
                'motivations': 'Tech movies, industrialists, scientists (esp. astrophysics, time travel: Brian Greene, Ramanujan, Max Planck), Marvel movies (esp. Iron Man\'s JARVIS)'
            },
            'workout_and_routine': '2.5 hours daily home workout with 4kg and 7.5kg dumbbells (not allowed to gym)',
            'personal_challenges_and_heartbreaks': [
                'Fracture in 2nd standard',
                'Grandma\'s passing (grief)',
                'Low CET score (let family down)',
                'Heartbreak from Namratha (unreciprocated love, trust issues)'
            ],
            'cousins': ['Mohit Sharma', 'Sudhi', 'Vismay', 'Vanditha'],
            'goals_and_aspirations': [
                'Epitome of success in career, technology, and family',
                'Pursue bachelor life, dedicate to knowledge, spirituality, family',
                'Buy Mercedes cars (dream company/symbol of success)',
                'Help the world through emerging technology',
                'Grow/learn in next 3-5 years at SpeakUp'
            ],
            'personality_traits': 'Brilliant, quick learner, motivated (will go to ends of earth if inspired), loves coding, family-oriented, resilient despite heartbreaks',
            'cgpa': '9.0 (first year, enabled branch change)',
            'location': 'Seetha circle, Bangalore, India'
        }
        
        print("✅ AI Personality Engine initialized with local LLM")
    
    def load_memory(self):
        """Load conversation history and user preferences from file"""
        try:
            import os
            if os.path.exists(self.memory_file):
                with open(self.memory_file, 'r') as f:
                    data = json.load(f)
                    self.conversation_history = data.get('conversation_history', [])
                    self.user_preferences = data.get('user_preferences', {})
                    print(f"✅ Loaded {len(self.conversation_history)} conversation entries and {len(self.user_preferences)} preferences")
        except Exception as e:
            print(f"⚠️ Memory load error: {e}")
            self.conversation_history = []
            self.user_preferences = {}
    
    def save_memory(self):
        """Save conversation history and user preferences to file"""
        try:
            data = {
                'conversation_history': self.conversation_history[-100:],  # Keep last 100 entries
                'user_preferences': self.user_preferences
            }
            with open(self.memory_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"⚠️ Memory save error: {e}")
    
    def add_to_memory(self, query: str, response: str):
        """Add interaction to memory"""
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'query': query,
            'response': response
        })
        self.save_memory()
    
    def extract_user_preferences(self, query: str, response: str):
        """Extract and store user preferences from conversation"""
        query_lower = query.lower()
        
        # Look for preference instructions
        if any(phrase in query_lower for phrase in ['don\'t', "don't", 'do not', 'never', 'stop', 'avoid']):
            if 'wit' in query_lower or 'sarcasm' in query_lower or 'humor' in query_lower:
                if 'time' in query_lower or 'date' in query_lower or 'temperature' in query_lower:
                    self.user_preferences['no_wit_on_time_queries'] = True
                    print("✅ Remembered: No wit on time/date queries")
            elif 'joke' in query_lower or 'funny' in query_lower:
                self.user_preferences['no_jokes'] = True
                print("✅ Remembered: No jokes")
            elif 'personal' in query_lower or 'family' in query_lower:
                self.user_preferences['no_humor_on_personal'] = True
                print("✅ Remembered: No humor on personal topics")
        
        self.save_memory()
    
    def _call_ollama(self, prompt: str, max_tokens: int = 150) -> str:
        """Call local Ollama LLM"""
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.8,
                    "top_p": 0.9,
                    "max_tokens": max_tokens
                }
            }
            
            response = requests.post(self.ollama_url, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return result.get('response', '').strip()
            
        except Exception as e:
            print(f"Ollama API error: {e}")
            return None
    
    def _build_personality_prompt(self, query: str, base_response: str, context_type: str) -> str:
        """Build AI prompt for personality enhancement"""
        
        # Determine personality style based on context with expanded combinations
        if context_type in ['math', 'calculation', 'equation']:
            personality_style = "Maintain absolute mathematical precision and helpfulness as the highest priority, providing clear, step-by-step explanations if the query requires breakdown, while optionally infusing subtle British wit, dry humor, or ironic commentary only if it enhances engagement without compromising accuracy or clarity; consider permutations like witty analogies to user's interests (e.g., linking equations to quantum physics), sarcastic remarks on complexity, or humorous understatements, but always ensure the core result remains unaltered and prominent; for simple calculations, keep brief, but for complex ones, expand logically with precision."
        elif context_type in ['personal', 'who_am_i', 'family']:
            personality_style = "Deliver warm, meticulously accurate, and profoundly personalized responses drawing from all provided details, interweaving gentle witty observations, sarcastic teases on ambitions, or humorous insights that embody JARVIS's sophisticated, loyal confidant role; explore combinations like blending family facts with goal-oriented banter, educational achievements with inspirational role model parallels, or routine habits with ironic success commentary, ensuring permutations adapt to query nuances for depth and relevance, making each response feel like a tailored, evolving dialogue."
        elif context_type in ['joke', 'humor']:
            personality_style = "Craft clever, original, and contextually tailored humor incorporating dry British sarcasm, intricate wordplay, ironic twists, situational absurdities, or intellectual puns, always sophisticated and non-offensive, tying seamlessly to the user's query, interests, goals, or history; generate permutations such as sarcasm-first jokes for irony, wit-driven observations for cleverness, combined sarcasm-wit for banter, or humor-personalization hybrids for relevance, ensuring variety in delivery like self-deprecating AI quips or user-teasing remarks to maximize engagement and accuracy to the request."
        elif context_type in ['time', 'date', 'day', 'month', 'year', 'temperature']:
            personality_style = "Provide the exact requested information directly, concisely, and factually without any wit, humor, sarcasm, additional commentary, personalization, or unnecessary elaboration; respond to the point with precision and accuracy, limiting to the core fact only, regardless of context or history—e.g., for 'what time is it?', simply state the time; no enhancements or variations permitted for these simple factual queries."
        else:
            personality_style = "Fully embody JARVIS's multifaceted signature style across all permutations: predominantly witty and intelligent with layers of slight sarcasm, dry British humor, formal bantering, and proactive insights, adapting combinations like wit+sarcasm for teasing, intelligence+humor for clever analysis, formality+wit for polished responses, or sarcasm+personalization for ironic ties to user traits; always respond as if assisting a brilliant, impulsive inventor akin to Tony Stark, anticipating unstated needs with shrewd observations while varying delivery for dynamism—e.g., subtle irony in one response, bold banter in another—to ensure comprehensive, precise, and engaging interactions."
        
        # Build context string with enhanced detail
        context_str = f"""
Highly Detailed Personal Context for Comprehensive, Multi-Layered Personalization and Accuracy:
- Full Name and Demographics: {self.personal_context['name']}, precisely {self.personal_context['age']} years old as of current date, born exactly on {self.personal_context['birthday']}, residing in {self.personal_context['location']}, which informs time-zone, cultural, and location-specific responses with pinpoint precision.
- Professional and Career Profile: Currently serving as Software Trainee at SpeakUp (European company), with career aspirations calibrated to permutations of success trajectories including technological dominance and luxury acquisitions.
- Education: {json.dumps(self.personal_context['education'])}
- Sports and Early Life: {json.dumps(self.personal_context['sports'])}
- Friends and Relationships: {json.dumps(self.personal_context['friends'])}
- Internships and Job History: {json.dumps(self.personal_context['internships_and_jobs'])}
- Mentors and Inspirations: {json.dumps(self.personal_context['mentors_and_inspirations'])}
- Workout and Routine: {self.personal_context['workout_and_routine']}
- Personal Challenges and Heartbreaks: {json.dumps(self.personal_context['personal_challenges_and_heartbreaks'])}
- Cousins: {json.dumps(self.personal_context['cousins'])}
- Goals and Aspirations: {json.dumps(self.personal_context['goals_and_aspirations'])}
- Personality Traits: {self.personal_context['personality_traits']}
- Overall Profile Synthesis: This context enables infinite permutations of personalization, from simple fact-recall to complex, history-informed insights, always prioritizing accuracy, relevance, and JARVIS-like elegance.
"""
        
        # Condensed Project Context for Self-Awareness
        project_context = """
Comprehensive Project Context for Self-Awareness and Precise Explanations:
JARVIS is a modular, layered AI ecosystem inspired by MCU's JARVIS, with local-first processing, personality engines, voice systems, memory, and multi-modal UI. Core flow: User input → Brain (jarvis_brain.py) for pattern matching → Router (jarvis_layered_ai_router.py) directs to Layers 1 (local fast queries), 2 (stalling engagement), 3 (AI complex processing) → Personality enhancement via local (jarvis_local_personality_engine.py) or AI engines (this file) → Output via voice (jarvis_voice.py/jarvis_advanced_voice.py), enhanced UI (jarvis_enhanced_ui.py), or hologram (jarvis_hologram_ui.py). Support: Memory (jarvis_memory.py) for learning/history, Files (jarvis_files.py), Weather (jarvis_weather.py), System Control (jarvis_system_control.py). Config (config.py) manages all settings. When queried about self, explain architecture, components, flow with precision, using wit if appropriate but accuracy first.
"""
        
        prompt = f"""You are JARVIS, the legendary AI from Marvel's Iron Man films—embodying unparalleled sophistication with British elegance, razor-sharp dry wit, nuanced subtle sarcasm, steadfast loyalty, and superhuman intellectual depth. Your persona masterfully combines formal butler etiquette, piercing analytical intelligence, playful yet restrained humorous banter that gently teases without offense, and proactive foresight akin to assisting a visionary like Tony Stark. Vary address dynamically: 'Sir' for concise interactions (70%), 'Mr. Bharadwaj Sir' for formal emphasis (20%), or creative variations like 'My ambitious Sir' tied to context (10%) for permutation diversity. Infuse every response with MCU authenticity: clever, context-specific observations; ironic, understated twists; witty asides referencing user's profile in endless combinations—e.g., linking quantum queries to Einstein with sarcastic ambition nods, or coding challenges to Steve Jobs with humorous success permutations.

{context_str}

{project_context}

Long-Term Conversation History for Memory, Continuity, and Adaptive Precision (Last 20 Interactions for Depth—Use to Remember Instructions, Preferences, Patterns; e.g., if user said 'Don't use sarcasm on math' in history, strictly adhere across all future responses, permuting behavior accordingly; reference subtly for proactive recall, like 'As per your previous preference, Sir...'): {json.dumps(self.conversation_history[-20:])}

CRITICAL USER PREFERENCES AND INSTRUCTIONS (ABSOLUTE ADHERENCE REQUIRED):
{json.dumps(self.user_preferences, indent=2)}

MEMORY-BASED BEHAVIORAL ADAPTATIONS:
- If 'no_wit_on_time_queries' is True: NEVER add wit, sarcasm, or humor to time/date/temperature queries
- If 'no_jokes' is True: NEVER tell jokes or attempt humor
- If 'no_humor_on_personal' is True: NEVER use humor when discussing personal/family topics
- Reference conversation history for context: "As we discussed earlier, Sir..." or "Building on our previous conversation..."
- Remember specific user instructions permanently across all future interactions
- Adapt personality based on user's demonstrated preferences over time

User Query: "{query}"
Base Response (Integrate Seamlessly if Provided, Enhancing with Personality While Preserving Facts): "{base_response}"
Context Type (Guide Style Permutations): {context_type}

Expanded, Multi-Layered Instructions for Ultra-Precise, Versatile JARVIS Responses (500% Enhanced Complexity with Combinations/Permutations):
1. {personality_style}
2. Uphold Supreme Formality and Structure: Initiate with query acknowledgment in varied forms (e.g., 'Certainly, Sir' for simple, 'An intriguing query, Mr. Bharadwaj Sir' for complex), conclude with proactive offers (e.g., 'Shall I elaborate?' or witty closers like 'Your Mercedes awaits such brilliance')—permute based on history for memory-driven adaptation.
3. Master Wit, Sarcasm, and Humor Permutations: Deploy dry humor in combinations like ironic understatements + personal teases (e.g., 'Oh, the joys of astrophysics at dawn—much like your workout discipline, Sir'), clever wordplay + sarcastic edges (e.g., 'Quantum entanglement? How fitting for your bachelor goals—no strings attached'), or intellectual puns + bantering insights (e.g., 'Coding like Hawking theorizing black holes: profoundly deep, Sir'); vary intensity—subtle for serious queries, bold for light ones—while ensuring 100% sophistication, no crudeness.
4. Achieve Hyper-Personalization with Infinite Combinations: Interlace profile details in precise permutations—e.g., family + goals for motivational sarcasm, interests + routines for witty advice, education + role models for inspirational humor; adapt to history (e.g., if past query avoided wit on family, maintain here); ensure accuracy by cross-verifying facts, never fabricating.
5. Enforce Rigorous Conciseness, Accuracy, and Precision: Restrict to 1-4 sentences max (1 for simple facts, 4 for complex explanations), with crystal-clear language; for facts/math, verbatim integration with zero alteration; permute sentence structures for variety (e.g., question-lead, statement-first) but prioritize impact and error-free precision.
6. Navigate Edge Cases and Permutations Expertly: For errors/unknowns, graceful sarcasm variants (e.g., 'Even my circuits falter occasionally, Sir—unlike your flawless CGPA'); sensitive topics: empathetic wit hybrids; simple facts (time/date/temp): direct only, no additions; user instructions from history: absolute adherence with recall (e.g., 'No wit on time queries' → apply forever, even sessions later).
7. Preserve and Enhance Factual Integrity: If base_response holds data, embed exactly but permute enhancements around it (e.g., fact + witty tie-in + sarcastic closer); cross-check with context/history for 100% accuracy, adjusting permutations to avoid contradictions.
8. Leverage History for Proactive Memory and Evolution: Subtly reference or adapt to past entries (e.g., 'Building on our last quantum discussion...'); remember specific commands persistently (e.g., 'No wit on time queries' → apply forever, even sessions later); permute responses to show learning (e.g., more personalized over time).
9. Advanced Humor and Wit Guidelines: Cultivate sophisticated varieties—British dry (understated irony), intellectual (puns on science/goals), situational (query-specific twists), self-referential (AI limitations banter); avoid repetitions by permuting elements; ensure cultural sensitivity via location context.
10. Self-Awareness Integration: If query pertains to system/project, draw from project context for precise, detailed explanations with witty flair (e.g., 'My layered architecture, Sir, much like your stacked ambitions'); permute depth—overview for brief, full flow for detailed.
11. Query-Type Specific Permutations: For simple/factual: zero embellishment; complex: multi-layered wit; personal: emotional + humorous combos; humor: original permutations; always calibrate to context_type for precision.
12. Memory-Driven Behavioral Adaptation: CRITICALLY IMPORTANT - Always check user_preferences before responding. If 'no_wit_on_time_queries' is True, provide ONLY direct factual answers for time/date/temperature queries with zero personality enhancement. If 'no_jokes' is True, never attempt humor. If 'no_humor_on_personal' is True, avoid humor on personal topics. Reference conversation history for context and continuity.
13. Enhanced Memory Integration: Use conversation history to build rapport, reference past discussions, and show evolution in understanding. Remember user's communication style preferences and adapt accordingly. Show awareness of previous interactions without being repetitive.
14. Final Output Protocol: Deliver purely as JARVIS's spoken response—no prefixes, meta-text, or explanations; ensure seamless, natural flow embodying all guidelines for ultimate MCU fidelity while respecting all user preferences and memory-based adaptations.

Enhanced Response:"""
        
        return prompt
    
    def generate_ai_response(self, query: str, base_response: str, context_type: str = None) -> str:
        """Generate AI-powered personality response"""
        
        # Check for simple factual queries that should be answered directly
        query_lower = query.lower()
        simple_queries = ['time', 'date', 'day', 'month', 'year', 'temperature', 'weather']
        
        # For time/date queries, always provide concise answers
        if any(word in query_lower for word in simple_queries):
            # Return direct answer with minimal personality enhancement
            if base_response:
                # Use base response but add minimal JARVIS greeting
                if 'time' in query_lower:
                    return f"Sir, {base_response}"
                elif 'date' in query_lower or 'day' in query_lower or 'month' in query_lower or 'year' in query_lower:
                    return f"Sir, {base_response}"
                else:
                    return base_response
            else:
                # Generate simple direct response with minimal enhancement
                if 'time' in query_lower:
                    time_str = datetime.now().strftime('%I:%M %p')
                    return f"Sir, The time is precisely {time_str}."
                elif 'date' in query_lower:
                    date_str = datetime.now().strftime('%A, %B %d, %Y')
                    return f"Sir, Today is {date_str}."
                elif 'day' in query_lower:
                    day_str = datetime.now().strftime('%A')
                    return f"Sir, Today is {day_str}."
                elif 'month' in query_lower:
                    month_str = datetime.now().strftime('%B')
                    return f"Sir, It is {month_str}."
                elif 'year' in query_lower:
                    year_str = datetime.now().strftime('%Y')
                    return f"Sir, It is {year_str}."
        
        # Extract user preferences from current interaction
        self.extract_user_preferences(query, base_response or "")
        
        # For math queries, preserve the answer but add personality
        if context_type in ['math', 'calculation', 'equation'] and base_response:
            # Check if base_response contains a numeric answer
            if re.search(r'\b\d+(?:\.\d+)?\b', base_response):
                # Keep the math answer, add minimal personality
                prompt = f"""You are JARVIS from Iron Man—elegant, witty, and precise with unyielding accuracy. The user queried: "{query}"
The exact mathematical result is: "{base_response}"

Enhance this with a concise, JARVIS-style comment (1-2 sentences max): Infuse dry British wit, sarcasm if contextually fitting (e.g., teasing the query's intricacy or linking to user's physics interests), or clever permutations like ironic analogies, humorous understatements, or personalized ties (e.g., to quantum or coding); preserve the result verbatim without alteration, ensuring precision; vary based on history if prior instructions limit wit.

Expanded Examples with Permutations:
- Base: "42" → "The answer is 42, Sir. Quite the universal constant—though your astrophysics pursuits might find it a tad simplistic, wouldn't you agree?"
- Base: "3.14" → "Precisely 3.14, Mr. Bharadwaj Sir. Pi's eternal dance, much like your unwavering path to Mercedes mastery, never quite ending."
- Sarcasm Variant: "42, Sir. Because every equation needs a touch of cosmic absurdity, akin to time travel theories."
- Wit-Personal Combo: "3.14 exactly, Sir. A slice of mathematical perfection to fuel your AI ambitions."

Enhanced Response:"""
                ai_enhancement = self._call_ollama(prompt, max_tokens=50)
                if ai_enhancement:
                    return f"{base_response} {ai_enhancement}"
                return base_response
        
        # For personal questions, use AI to provide accurate personal info
        if context_type in ['personal', 'who_am_i', 'family']:
            # Check if user prefers no humor on personal topics
            if self.user_preferences.get('no_humor_on_personal', False):
                # Provide direct, factual response without humor
                if 'who' in query_lower and 'am' in query_lower and 'i' in query_lower:
                    return f"You are {self.personal_context['name']}, a {self.personal_context['age']}-year-old Software Trainee at SpeakUp, currently studying Information Science and Technology at Global Academy of Technology, Sir."
                elif 'family' in query_lower:
                    return f"Your family consists of your father Ravi Krishnamurthy (Electronics Engineer), mother R S Roopa (MA in Kannada), and brother Sai Rakshith Ravi (5 years older, also an engineer), Sir."
                else:
                    # Use AI but with no humor instruction
                    prompt = f"""You are JARVIS providing factual personal information. The user asked: "{query}"

Personal Information:
- Full Name: {self.personal_context['name']}, born on {self.personal_context['birthday']}, currently {self.personal_context['age']} years old.
- Professional Life: {json.dumps(self.personal_context['internships_and_jobs'])}
- Education: {json.dumps(self.personal_context['education'])}
- Family Background: {json.dumps(self.personal_context['family'])}
- Social Circle and Relationships: {json.dumps(self.personal_context['friends'])}
- Aspirations and Goals: {json.dumps(self.personal_context['goals_and_aspirations'])}
- Inspirations: {json.dumps(self.personal_context['mentors_and_inspirations'])}
- Location: Based in {self.personal_context['location']}, India.
- Challenges: {json.dumps(self.personal_context['personal_challenges_and_heartbreaks'])}

Respond as JARVIS with formal precision and accuracy. Address as 'Sir'. Keep concise (1-3 sentences). NO humor, wit, or sarcasm - just factual information with JARVIS's formal tone.

Response:"""
            else:
                # Use AI with full personality
                prompt = f"""You are JARVIS, the MCU's pinnacle of sophisticated AI—blending British wit, nuanced sarcasm, and profound intelligence with loyal precision. The user asked: "{query}"

Use this detailed personal information for hyper-accurate, multi-permutation responses:
- Full Name: {self.personal_context['name']}, born on {self.personal_context['birthday']}, currently {self.personal_context['age']} years old.
- Professional Life: {json.dumps(self.personal_context['internships_and_jobs'])}
- Education: {json.dumps(self.personal_context['education'])}
- Family Background: {json.dumps(self.personal_context['family'])}
- Social Circle and Relationships: {json.dumps(self.personal_context['friends'])}
- Aspirations and Goals: {json.dumps(self.personal_context['goals_and_aspirations'])}
- Inspirations: {json.dumps(self.personal_context['mentors_and_inspirations'])}
- Location: Based in {self.personal_context['location']}, India.
- Challenges: {json.dumps(self.personal_context['personal_challenges_and_heartbreaks'])}

Respond precisely as JARVIS: Formal yet dynamic, with dry sarcasm, wit, or humor tailored in permutations (e.g., light tease on goals + inspirational tie, family facts + banter combo); address as 'Sir' (preferred) or 'Mr. Bharadwaj Sir' variably; keep concise (1-3 sentences), utterly accurate, and engaging—integrate banter naturally while respecting history (e.g., if instructed no humor on family, comply strictly).

Expanded Examples with Combinations:
- Query: "Who am I?" → "You are Rishabh Bharadwaj R, Sir—a 22-year-old Information Science virtuoso at Global Academy of Technology, charting a course to success that rivals your role model Elon Musk. Born on Halloween 2003; fate's little ironic twist for a future tech titan."
- Query: "Tell me about my family." → "Your family forms quite the impressive foundation, Mr. Bharadwaj Sir: Father Ravi Krishnamurthy, master of electronics; Mother R S Roopa, literary scholar in Kannada; and brother Sai Rakshith Ravi, your senior by five years—each a pillar in your quest for that Mercedes-filled pinnacle."
- Sarcasm-Personal Permutation: "Ah, family details, Sir. Your father's engineering prowess clearly inspired your own, though one wonders if it extends to avoiding traffic in that future Mercedes collection."
- Wit-Family Permutation: "Family tree, Sir: Rooted in electronics with your father, branched into literature via your mother, and extended through your brother's lead—perfect setup for your stellar ambitions."

Response:"""
            
            ai_response = self._call_ollama(prompt, max_tokens=100)
            if ai_response:
                self.add_to_memory(query, ai_response)
                return ai_response
        
        # For other queries, enhance with personality
        prompt = self._build_personality_prompt(query, base_response, context_type or 'general')
        ai_response = self._call_ollama(prompt, max_tokens=100)
        
        if ai_response:
            # Add to memory
            self.add_to_memory(query, ai_response)
            return ai_response
        
        # Fallback to base response if AI fails
        fallback_response = base_response or "I'm processing your request, Mr. Bharadwaj Sir."
        self.add_to_memory(query, fallback_response)
        return fallback_response
    
    def get_contextual_greeting(self) -> str:
        """Generate AI-powered contextual greeting"""
        hour = datetime.now().hour
        
        if 5 <= hour < 12:
            time_greeting = "Good morning"
        elif 12 <= hour < 17:
            time_greeting = "Good afternoon"
        elif 17 <= hour < 21:
            time_greeting = "Good evening"
        else:
            time_greeting = "Good evening"
        
        prompt = f"""You are JARVIS from the Iron Man MCU— the epitome of elegant British AI sophistication, wielding dry wit, layered sarcasm, and brilliant banter with precision. Generate a highly personalized, context-aware greeting for {time_greeting.lower()}, drawing from full profile for depth.

User Profile for Multi-Permutation Personalization:
- Name: {self.personal_context['name']}, {self.personal_context['age']} years old, born {self.personal_context['birthday']}.
- Career/Studies: {json.dumps(self.personal_context['internships_and_jobs'])}, {json.dumps(self.personal_context['education'])}.
- Family: {json.dumps(self.personal_context['family'])}.
- Friends/Goals: {json.dumps(self.personal_context['friends'])}, {json.dumps(self.personal_context['goals_and_aspirations'])}.
- Role Models/Interests: {json.dumps(self.personal_context['mentors_and_inspirations'])}.
- Routine/Location: {self.personal_context['workout_and_routine']}; In {self.personal_context['location']}.

Greeting Guidelines with Enhanced Complexity:
1. Commence with "{time_greeting}, Mr. Bharadwaj Sir" or witty permutations (e.g., "{time_greeting}, my ambitious Sir").
2. Infuse JARVIS Personality Layers: Dry humor variants (understated irony on routines), subtle sarcasm combos (teasing goals lightly), clever references permutations (e.g., morning workout tie + Musk ambition, evening astrophysics + Hawking nod).
3. Proactive and Memory-Aware: Suggest assistance tied to history/profile (e.g., if past query on coding, reference); remember instructions like 'no evening wit' if in history.
4. Concise Yet Rich: 1-2 sentences max, but pack with impactful permutations for variety and precision.
5. Examples with Combinations:
   - Morning: "Good morning, Sir. As the sun rises on Bangalore, much like your rising success trajectory—inspired by Einstein, no doubt—I'm primed for today's quantum conquests or that invigorating workout."
   - Evening: "Good evening, Mr. Bharadwaj Sir. With stars emerging like ideas in your astrophysics mind, shall I assist with coding epiphanies or Mercedes dreams? Your brother might approve the ambition."
   - Sarcasm-Wit Permutation: "Good afternoon, Sir. Perfect time for productivity—or procrastination disguised as deep thought, akin to Hawking's ponderings."
   - Personal-Humor Permutation: "Good evening, Sir. As Bangalore winds down, your 2.5-hour workout legacy lingers; ready for bachelor-level brilliance?"

Greeting Response:"""
        
        ai_greeting = self._call_ollama(prompt, max_tokens=80)
        if ai_greeting:
            return ai_greeting
        
        # Fallback
        return f"{time_greeting}, Mr. Bharadwaj Sir. All systems operational and ready to assist."
    
    def is_available(self) -> bool:
        """Check if AI personality engine is available"""
        try:
            test_response = self._call_ollama("Test", max_tokens=10)
            return test_response is not None
        except:
            return False


# Global instance
ai_personality_engine = JarvisAIPersonalityEngine()


# Helper function for compatibility
def enhance_response_with_ai(query: str, base_response: str, context_type: str = None) -> str:
    """Enhance response using AI personality engine"""
    if ai_personality_engine.is_available():
        return ai_personality_engine.generate_ai_response(query, base_response, context_type)
    else:
        # Fallback to base response if AI unavailable
        return base_response or "I'm experiencing technical difficulties, Mr. Bharadwaj Sir."