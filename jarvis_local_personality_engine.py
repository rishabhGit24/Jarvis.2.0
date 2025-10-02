"""
JARVIS LOCAL Personality Engine
Ultra-fast local personality system with NO cloud APIs
Combines personal info, wit, and sarcasm models for instant responses
"""

import random
from datetime import datetime
from typing import Dict, Optional
import config

# Import local engines
from jarvis_local_personal_info import local_personal_info, answer_personal
from jarvis_local_wit_engine import local_wit_engine, add_wit
from jarvis_local_sarcasm_engine import local_sarcasm_engine, add_sarcasm


class JarvisLocalPersonalityEngine:
    """
    Complete LOCAL personality engine - BLAZING FAST!
    NO Gemini, NO cloud APIs, NO waiting
    """
    
    def __init__(self):
        self.personal_info = local_personal_info
        self.wit_engine = local_wit_engine
        self.sarcasm_engine = local_sarcasm_engine
        
        self.banter_mode = config.BANTER_MODE
        self.wit_level = config.WIT_LEVEL
        self.maximum_wit = getattr(config, 'MAXIMUM_WIT', True)
        
        print("✅ LOCAL Personality Engine initialized - ZERO latency mode!")
        print(f"   Wit Level: {self.wit_level}")
        print(f"   Banter Mode: {self.banter_mode}")
        print(f"   Maximum Wit: {self.maximum_wit}")
    
    def generate_witty_response(self, query: str, base_response: str, context: Dict = None) -> str:
        """
        Generate witty response using LOCAL models only
        Process: Personal Info → Wit → Sarcasm → DONE (all in <0.1 seconds!)
        """
        
        # Step 1: Only treat as personal if it truly is a personal question
        personal_answer = None
        try:
            if self.personal_info.is_personal_question(query):
                personal_answer = self.personal_info.answer_personal_question(query)
        except Exception:
            personal_answer = None
        if personal_answer:
            # Personal question answered! Now add wit/sarcasm
            if self.banter_mode:
                personal_answer = self.wit_engine.generate_wit(query, personal_answer, context)
                personal_answer = self.sarcasm_engine.inject_sarcasm(query, personal_answer, context)
            return personal_answer
        
        # Step 2: Not a personal question, enhance base response with wit
        if self.banter_mode:
            enhanced = self.wit_engine.generate_wit(query, base_response, context)
            
            # Step 3: Add sarcasm if appropriate
            if self.maximum_wit and self.sarcasm_engine.is_sarcasm_appropriate(query, context):
                enhanced = self.sarcasm_engine.inject_sarcasm(query, enhanced, context)
            
            return enhanced
        
        # No banter mode: return base response
        return base_response
    
    def get_contextual_greeting(self) -> str:
        """Generate witty greeting using local wit engine"""
        return self.wit_engine.get_greeting()
    
    def analyze_and_respond(self, query: str, base_response: str, command_type: str = None) -> str:
        """
        Main method to analyze query and generate enhanced response
        FAST local processing only!
        
        Args:
            query: User's input query
            base_response: The base system response
            command_type: Type of command (greeting, file_search, etc.)
        
        Returns:
            Enhanced response with personality and wit (in milliseconds!)
        """
        context = {
            'command_type': command_type,
            'query': query,
            'timestamp': datetime.now().isoformat()
        }
        
        return self.generate_witty_response(query, base_response, context)
    
    def enable_banter(self, enable: bool = True):
        """Toggle banter mode"""
        self.banter_mode = enable
        status = "enabled" if enable else "disabled"
        print(f"Banter mode {status}")
    
    def set_wit_level(self, level: str):
        """Change wit level dynamically"""
        valid_levels = ['formal', 'witty', 'sarcastic']
        if level in valid_levels:
            self.wit_level = level
            print(f"Wit level set to: {level}")
        else:
            print(f"Invalid wit level. Choose from: {valid_levels}")
    
    def get_proactive_comment(self) -> Optional[str]:
        """Generate a proactive witty comment"""
        if not self.banter_mode or random.random() > 0.1:
            return None
        
        current_hour = datetime.now().hour
        
        # Time-based proactive comments
        if current_hour < 6:
            comments = [
                "Working rather late, Sir? Even geniuses need sleep.",
                "It's past midnight, Mr. Bharadwaj. Mercedes won't buy itself if you're exhausted.",
            ]
            return random.choice(comments)
        elif 6 <= current_hour < 9:
            comments = [
                "Good morning, Sir. Ready to conquer the world? I know I am.",
                "Early start today, Mr. Bharadwaj. Impressive discipline.",
            ]
            return random.choice(comments)
        elif 17 <= current_hour < 19:
            comments = [
                "Workout time approaches, Sir. Those 2.5 hours won't complete themselves.",
                "Evening, Mr. Bharadwaj. Your dumbbells are calling.",
            ]
            return random.choice(comments)
        
        return None


# Global instance - replaces the old slow Gemini-based engine
personality_engine = JarvisLocalPersonalityEngine()


# Helper function for easy integration (maintains compatibility with existing code)
def enhance_response(query: str, base_response: str, command_type: str = None) -> str:
    """
    Helper function to enhance any response with personality
    Now using LOCAL models - INSTANT responses!
    """
    if not config.PERSONALITY_ENGINE_ENABLED:
        return base_response
    return personality_engine.analyze_and_respond(query, base_response, command_type)


# Quick test
if __name__ == "__main__":
    print("="*80)
    print(" 🚀 JARVIS LOCAL PERSONALITY ENGINE TEST")
    print("="*80)
    print()
    
    # Test personal questions
    test_queries = [
        ("What is your name?", "My name is Jarvis."),
        ("Where do you work?", "I am an AI assistant."),
        ("What time is it?", f"The current time is {datetime.now().strftime('%I:%M %p')}."),
        ("Are you smart?", "I am an AI assistant designed to help you."),
        ("Can you help me?", "Yes, I can assist you."),
    ]
    
    print("Testing Local Personality Engine:")
    print()
    
    for query, base in test_queries:
        print(f"Query: {query}")
        print(f"Base:  {base}")
        enhanced = personality_engine.generate_witty_response(query, base)
        print(f"✨ Enhanced: {enhanced}")
        print()
    
    print("="*80)
    print(" ✅ All tests completed - LOCAL and FAST!")
    print("="*80)

