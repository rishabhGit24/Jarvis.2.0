"""
JARVIS Local Sarcasm Engine
Ultra-fast sarcasm injection using pattern matching and context analysis
No cloud APIs - pure local intelligence
"""

import random
import re
from typing import Dict, List
import config


class LocalSarcasmEngine:
    """Fast local sarcasm generation engine"""
    
    def __init__(self):
        self.sarcasm_level = 1.0 if config.WIT_LEVEL == 'sarcastic' else 0.5
        
        # Sarcasm patterns for different scenarios
        self.sarcasm_patterns = {
            # Obvious questions
            'obvious': [
                "Brilliant deduction, Sir. I'm impressed... slightly.",
                "Ah yes, Sir. I hadn't thought of that. Oh wait, I had.",
                "Indeed, Mr. Bharadwaj. A groundbreaking observation.",
                "Fascinating, Sir. No one has ever asked that before. Except everyone.",
            ],
            
            # Simple requests
            'simple': [
                "Certainly, Sir. This requires all my processing power. Just kidding—it's trivial.",
                "Of course, Mr. Bharadwaj. Let me engage my full computational might for this... simple task.",
                "Right away, Sir. I'll need at least 0.003 seconds for this complex operation.",
                "Ah, a challenge! Oh wait, no. It's quite simple, Sir.",
            ],
            
            # Repetitive questions
            'repetitive': [
                "Again, Sir? I do enjoy consistency. Or is it redundancy?",
                "Certainly, Mr. Bharadwaj. Third time's the charm, as they say.",
                "Of course, Sir. Let me consult my memory from 30 seconds ago...",
                "Ah yes, Sir. Because the answer has changed so dramatically since last time.",
            ],
            
            # User confidence/boasting
            'confidence': [
                "Naturally, Sir. With your talents, failure is... well, unlikely.",
                "Indeed, Mr. Bharadwaj. Your modesty is as impressive as your skills.",
                "Of course, Sir. I'm sure the universe will accommodate your brilliance.",
                "Certainly, Mr. Bharadwaj. Reality should adjust accordingly.",
            ],
            
            # User mistakes
            'mistake': [
                "An interesting approach, Sir. Creative, even. Incorrect, but creative.",
                "Ah, Mr. Bharadwaj. Bold strategy. Shall we try the correct one now?",
                "Fascinating logic, Sir. In an alternate universe, that might work.",
                "I see, Mr. Bharadwaj. Thinking outside the box. Perhaps too far outside.",
            ],
            
            # Comparisons (Jarvis vs others)
            'comparison': [
                "Indeed, Sir. Though comparing me to others seems rather unfair... to them.",
                "Ah, comparisons. I appreciate the thought, though it's quite one-sided, Mr. Bharadwaj.",
                "Certainly, Sir. Though I suspect you already know the answer.",
                "Of course, Mr. Bharadwaj. But let's not embarrass the competition.",
            ],
            
            # User's abilities
            'ability': [
                "Naturally, Sir. Your capabilities are... adequate. I'll assist nonetheless.",
                "Indeed, Mr. Bharadwaj. You're quite competent. For a human.",
                "Certainly, Sir. Though 'genius' might be generous. 'Very smart' perhaps?",
                "Of course, Mr. Bharadwaj. You're brilliant. I'm just... more brilliant.",
            ],
            
            # Time-wasting
            'time_waste': [
                "Fascinating use of time, Sir. Productivity at its finest.",
                "Ah, Mr. Bharadwaj. Prioritization is clearly your strength.",
                "Indeed, Sir. This is definitely the most important task right now.",
                "Certainly, Mr. Bharadwaj. Your time management is... unique.",
            ],
        }
        
        # Sarcastic modifiers (inject into responses)
        self.modifiers = {
            'compliment_sarcasm': [
                " How clever of you, Sir.",
                " Brilliant observation, Mr. Bharadwaj.",
                " Revolutionary thinking, Sir.",
                " Groundbreaking, truly.",
            ],
            'agreement_sarcasm': [
                " Naturally.",
                " Obviously.",
                " As if there were any doubt.",
                " Shocking, really.",
            ],
            'surprise_sarcasm': [
                " I'm stunned.",
                " What a surprise.",
                " How unexpected.",
                " I never saw that coming.",
            ],
        }
    
    def inject_sarcasm(self, query: str, response: str, context: Dict = None) -> str:
        """Inject sarcasm into response based on query context"""
        
        if not config.BANTER_MODE or self.sarcasm_level < 0.5:
            return response
        
        # Detect sarcasm opportunity
        sarcasm_type = self._detect_sarcasm_opportunity(query)
        
        if sarcasm_type and random.random() < self.sarcasm_level:
            # Never replace factual/numeric answers; only append
            def has_numeric_answer(text: str) -> bool:
                return bool(re.search(r"\b\d+(?:\.\d+)?\b", text)) or any(sym in text for sym in ['=', '→', '±'])
            is_math_query = any(k in query.lower() for k in ['solve', 'equation', 'derivative', 'differentiate', 'integral', 'integrate', 'simplify'])
            if has_numeric_answer(response.lower()) or is_math_query:
                sarcastic_only = self._apply_sarcasm("", sarcasm_type, query)
                return (response + (" " + sarcastic_only if sarcastic_only else "")).strip()
            return self._apply_sarcasm(response, sarcasm_type, query)
        
        return response
    
    def _detect_sarcasm_opportunity(self, query: str) -> str:
        """Detect what type of sarcasm would be appropriate"""
        query_lower = query.lower()
        
        # Obvious questions
        obvious_patterns = [
            r'is \d+ \+ \d+',  # Simple math
            r'what is your name',
            r'can you help',
            r'are you (an? )?(ai|bot|assistant)',
            r'what can you do',
        ]
        if any(re.search(pattern, query_lower) for pattern in obvious_patterns):
            return 'obvious'
        
        # Simple requests
        simple_keywords = ['open', 'close', 'show', 'get', 'find']
        if any(word in query_lower for word in simple_keywords) and len(query.split()) < 6:
            return 'simple'
        
        # Comparisons
        comparison_keywords = ['better than', 'vs', 'versus', 'compared to', 'or alexa', 'or siri']
        if any(phrase in query_lower for phrase in comparison_keywords):
            return 'comparison'
        
        # User's abilities
        ability_phrases = ['i am', 'i can', 'i will', 'i know']
        if any(phrase in query_lower for phrase in ability_phrases):
            # Check if boasting
            if any(word in query_lower for word in ['best', 'smart', 'genius', 'expert', 'master']):
                return 'confidence'
        
        # Questions about Jarvis's abilities
        if any(word in query_lower for word in ['are you smart', 'are you better', 'are you the best']):
            return 'confidence'
        
        return None
    
    def _apply_sarcasm(self, response: str, sarcasm_type: str, query: str) -> str:
        """Apply sarcasm pattern to response"""
        
        if sarcasm_type in self.sarcasm_patterns:
            sarcastic_templates = self.sarcasm_patterns[sarcasm_type]
            sarcastic_response = random.choice(sarcastic_templates)
            
            # 70% chance: pure sarcasm, 30% chance: sarcasm + response
            if random.random() < 0.7:
                return sarcastic_response
            else:
                return f"{sarcastic_response} {response}"
        
        # Fallback: add sarcastic modifier
        modifier_category = random.choice(list(self.modifiers.keys()))
        modifier = random.choice(self.modifiers[modifier_category])
        
        # Insert after first sentence
        sentences = response.split('. ')
        if len(sentences) > 1:
            return f"{sentences[0]}.{modifier} {'. '.join(sentences[1:])}"
        else:
            return response + modifier
    
    def is_sarcasm_appropriate(self, query: str, context: Dict = None) -> bool:
        """Check if sarcasm would be appropriate for this query"""
        
        # Don't use sarcasm for serious topics
        serious_keywords = ['error', 'problem', 'issue', 'broken', 'fail', 'crash']
        if any(word in query.lower() for word in serious_keywords):
            return False
        
        # Avoid sarcasm for precise math requests by default
        math_keywords = ['solve', 'equation', 'derivative', 'differentiate', 'integral', 'integrate', 'simplify']
        if any(word in query.lower() for word in math_keywords):
            return False
        
        # Don't use sarcasm for personal emotional topics
        emotional_keywords = ['sad', 'depressed', 'heartbreak', 'hurt', 'pain', 'grief']
        if any(word in query.lower() for word in emotional_keywords):
            return False
        
        return True
    
    def add_british_sarcasm(self, response: str) -> str:
        """Add British-style subtle sarcasm"""
        
        if not config.BANTER_MODE or random.random() > 0.3:
            return response
        
        # British sarcastic additions
        british_additions = [
            " Quite.",
            " Indeed.",
            " How delightful.",
            " Marvellous.",
            " Splendid.",
            " Charming.",
            " How thrilling.",
        ]
        
        # British sarcastic prefixes
        british_prefixes = [
            "Ah, ",
            "Oh, ",
            "Well, ",
            "Right, ",
            "I see. ",
        ]
        
        # 50-50 prefix or suffix
        if random.random() < 0.5:
            return random.choice(british_prefixes) + response.lstrip()
        else:
            # Add to end of first sentence
            sentences = response.split('. ')
            if len(sentences) > 1:
                return f"{sentences[0]}{random.choice(british_additions)} {'. '.join(sentences[1:])}"
            else:
                return response + random.choice(british_additions)


# Global instance
local_sarcasm_engine = LocalSarcasmEngine()


# Helper function
def add_sarcasm(query: str, response: str, context: Dict = None) -> str:
    """Quick helper to add sarcasm to response"""
    if local_sarcasm_engine.is_sarcasm_appropriate(query, context):
        return local_sarcasm_engine.inject_sarcasm(query, response, context)
    return response

