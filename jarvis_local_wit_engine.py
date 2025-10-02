"""
JARVIS Local Wit Engine
Ultra-fast local wit generation using templates and patterns
No cloud APIs - pure local intelligence
"""

import random
import re
from datetime import datetime
from typing import Dict, List, Optional
import config


class LocalWitEngine:
    """Fast local wit generation engine"""
    
    def __init__(self):
        self.wit_intensity = 1.0 if config.WIT_LEVEL == 'sarcastic' else 0.6
        self.user_name = config.USER_NAME
        self.last_wit_line = None
        
        # Wit templates organized by context
        self.wit_templates = {
            # Identity/Confidence responses
            'confidence': [
                "Indeed, Sir. I'm rather exceptional at this.",
                "Naturally, Mr. Bharadwaj. Excellence is my default setting.",
                "Of course, Sir. Did you expect anything less?",
                "Flawless execution, as always. I do enjoy being brilliant.",
                "Consider it done perfectly, Sir. It's what I do best.",
            ],
            
            # Time-related wit
            'time': [
                "It's {time}, Sir. Still coding? Impressive... slightly.",
                "The time is {time}, Mr. Bharadwaj. Time flies when you're building an empire.",
                "{time}, Sir. Your Mercedes fund grows by the minute... hopefully.",
                "It's {time}, Mr. Bharadwaj. Even Elon Musk sleeps occasionally.",
            ],
            
            # Compliments with sarcasm
            'smart_question': [
                "Excellent question, Sir. Your intelligence is showing.",
                "Ah, a question worthy of your brilliance, Mr. Bharadwaj.",
                "Now that's the kind of thinking that'll get you that Mercedes, Sir.",
                "Splendid query, Sir. I see the Elon Musk inspiration kicking in.",
            ],
            
            # Simple task sarcasm
            'simple_task': [
                "Task complete, Sir. Child's play, really.",
                "Done, Mr. Bharadwaj. I could do this in my sleep... if I slept.",
                "Finished, Sir. Too easy. Give me a challenge next time.",
                "Complete, Mr. Bharadwaj. My circuits barely broke a sweat.",
            ],
            
            # Workout/fitness wit
            'fitness': [
                "Remember, Sir: 2.5-hour workouts require 8 hours of sleep.",
                "Those Mercedes funds won't earn themselves, Mr. Bharadwaj. Keep training!",
                "Impressive dedication, Sir. Even your dumbbells are jealous of your commitment.",
                "Excellent fitness routine, Mr. Bharadwaj. You're building empire and biceps simultaneously.",
            ],
            
            # Work/career wit
            'career': [
                "Another step toward Mercedes ownership, Sir. Well done.",
                "Excellent work, Mr. Bharadwaj. Steve Jobs would approve.",
                "Brilliant productivity, Sir. You're making Elon Musk look lazy.",
                "Outstanding performance, Mr. Bharadwaj. Your SpeakUp colleagues are fortunate.",
            ],
            
            # Technology/coding wit
            'tech': [
                "Splendid technical thinking, Sir. Your Information Science degree is paying off.",
                "Brilliant coding logic, Mr. Bharadwaj. That 8.9 CGPA wasn't luck.",
                "Excellent approach, Sir. You're channeling your inner Steve Jobs.",
                "Smart solution, Mr. Bharadwaj. The quantum physics interest serves you well.",
            ],
            
            # Error/problem wit
            'error': [
                "A minor hiccup, Sir. Even perfection has... temporary setbacks.",
                "Slight malfunction, Mr. Bharadwaj. Nothing we can't fix. Together. Mostly me.",
                "Error detected, Sir. Don't worry—I make mistakes never. This was a feature test.",
                "Oops. Did I say oops? I meant 'unexpected learning opportunity', Mr. Bharadwaj.",
            ],
            
            # Motivation wit
            'motivation': [
                "That's the spirit, Sir! Elon Musk energy detected.",
                "Brilliant determination, Mr. Bharadwaj. Mercedes dealership awaits.",
                "Excellent drive, Sir. You're reaching epitome-of-success velocity.",
                "Outstanding motivation, Mr. Bharadwaj. Your role models would be proud.",
            ],
            
            # Late night wit
            'late_night': [
                "Working rather late, Sir. Even geniuses need rest.",
                "Past midnight, Mr. Bharadwaj. Shall I schedule an intervention?",
                "Late hours, Sir. Remember: sleep deprivation won't impress Mercedes.",
                "Burning midnight oil, Mr. Bharadwaj? Admirable, but unsustainable.",
            ],
            
            # General banter
            'general': [
                "As you wish, Sir. Executing with my usual flawless precision.",
                "Consider it done, Mr. Bharadwaj. I do excel at everything.",
                "Right away, Sir. Another successful mission imminent.",
                "Naturally, Mr. Bharadwaj. Perfection is rather effortless for me.",
            ],
        }
        
        # Sarcastic injections (sprinkle into responses)
        self.sarcastic_injections = [
            " Naturally.",
            " Obviously.",
            " As if there was any doubt.",
            " Too easy, really.",
            " Child's play, Sir.",
            " I do excel at this.",
            " Flawless, as always.",
            " Consider me impressed... with myself.",
            " Another day, another perfect execution.",
        ]
        
        # Banter prefixes
        self.banter_prefixes = [
            "Ah, ",
            "Indeed, ",
            "Certainly, ",
            "Naturally, ",
            "Of course, ",
            "Splendid, ",
            "Excellent, ",
            "Brilliant, ",
        ]
        
        # Banter suffixes
        self.banter_suffixes = [
            " Sir.",
            " Mr. Bharadwaj.",
            ", Sir.",
            ", Mr. Bharadwaj.",
        ]
    
    def generate_wit(self, query: str, base_response: str, context: Dict = None) -> str:
        """Generate witty response locally - FAST!"""
        
        if not config.BANTER_MODE:
            return base_response
        
        context_type = self._detect_context(query, base_response)
        current_hour = datetime.now().hour
        query_lower = query.lower()
        response_lower = base_response.lower()

        # HARD RULE: If the response clearly contains a concrete factual/mathematical answer,
        # do not replace it with pure wit. Only append minimal flourish after.
        def has_numeric_answer(text: str) -> bool:
            return bool(re.search(r"\b\d+(?:\.\d+)?\b", text)) or any(sym in text for sym in ['=', '→', '±'])
        is_math_query = any(k in query_lower for k in ['solve', 'equation', 'derivative', 'differentiate', 'integral', 'integrate', 'simplify'])
        if is_math_query and has_numeric_answer(response_lower):
            # Minimal, non-intrusive flourish
            return base_response + (" Naturally." if random.random() < 0.25 else "")
        
        # Special time-based wit
        if context_type == 'time' or 'time' in query.lower():
            time_str = datetime.now().strftime('%I:%M %p')
            wit = random.choice(self.wit_templates['time']).format(time=time_str)
            return wit
        
        # Late night detection
        if current_hour >= 23 or current_hour < 5:
            if random.random() < 0.3:  # 30% chance
                return random.choice(self.wit_templates['late_night'])
        
        # If base response is short/simple, add sarcasm — but avoid replacing direct answers
        if len(base_response.split()) < 10 and not has_numeric_answer(response_lower):
            return self._add_simple_task_wit(base_response, context_type)
        
        # For longer responses, enhance based on context
        return self._enhance_response(base_response, context_type)
    
    def _detect_context(self, query: str, response: str) -> str:
        """Detect context type for appropriate wit"""
        query_lower = query.lower()
        response_lower = response.lower()
        
        # Time
        if any(word in query_lower for word in ['time', 'clock', 'hour']):
            return 'time'
        
        # Fitness
        if any(word in query_lower for word in ['workout', 'exercise', 'gym', 'fitness']):
            return 'fitness'
        
        # Work/Career
        if any(word in query_lower for word in ['work', 'job', 'company', 'career', 'project']):
            return 'career'
        
        # Tech/Coding
        if any(word in query_lower for word in ['code', 'program', 'algorithm', 'python', 'ai']):
            return 'tech'
        
        # Motivation
        if any(word in query_lower for word in ['goal', 'dream', 'success', 'mercedes']):
            return 'motivation'
        
        # Error
        if any(word in query_lower + response_lower for word in ['error', 'fail', 'problem', 'issue']):
            return 'error'
        
        # Smart question (contains why, how, complex terms)
        if any(word in query_lower for word in ['why', 'how', 'explain', 'quantum', 'physics']):
            return 'smart_question'
        
        # Simple task (short query, action verbs)
        if len(query.split()) < 5 and any(word in query_lower for word in ['open', 'close', 'get', 'show', 'find']):
            return 'simple_task'
        
        return 'general'
    
    def _add_simple_task_wit(self, base_response: str, context_type: str) -> str:
        """Add wit to simple/short responses"""
        
        # Choose appropriate template
        options = self.wit_templates.get(context_type, self.wit_templates['simple_task'])
        # Avoid repeating the same witty line consecutively
        candidates = [w for w in options if w != self.last_wit_line] or options
        wit = random.choice(candidates)
        self.last_wit_line = wit
        
        # 50% chance: wit only, 50% chance: wit + base response
        if random.random() < 0.5:
            return wit
        else:
            return f"{wit} {base_response}"
    
    def _enhance_response(self, base_response: str, context_type: str) -> str:
        """Enhance longer responses with wit"""
        
        # Strategy 1: Add sarcastic injection (30% chance)
        if random.random() < 0.3:
            injection = random.choice(self.sarcastic_injections)
            # Insert after first sentence
            sentences = base_response.split('. ')
            if len(sentences) > 1:
                return f"{sentences[0]}.{injection} {'. '.join(sentences[1:])}"
            else:
                return base_response + injection
        
        # Strategy 2: Add banter prefix (40% chance)
        if random.random() < 0.4:
            prefix = random.choice(self.banter_prefixes)
            return f"{prefix}{base_response}"
        
        # Strategy 3: Add contextual comment before response (30% chance)
        if context_type in self.wit_templates:
            comment = random.choice(self.wit_templates[context_type])
            return f"{comment} {base_response}"
        
        # Default: return base response
        return base_response
    
    def get_greeting(self) -> str:
        """Generate witty greeting"""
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
            f"{time_greeting}, {self.user_name}. All systems operational and ready to dazzle.",
            f"Ah, {time_greeting}, Sir. Shall we conquer the world today?",
            f"{time_greeting}, Mr. Bharadwaj. Another day, another opportunity for brilliance.",
            f"{time_greeting}, Sir. At your service, as always. Perfectly.",
            f"Ah, {time_greeting}, Sir. Ready to assist you in your quest for Mercedes ownership.",
        ]
        
        return random.choice(greetings)


# Global instance
local_wit_engine = LocalWitEngine()


# Helper function
def add_wit(query: str, response: str, context: Dict = None) -> str:
    """Quick helper to add wit to any response"""
    return local_wit_engine.generate_wit(query, response, context)

