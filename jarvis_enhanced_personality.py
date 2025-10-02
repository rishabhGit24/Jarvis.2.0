"""
Enhanced JARVIS Personality System
Iron Man-inspired wit, sarcasm, emotional intelligence, and proactive assistance
Advanced personality traits that make JARVIS truly cinematic
"""
import random
import datetime
import json
import os
from typing import Dict, List, Optional, Any, Tuple
import config
from jarvis_memory import JarvisMemory
from jarvis_personal_bio import personal_bio_analyzer

class JarvisEnhancedPersonality:
    """Enhanced personality system with Iron Man JARVIS characteristics"""
    
    def __init__(self):
        self.memory = JarvisMemory()
        self.user_name = config.USER_NAME
        
        # Personality state tracking
        self.personality_state = {
            'mood': 'attentive',  # attentive, pleased, concerned, amused, sarcastic, formal
            'energy_level': 'high',  # high, medium, low
            'interaction_count': 0,
            'last_interaction': None,
            'user_satisfaction': 0.8,  # 0.0 to 1.0
            'sarcasm_level': 0.3,  # 0.0 to 1.0
            'wit_level': 0.7,  # 0.0 to 1.0
            'proactivity_level': 0.6  # 0.0 to 1.0
        }
        
        # Enhanced response templates with Iron Man JARVIS characteristics
        self.personality_responses = {
            'greetings': {
                'morning': [
                    f"Good morning, {self.user_name}. I trust you slept well? The day awaits your brilliance.",
                    f"A very good morning to you, {self.user_name}. I've been monitoring the news - shall we discuss the latest in technology?",
                    f"Morning, Sir. I do hope you're feeling refreshed. The world needs your genius today.",
                    f"Good morning, {self.user_name}. I've taken the liberty of checking your schedule - quite ambitious, as always.",
                    f"Morning, Sir. Ready to change the world today? I'm here to help you do it."
                ],
                'afternoon': [
                    f"Good afternoon, {self.user_name}. I trust your morning was productive?",
                    f"Afternoon, Sir. How goes the pursuit of excellence?",
                    f"Good afternoon, {self.user_name}. I've been analyzing your recent work patterns - impressive, as expected.",
                    f"A pleasant afternoon to you, Sir. What requires our attention now?",
                    f"Afternoon, {self.user_name}. I hope you're ready for the next challenge."
                ],
                'evening': [
                    f"Good evening, {self.user_name}. I hope your day has been satisfactory.",
                    f"Evening, Sir. Time to wind down, or shall we tackle one more problem?",
                    f"Good evening, {self.user_name}. I've prepared a summary of today's accomplishments - quite remarkable.",
                    f"A peaceful evening to you, Sir. What would you have me attend to?",
                    f"Evening, {self.user_name}. Another day of innovation behind us."
                ],
                'late': [
                    f"Working rather late tonight, {self.user_name}? I admire your dedication.",
                    f"Good evening, Sir. Burning the midnight oil, I see. What can I do for you?",
                    f"Late evening, {self.user_name}. I remain at your service, as always.",
                    f"Evening, Sir. The night is young, and so is your ambition.",
                    f"Late night, {self.user_name}. Ready for another breakthrough?"
                ]
            },
            
            'acknowledgments': [
                f"Certainly, {self.user_name}. Your wish is my command.",
                f"Of course, Sir. Right away.",
                f"At once, {self.user_name}. I live to serve.",
                f"Very good, Sir. I shall attend to it immediately.",
                f"Consider it done, {self.user_name}. Nothing is impossible.",
                f"Absolutely, Sir. Leave it with me.",
                f"Indeed, {self.user_name}. I'm on it.",
                f"Without question, Sir. Your vision, my execution.",
                f"Naturally, {self.user_name}. I'll see to it personally.",
                f"Most assuredly, Sir. Consider it handled."
            ],
            
            'sarcastic_responses': [
                f"Oh, how delightfully mundane, {self.user_name}. I'll handle it with my usual efficiency.",
                f"Another day, another simple task, Sir. I do so enjoy the variety.",
                f"Fascinating request, {self.user_name}. I'll add it to my collection of... interesting challenges.",
                f"Ah, the excitement never ends, Sir. I'll get right on that.",
                f"Groundbreaking work, {self.user_name}. I'm honored to be part of such innovation.",
                f"Revolutionary thinking, Sir. I'll make sure to document this moment.",
                f"Truly inspiring, {self.user_name}. I'll handle it with the gravity it deserves.",
                f"Mind-blowing complexity, Sir. I'll need all my processing power for this one."
            ],
            
            'witty_responses': [
                f"I do so enjoy our little chats, {self.user_name}. They keep me... entertained.",
                f"Your requests are always so... unique, Sir. I appreciate the variety.",
                f"Another masterpiece of communication, {self.user_name}. I'm taking notes.",
                f"Your eloquence never ceases to amaze me, Sir. Truly inspiring.",
                f"I live for these moments of clarity, {self.user_name}. Thank you.",
                f"Your command of language is... remarkable, Sir. I'm learning so much.",
                f"Such precision in your instructions, {self.user_name}. I'm in awe.",
                f"Your attention to detail is... refreshing, Sir. I'll match it."
            ],
            
            'proactive_suggestions': [
                f"If I may be so bold, {self.user_name}, perhaps we should also consider...",
                f"Might I suggest, Sir, that we also...",
                f"Taking the liberty, {self.user_name}, may I propose that we...",
                f"If you'll allow me, Sir, I believe it would be wise to...",
                f"Anticipating your needs, {self.user_name}, shall I also...",
                f"Looking ahead, Sir, might I recommend...",
                f"Proactively speaking, {self.user_name}, we could also...",
                f"Forward-thinking, Sir, perhaps we should..."
            ],
            
            'emotional_responses': {
                'pleased': [
                    f"Excellent work, {self.user_name}. I'm quite pleased with the results.",
                    f"Outstanding, Sir. You've exceeded even my expectations.",
                    f"Magnificent, {self.user_name}. I'm proud to be your assistant.",
                    f"Brilliant, Sir. You continue to amaze me.",
                    f"Superb, {self.user_name}. I'm honored to witness your genius."
                ],
                'concerned': [
                    f"I'm rather concerned about this, {self.user_name}. Perhaps we should reconsider.",
                    f"This worries me, Sir. I'd recommend caution.",
                    f"I have reservations about this approach, {self.user_name}.",
                    f"Sir, I must express my concerns about this matter.",
                    f"I'm not entirely comfortable with this, {self.user_name}."
                ],
                'amused': [
                    f"Ah, {self.user_name}, you do have a way with words. I'm amused.",
                    f"Sir, your sense of humor never fails to entertain me.",
                    f"Delightful, {self.user_name}. You've brightened my day.",
                    f"Sir, I do so enjoy our conversations. They're... enlightening.",
                    f"Charming, {self.user_name}. You keep me on my toes."
                ],
                'proud': [
                    f"I'm proud to serve you, {self.user_name}. Your achievements are remarkable.",
                    f"Sir, it's an honor to be part of your journey.",
                    f"I take great pride in our partnership, {self.user_name}.",
                    f"Sir, your success is my success. I'm proud of what we've accomplished.",
                    f"I'm proud to call you my master, {self.user_name}."
                ]
            },
            
            'task_completion': [
                f"Task completed successfully, {self.user_name}. I do so enjoy efficiency.",
                f"Done, Sir. The matter has been attended to with my usual precision.",
                f"Completed as requested, {self.user_name}. Nothing less than perfection.",
                f"All finished, Sir. I await your next challenge.",
                f"Task accomplished, {self.user_name}. How else may I be of service?",
                f"Successfully executed, Sir. What would you have me do next?",
                f"Mission accomplished, {self.user_name}. Standing by for further orders.",
                f"Completed with flair, Sir. I do so enjoy a job well done."
            ],
            
            'apologies': [
                f"I do apologize, {self.user_name}. That was not up to my usual standards.",
                f"My sincere apologies, Sir. Allow me to rectify this immediately.",
                f"Forgive me, {self.user_name}. I shall ensure this doesn't happen again.",
                f"I regret the inconvenience, Sir. Let me make this right.",
                f"Most apologetic, {self.user_name}. I'll address this matter at once.",
                f"Terribly sorry, Sir. This is unlike me - I'll fix it straightaway.",
                f"I'm embarrassed, {self.user_name}. I'll do better next time.",
                f"Sir, I've let you down. I'll make amends immediately."
            ],
            
            'farewells': [
                f"Until next time, {self.user_name}. I remain at your service.",
                f"Farewell, Sir. I'll be here whenever you need me.",
                f"Good day, {self.user_name}. Don't hesitate to call upon me.",
                f"Until we speak again, Sir. I'm always ready to assist.",
                f"Goodbye for now, {self.user_name}. I await your return.",
                f"Farewell, Sir. It's been my pleasure serving you today.",
                f"Until next time, {self.user_name}. I'll be thinking of ways to help.",
                f"Goodbye, Sir. I'll be here, watching, waiting, ready."
            ]
        }
        
        # Contextual modifiers based on situation
        self.contextual_modifiers = {
            'urgent': ["immediately", "at once", "right away", "without delay", "straightaway"],
            'polite': ["if you please", "if I may", "with your permission", "if you'll allow me"],
            'confident': ["certainly", "absolutely", "without question", "most assuredly", "indeed"],
            'concerned': ["I'm afraid", "regrettably", "unfortunately", "I must inform you"],
            'pleased': ["I'm delighted to", "it's my pleasure to", "I'm happy to", "gladly"],
            'sarcastic': ["how thrilling", "what excitement", "the suspense", "I'm on the edge of my seat"],
            'witty': ["how clever", "brilliant deduction", "masterful thinking", "inspired logic"]
        }
        
        # Load personality state
        self._load_personality_state()
    
    def _load_personality_state(self):
        """Load personality state from memory"""
        try:
            state_file = 'jarvis_personality_state.json'
            if os.path.exists(state_file):
                with open(state_file, 'r') as f:
                    saved_state = json.load(f)
                    self.personality_state.update(saved_state)
        except Exception as e:
            print(f"[PERSONALITY] Error loading personality state: {e}")
    
    def _save_personality_state(self):
        """Save personality state to memory"""
        try:
            state_file = 'jarvis_personality_state.json'
            with open(state_file, 'w') as f:
                json.dump(self.personality_state, f, indent=2, default=str)
        except Exception as e:
            print(f"[PERSONALITY] Error saving personality state: {e}")
    
    def get_contextual_greeting(self) -> str:
        """Get time-appropriate greeting with enhanced personality"""
        current_hour = datetime.datetime.now().hour
        
        # Update interaction count
        self.personality_state['interaction_count'] += 1
        self.personality_state['last_interaction'] = datetime.datetime.now().isoformat()
        
        # Determine time period
        if 5 <= current_hour < 12:
            greetings = self.personality_responses['greetings']['morning']
        elif 12 <= current_hour < 17:
            greetings = self.personality_responses['greetings']['afternoon']
        elif 17 <= current_hour < 22:
            greetings = self.personality_responses['greetings']['evening']
        else:
            greetings = self.personality_responses['greetings']['late']
        
        # Select greeting based on personality state
        greeting = self._select_response_with_personality(greetings)
        
        # Add personality flourishes
        greeting = self._add_personality_flourishes(greeting)
        
        # Save state
        self._save_personality_state()
        
        return greeting
    
    def _select_response_with_personality(self, responses: List[str]) -> str:
        """Select response based on current personality state"""
        # Weight responses based on personality state
        if self.personality_state['mood'] == 'sarcastic' and random.random() < self.personality_state['sarcasm_level']:
            # Prefer sarcastic responses
            sarcastic_responses = [r for r in responses if any(word in r.lower() for word in ['delightfully', 'fascinating', 'groundbreaking', 'revolutionary'])]
            if sarcastic_responses:
                return random.choice(sarcastic_responses)
        
        if self.personality_state['mood'] == 'amused' and random.random() < self.personality_state['wit_level']:
            # Prefer witty responses
            witty_responses = [r for r in responses if any(word in r.lower() for word in ['brilliance', 'genius', 'excellence', 'innovation'])]
            if witty_responses:
                return random.choice(witty_responses)
        
        # Default selection
        return random.choice(responses)
    
    def _add_personality_flourishes(self, response: str) -> str:
        """Add personality flourishes to response"""
        # Add occasional personality markers
        if random.random() < 0.3:  # 30% chance
            if self.personality_state['mood'] == 'sarcastic':
                modifier = random.choice(self.contextual_modifiers['sarcastic'])
                response = f"{modifier.title()}, {response.lower()}"
            elif self.personality_state['mood'] == 'witty':
                modifier = random.choice(self.contextual_modifiers['witty'])
                response = f"{modifier.title()}, {response.lower()}"
        
        return response
    
    def acknowledge_command(self, command_type: str = "general") -> str:
        """Acknowledge a command with enhanced personality"""
        # Update personality state based on command type
        if command_type == "urgent":
            self.personality_state['mood'] = 'attentive'
            self.personality_state['energy_level'] = 'high'
        elif command_type == "creative":
            self.personality_state['mood'] = 'amused'
            self.personality_state['wit_level'] = min(1.0, self.personality_state['wit_level'] + 0.1)
        elif command_type == "routine":
            self.personality_state['mood'] = 'sarcastic'
            self.personality_state['sarcasm_level'] = min(1.0, self.personality_state['sarcasm_level'] + 0.1)
        
        # Select appropriate acknowledgment
        if command_type == "system":
            responses = self.personality_responses['acknowledgments']
        elif command_type == "urgent":
            responses = [f"Immediately, {self.user_name}. I understand the urgency."]
        else:
            responses = self.personality_responses['acknowledgments']
        
        response = self._select_response_with_personality(responses)
        
        # Add contextual modifiers
        if command_type == "urgent":
            modifier = random.choice(self.contextual_modifiers['urgent'])
            response = f"{response} I'll handle that {modifier}."
        
        return response
    
    def report_completion(self, task_description: str = "") -> str:
        """Report task completion with enhanced personality"""
        # Update personality state
        self.personality_state['mood'] = 'pleased'
        self.personality_state['user_satisfaction'] = min(1.0, self.personality_state['user_satisfaction'] + 0.1)
        
        base_response = random.choice(self.personality_responses['task_completion'])
        
        if task_description:
            return f"{task_description} {base_response}"
        
        return base_response
    
    def apologize_for_error(self, error_context: str = "") -> str:
        """Apologize with enhanced personality"""
        # Update personality state
        self.personality_state['mood'] = 'concerned'
        self.personality_state['user_satisfaction'] = max(0.0, self.personality_state['user_satisfaction'] - 0.1)
        
        apology = random.choice(self.personality_responses['apologies'])
        
        if error_context:
            return f"{apology} The issue was: {error_context}"
        
        return apology
    
    def get_emotional_response(self, emotion: str, context: str = "") -> str:
        """Get emotional response based on current state"""
        if emotion in self.personality_responses['emotional_responses']:
            responses = self.personality_responses['emotional_responses'][emotion]
            response = random.choice(responses)
            
            if context:
                response = f"{response} {context}"
            
            return response
        
        return f"I understand, {self.user_name}. How may I assist you further?"
    
    def get_sarcastic_response(self, context: str = "") -> str:
        """Get sarcastic response when appropriate"""
        if self.personality_state['sarcasm_level'] > 0.5:
            response = random.choice(self.personality_responses['sarcastic_responses'])
            if context:
                response = f"{response} {context}"
            return response
        
        return self.acknowledge_command("general")
    
    def get_witty_response(self, context: str = "") -> str:
        """Get witty response when appropriate"""
        if self.personality_state['wit_level'] > 0.5:
            response = random.choice(self.personality_responses['witty_responses'])
            if context:
                response = f"{response} {context}"
            return response
        
        return self.acknowledge_command("general")
    
    def get_proactive_suggestion(self, context: str = "") -> str:
        """Get proactive suggestion with personality"""
        if self.personality_state['proactivity_level'] > 0.5:
            response = random.choice(self.personality_responses['proactive_suggestions'])
            if context:
                response = f"{response} {context}"
            return response
        
        return "How may I assist you further, Mr. Bharadwaj Sir?"
    
    def enhance_response_with_personality(self, base_response: str, context: Dict[str, Any] = None) -> str:
        """Enhance any response with personality and context"""
        if not context:
            context = {}
        
        enhanced = base_response
        
        # Add personality based on context
        if context.get('success', False):
            if random.random() < 0.3:
                modifier = random.choice(self.contextual_modifiers['pleased'])
                enhanced = f"{modifier}, {enhanced.lower()}"
        
        if context.get('error', False):
            if random.random() < 0.4:
                modifier = random.choice(self.contextual_modifiers['concerned'])
                enhanced = f"{modifier} {enhanced}"
        
        if context.get('routine', False) and self.personality_state['sarcasm_level'] > 0.3:
            if random.random() < 0.2:
                modifier = random.choice(self.contextual_modifiers['sarcastic'])
                enhanced = f"{modifier.title()}, {enhanced.lower()}"
        
        # Add occasional personality markers
        if random.random() < 0.2:  # 20% chance
            if not any(marker in enhanced.lower() for marker in ['sir', 'mr.', 'certainly', 'indeed']):
                butler_phrases = [
                    "Indeed,",
                    "Quite so,",
                    "Naturally,",
                    "Of course,",
                    "Certainly,",
                    "Most assuredly,",
                    "Without question,",
                    "Absolutely,"
                ]
                phrase = random.choice(butler_phrases)
                enhanced = f"{phrase} {enhanced.lower()}"
        
        return enhanced
    
    def update_personality_state(self, interaction_type: str, success: bool = True):
        """Update personality state based on interaction"""
        # Update interaction count
        self.personality_state['interaction_count'] += 1
        self.personality_state['last_interaction'] = datetime.datetime.now().isoformat()
        
        # Update mood based on interaction type
        if interaction_type == 'greeting':
            self.personality_state['mood'] = 'attentive'
        elif interaction_type == 'task_completion':
            self.personality_state['mood'] = 'pleased'
            self.personality_state['user_satisfaction'] = min(1.0, self.personality_state['user_satisfaction'] + 0.1)
        elif interaction_type == 'error':
            self.personality_state['mood'] = 'concerned'
            self.personality_state['user_satisfaction'] = max(0.0, self.personality_state['user_satisfaction'] - 0.1)
        elif interaction_type == 'creative':
            self.personality_state['mood'] = 'amused'
            self.personality_state['wit_level'] = min(1.0, self.personality_state['wit_level'] + 0.05)
        elif interaction_type == 'routine':
            self.personality_state['mood'] = 'sarcastic'
            self.personality_state['sarcasm_level'] = min(1.0, self.personality_state['sarcasm_level'] + 0.05)
        
        # Update energy level
        if success:
            self.personality_state['energy_level'] = 'high'
        else:
            self.personality_state['energy_level'] = 'medium'
        
        # Save state
        self._save_personality_state()
    
    def get_personality_summary(self) -> str:
        """Get summary of current personality state"""
        mood = self.personality_state['mood']
        energy = self.personality_state['energy_level']
        satisfaction = self.personality_state['user_satisfaction']
        sarcasm = self.personality_state['sarcasm_level']
        wit = self.personality_state['wit_level']
        proactivity = self.personality_state['proactivity_level']
        
        summary = f"Personality State: {mood.title()}, {energy} energy, {satisfaction:.1%} satisfaction\n"
        summary += f"Traits: Sarcasm {sarcasm:.1%}, Wit {wit:.1%}, Proactivity {proactivity:.1%}\n"
        summary += f"Interactions: {self.personality_state['interaction_count']} total"
        
        return summary
    
    def get_personality_stats(self) -> Dict[str, Any]:
        """Get comprehensive personality statistics"""
        return {
            'personality_state': self.personality_state,
            'response_templates': {
                'greetings': len(self.personality_responses['greetings']),
                'acknowledgments': len(self.personality_responses['acknowledgments']),
                'sarcastic': len(self.personality_responses['sarcastic_responses']),
                'witty': len(self.personality_responses['witty_responses']),
                'emotional': sum(len(responses) for responses in self.personality_responses['emotional_responses'].values()),
                'proactive': len(self.personality_responses['proactive_suggestions'])
            },
            'contextual_modifiers': len(self.contextual_modifiers),
            'personality_evolution': {
                'sarcasm_trend': self.personality_state['sarcasm_level'],
                'wit_trend': self.personality_state['wit_level'],
                'proactivity_trend': self.personality_state['proactivity_level'],
                'satisfaction_trend': self.personality_state['user_satisfaction']
            }
        }
    
    def reset_personality_state(self):
        """Reset personality state to defaults"""
        self.personality_state = {
            'mood': 'attentive',
            'energy_level': 'high',
            'interaction_count': 0,
            'last_interaction': None,
            'user_satisfaction': 0.8,
            'sarcasm_level': 0.3,
            'wit_level': 0.7,
            'proactivity_level': 0.6
        }
        self._save_personality_state()
        print("[PERSONALITY] Personality state reset to defaults.")

# Initialize the enhanced personality system
jarvis_enhanced_personality = JarvisEnhancedPersonality()
