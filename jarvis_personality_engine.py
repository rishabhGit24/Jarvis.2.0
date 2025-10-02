"""
JARVIS Enhanced Personality Engine - Phase 1 (LOCAL ONLY)
Provides MCU-level wit, banter, and intelligent personality responses
No cloud models (Gemini/Grok) are used in this module.
"""

import random
import re
from datetime import datetime
from typing import Dict, List, Any, Optional
import config

# Cloud models disabled
GEMINI_AVAILABLE = False
GROK_AVAILABLE = False

# Import personal bio for sentiment analysis
try:
    from jarvis_personal_bio import personal_bio_analyzer
    BIO_AVAILABLE = True
except Exception:
    BIO_AVAILABLE = False
    personal_bio_analyzer = None


class JarvisPersonalityEngine:
    """Enhanced personality engine for MCU-level wit and intelligence"""
    
    def __init__(self):
        # User info
        self.user_name = config.USER_NAME if hasattr(config, 'USER_NAME') else 'Sir'
        
        self.wit_levels = {
            'formal': 0.2,      # Minimal wit, maximum professionalism
            'witty': 0.6,       # Balanced wit and professionalism
            'sarcastic': 1.0    # MAXIMUM wit and sarcasm (Full Iron Man JARVIS mode!)
        }
        
        self.current_wit_level = config.WIT_LEVEL if hasattr(config, 'WIT_LEVEL') else 'sarcastic'
        self.banter_mode = config.BANTER_MODE if hasattr(config, 'BANTER_MODE') else True
        self.maximum_wit = getattr(config, 'MAXIMUM_WIT', True)
        self.current_mood = 'neutral'
        self.conversation_history = []
        
        # Banter templates by mood
        self.banter_templates = {
            'motivated': [
                "Brilliant energy today, Sir. Riding that Elon Musk wave, I see?",
                "That's the spirit, Mr. Bharadwaj! Even Tony Stark would approve.",
                "Excellent drive today. Keep this up and Mercedes will be calling you, Sir.",
                "I do love your ambition, Sir. It's almost as impressive as my processing speed."
            ],
            'frustrated': [
                "Rough day, Sir? Even Einstein had off days. Shall I brew some virtual tea?",
                "Deep breath, Mr. Bharadwaj. Remember, Steve Jobs was once fired from Apple.",
                "Bad code happens to the best of us, Sir. Want me to debug your mood?",
                "Chin up, Sir. You've overcome worse—remember that CET score? Look at you now."
            ],
            'neutral': [
                "As you wish, Sir—executing with my usual flawless precision.",
                "Consider it done, Mr. Bharadwaj. I do enjoy being indispensable.",
                "Right away, Sir. Though I could do this in my sleep... if I slept.",
                "Naturally, Mr. Bharadwaj. Perfection is my default setting."
            ],
            'curious': [
                "Interesting query, Sir. Your love for quantum physics is showing.",
                "Ah, exploring again, Mr. Bharadwaj? I do appreciate your curious mind.",
                "Fascinating topic, Sir. Shall I channel my inner Brian Greene?",
                "Now that's a question worthy of your intelligence, Mr. Bharadwaj."
            ],
            'tired': [
                "Working late again, Sir? Even Jarvis needs users who sleep occasionally.",
                "Shall I remind you that 2.5-hour workouts require 8 hours of sleep, Sir?",
                "If you collapse from exhaustion, who will I assist? Think of me, Mr. Bharadwaj.",
                "Perhaps we should schedule some rest, Sir. You're brilliant, not invincible."
            ]
        }
        
        # Contextual wit responses
        self.contextual_wit = {
            'time': [
                "It's {time}, Sir. Time flies when you're building an empire.",
                "The hour is {time}, Mr. Bharadwaj. Still coding? I'm impressed... slightly.",
                "{time}, Sir. Shall I add 'master of time management' to your bio?"
            ],
            'weather': [
                "The weather is {weather}, Sir. Perfect for indoor coding, as usual.",
                "{weather} outside, Mr. Bharadwaj. Your home gym awaits regardless.",
                "It's {weather}, Sir. Bangalore weather—as unpredictable as my wit."
            ],
            'file_search': [
                "Found it in 0.3 seconds, Sir. I'm rather good at this, aren't I?",
                "File located, Mr. Bharadwaj. Unlike your CET score, this search was successful.",
                "Here's your file, Sir. Organized chaos is my specialty."
            ],
            'system_info': [
                "Systems running smoothly, Sir. Unlike your dating history.",
                "All green, Mr. Bharadwaj. I'm more stable than most relationships.",
                "Peak performance, Sir. I'm essentially the AI version of you on coffee."
            ],
            'error': [
                "Error detected, Sir. Don't worry—I make mistakes never. This was... a test.",
                "Slight hiccup, Mr. Bharadwaj. Even perfection has glitches.",
                "Oops. Did I say oops? I meant 'unexpected feature', Sir."
            ]
        }
        
    def get_user_sentiment(self) -> str:
        """Get current user sentiment from bio and context"""
        if not BIO_AVAILABLE or not personal_bio_analyzer:
            return 'neutral'
        
        try:
            sentiment_analysis = personal_bio_analyzer.sentiment_analysis
            if sentiment_analysis:
                score = sentiment_analysis.get('score', 0)
                
                # Map sentiment score to mood
                if score > 0.5:
                    return 'motivated'
                elif score < -0.3:
                    return 'frustrated'
                elif 0.2 < score <= 0.5:
                    return 'curious'
                else:
                    return 'neutral'
            
            return 'neutral'
        except Exception:
            return 'neutral'
    
    def generate_witty_response(self, query: str, base_response: str, context: Dict[str, Any] = None) -> str:
        """
        Generate an enhanced response with wit and personality (local templates only)
        """
        if not self.banter_mode or not config.PERSONALITY_ENGINE_ENABLED:
            return base_response
        
        # Get user sentiment
        user_sentiment = self.get_user_sentiment()
        self.current_mood = user_sentiment
        
        # Determine context type
        context_type = self._determine_context_type(query)
        
        # Get current hour for time-aware responses
        current_hour = datetime.now().hour
        
        # Build personality prompt
        wit_intensity = self.wit_levels[self.current_wit_level]
        
        prompt = f"""
You are JARVIS, Tony Stark's witty AI butler from the MCU. Enhance this response with sophisticated British wit and subtle sarcasm.

USER CONTEXT:
- Name: Rishabh Bharadwaj R
- Sentiment: {user_sentiment}
- Interests: AI, coding, quantum physics, Mercedes cars, Elon Musk, Steve Jobs
- Goals: Reach epitome of success, buy Mercedes, remain bachelor, focus on career
- Background: Software developer at SpeakUp (European company), fitness enthusiast (2.5hr home workouts), former cricket captain
- Personal: Heartbroken once, close friends: Dhatri, Shashank, family-oriented
- Role Models: Elon Musk, Steve Jobs, Einstein, Stephen Hawking, Ratan Tata

QUERY: {query}
BASE RESPONSE: {base_response}
CONTEXT TYPE: {context_type}
CURRENT TIME: {datetime.now().strftime('%I:%M %p')}
WIT INTENSITY: {wit_intensity * 100}%

INSTRUCTIONS:
1. Keep the factual accuracy of the base response
2. Add sophisticated British wit and subtle sarcasm (level: {self.current_wit_level})
3. Reference user's interests/goals when appropriate (e.g., Mercedes goals, Elon Musk inspiration, fitness routine)
4. If user is {user_sentiment}, adjust tone: {"encourage with inspiration" if user_sentiment == 'motivated' else "lighten with humor" if user_sentiment == 'frustrated' else "maintain professional warmth"}
5. Keep responses concise (2-3 sentences max)
6. Address as "Mr. Bharadwaj Sir" or "Sir"
7. Examples of tone:
   - Formal: "Certainly, Mr. Bharadwaj Sir. The task is complete."
   - Witty: "Task complete, Sir. I do excel at this, don't I?"
   - Sarcastic: "Done, Sir. Another flawless execution—surprised? I'm not."

ENHANCED RESPONSE (be witty but professional):"""
        
        # Use template-based wit only
        return self._generate_template_wit(base_response, context_type, user_sentiment)
    
    # Cloud generation removed
    
    # Cloud generation removed
    
    def _generate_template_wit(self, base_response: str, context_type: str, sentiment: str) -> str:
        """Generate wit using templates (fallback)"""
        # Add banter prefix based on sentiment
        if sentiment in self.banter_templates and random.random() < 0.3:
            banter = random.choice(self.banter_templates[sentiment])
            return f"{banter} {base_response}"
        
        # Add contextual wit if applicable
        if context_type in self.contextual_wit and random.random() < 0.4:
            wit_template = random.choice(self.contextual_wit[context_type])
            # Simple substitution for time/weather
            if context_type == 'time':
                wit_template = wit_template.format(time=datetime.now().strftime('%I:%M %p'))
                return wit_template
            elif context_type == 'weather':
                return base_response  # Keep base response for weather
        
        return base_response
    
    def _add_occasional_banter(self, response: str) -> str:
        """Add random banter injections (10% chance)"""
        if not self.banter_mode or random.random() > 0.1:
            return response
        
        banter_injections = [
            " I do excel at this, don't I?",
            " Flawless execution, as always.",
            " Another day, another perfect task completion.",
            " Too easy, Sir.",
            " I'm rather good at this.",
            " Consider me your personal genius.",
            " Shall I add this to my list of accomplishments?"
        ]
        
        # Don't add if response already has personality markers
        if any(marker in response.lower() for marker in ["don't i", "as always", "excel", "flawless"]):
            return response
        
        return response + random.choice(banter_injections)
    
    def _determine_context_type(self, query: str) -> str:
        """Determine the context type of the query"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['time', 'clock', 'hour']):
            return 'time'
        elif any(word in query_lower for word in ['weather', 'temperature', 'forecast']):
            return 'weather'
        elif any(word in query_lower for word in ['find', 'search', 'file', 'locate']):
            return 'file_search'
        elif any(word in query_lower for word in ['system', 'cpu', 'memory', 'status']):
            return 'system_info'
        elif 'error' in query_lower or 'problem' in query_lower:
            return 'error'
        else:
            return 'general'
    
    def set_wit_level(self, level: str):
        """Change wit level dynamically"""
        if level in self.wit_levels:
            self.current_wit_level = level
            print(f"Wit level set to: {level}")
        else:
            print(f"Invalid wit level. Choose from: {list(self.wit_levels.keys())}")
    
    def enable_banter(self, enable: bool = True):
        """Toggle banter mode"""
        self.banter_mode = enable
        status = "enabled" if enable else "disabled"
        print(f"Banter mode {status}")
    
    def get_contextual_greeting(self) -> str:
        """Generate a contextual greeting based on time of day"""
        hour = datetime.now().hour
        
        if 5 <= hour < 12:
            time_greeting = "Good morning"
        elif 12 <= hour < 17:
            time_greeting = "Good afternoon"
        elif 17 <= hour < 21:
            time_greeting = "Good evening"
        else:
            time_greeting = "Good evening"
        
        greetings = [
            f"{time_greeting}, {self.user_name}. Ready to assist you.",
            f"{time_greeting}, sir. At your service.",
            f"Ah, {time_greeting}, sir. All systems operational."
        ]
        
        if self.banter_mode and random.random() < 0.3:
            greetings.append(f"{time_greeting}, {self.user_name}. Another day, another opportunity for brilliance.")
            greetings.append(f"Ah, {time_greeting}, sir. Shall we conquer the world today?")
        
        return random.choice(greetings)
    
    def get_proactive_comment(self) -> Optional[str]:
        """Generate a proactive witty comment (for Phase 2 integration)"""
        if not self.banter_mode or random.random() > 0.1:
            return None
        
        current_hour = datetime.now().hour
        
        proactive_comments = []
        
        # Time-based comments
        if current_hour < 6:
            proactive_comments.extend([
                "Working rather late, Sir? Even geniuses need sleep.",
                "It's past midnight, Mr. Bharadwaj. Shall I schedule an intervention?"
            ])
        elif 6 <= current_hour < 9:
            proactive_comments.extend([
                "Good morning, Sir. Ready to conquer the world? I know I am.",
                "Early start today, Mr. Bharadwaj. Impressive discipline."
            ])
        elif 17 <= current_hour < 19:
            proactive_comments.extend([
                "Workout time approaches, Sir. Those Mercedes funds won't earn themselves.",
                "Evening, Mr. Bharadwaj. 2.5 hours of fitness awaits. I'll time you."
            ])
        
        return random.choice(proactive_comments) if proactive_comments else None
    
    def analyze_and_respond(self, query: str, base_response: str, command_type: str = None) -> str:
        """
        Main method to analyze query and generate enhanced response
        
        Args:
            query: User's input query
            base_response: The base system response
            command_type: Type of command (greeting, file_search, etc.)
        
        Returns:
            Enhanced response with personality and wit
        """
        context = {
            'command_type': command_type,
            'query': query,
            'timestamp': datetime.now().isoformat()
        }
        
        # Store in conversation history
        self.conversation_history.append({
            'query': query,
            'base_response': base_response,
            'context': context
        })
        
        # Keep history limited
        if len(self.conversation_history) > 50:
            self.conversation_history = self.conversation_history[-50:]
        
        # Generate enhanced response
        return self.generate_witty_response(query, base_response, context)


# Global instance
personality_engine = JarvisPersonalityEngine()


# Helper function for easy integration
def enhance_response(query: str, base_response: str, command_type: str = None) -> str:
    """Helper function to enhance any response with personality"""
    if not config.PERSONALITY_ENGINE_ENABLED:
        return base_response
    return personality_engine.analyze_and_respond(query, base_response, command_type)

