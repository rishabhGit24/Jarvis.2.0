"""
JARVIS Local Personal Info Model
Ultra-fast local model for answering personal questions
No cloud APIs - pure local processing with keyword matching and fuzzy search
"""

import re
import json
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from fuzzywuzzy import fuzz
from fuzzywuzzy import process
import config


class LocalPersonalInfoModel:
    """Fast local model for personal information retrieval"""
    
    def __init__(self):
        self.personal_data = self._load_personal_info()
        self.quick_facts = self._build_quick_facts()
        self.keyword_map = self._build_keyword_map()
        
    def _load_personal_info(self) -> Dict:
        """Load and parse personal info from file"""
        try:
            with open(config.PERSONAL_BIO_FILE, 'r') as f:
                raw_text = f.read()
            
            # Parse into structured data
            data = {
                'name': 'Rishabh Bharadwaj R',
                'birth_date': '31st October 2003',
                'age': datetime.now().year - 2003,
                'location': 'Bangalore',
                'current_company': 'SpeakUp (formerly People-Intouch BV)',
                'role': 'Software Engineer',
                'salary': '20000 per month (internship)',
                'college': 'Global Academy of Technology',
                'stream': 'Information Science and Technology',
                'semester': '7th semester',
                'graduation_year': 2025,
                
                # Family
                'family': {
                    'father': 'Ravi Krishnamurthy',
                    'mother': 'R S Roopa',
                    'brother': 'Sai Rakshith Ravi (5 years older)',
                },
                
                # Friends
                'close_friends': ['Dhatri', 'Shashank B R'],
                'school_friends': ['Dhatri', 'Amrita', 'Prerana', 'Anagha', 'Ananya', 'Varsha'],
                'college_friend': 'Namratha Rao (past relationship, heartbroken)',
                
                # Education
                'school': 'Little Flower Public School',
                'puc_college': 'Jain College',
                'scores': {
                    '10th': '70.6%',
                    '2nd_puc': '81%',
                    'engineering_cgpa': '8.9',
                },
                
                # Career
                'internships': [
                    'BITS Pilani',
                    'Anthropod.in (Full Stack Engineer)',
                    'Vxceed Private Limited (Frontend Intern, 20k/month)',
                ],
                'job_offers': [
                    'Cognizant - GENC (4 LPA)',
                    'Infosys (3.6 LPA)',
                ],
                
                # Personal traits
                'mentor': 'Mr. Anand Panduranga',
                'workout': 'Home workout - 2.5 hours daily',
                'equipment': 'Dumbbells: 4kg and 7.5kg sets',
                'gym_allowed': False,
                
                # Goals & Inspiration
                'goals': [
                    'Reach epitome of success',
                    'Buy Mercedes cars',
                    'Remain bachelor',
                    'Focus on career, knowledge, spirituality, family',
                ],
                'role_models': [
                    'Elon Musk',
                    'Steve Jobs',
                    'Albert Einstein',
                    'Stephen Hawking',
                    'Nikola Tesla',
                    'Ratan Tata',
                    'Brian Greene',
                    'Larry Ellison',
                ],
                'favorite_subjects': ['AI', 'Quantum Physics', 'Astrophysics', 'Time Travel'],
                'inspired_by': ['Marvel Iron Man JARVIS', 'Tech movies'],
                
                # Life story
                'challenges': [
                    'Heartbreak from Namratha Rao (4th semester)',
                    'Low CET scores',
                    'Grandmother passing away',
                    'Branch change from Electrical to Information Science',
                ],
                'strengths': [
                    'Brilliant and quick',
                    'Motivated coder',
                    'Mental resilience',
                    'Family-oriented',
                ],
                
                # Cousins
                'cousins': ['Mohit Sharma', 'Sudhi', 'Vismay', 'Vanditha'],
                
                'raw_text': raw_text
            }
            
            return data
            
        except Exception as e:
            print(f"[LOCAL PERSONAL INFO] Error loading personal info: {e}")
            return {}
    
    def _build_quick_facts(self) -> Dict[str, str]:
        """Build quick-access fact dictionary"""
        data = self.personal_data
        
        facts = {
            # Identity
            'name': f"Your name is {data['name']}.",
            'full_name': f"Your full name is {data['name']}, born on {data['birth_date']}.",
            'birthday': f"Your birthday is {data['birth_date']}. You are {data['age']} years old.",
            'age': f"You are {data['age']} years old, born on {data['birth_date']}.",
            'birthplace': f"You were born in {data['location']} and brought up there.",
            
            # Current status
            'job': f"You work at {data['current_company']} as a {data['role']}.",
            'company': f"You currently work at {data['current_company']}, previously known as People-Intouch BV. Your Employer of Record is being moved from Randstad to Upgrad.",
            'salary': f"You earn {data['salary']} as an intern at Vxceed Private Limited.",
            'college': f"You study at {data['college']}, pursuing {data['stream']}. You're in your {data['semester']}.",
            'education': f"You're in {data['semester']} at {data['college']}, studying {data['stream']}.",
            
            # Family
            'family': f"Your family consists of your father {data['family']['father']}, mother {data['family']['mother']}, and elder brother {data['family']['brother']}. You love your family dearly.",
            'father': f"Your father is {data['family']['father']}, an electronics engineer.",
            'mother': f"Your mother is {data['family']['mother']}, holding a double degree in MA Kannada.",
            'brother': f"Your elder brother is {data['family']['brother']}, 5 years older than you, also an electronics engineer.",
            'dad': f"Your father is {data['family']['father']}, an electronics engineer.",
            'mom': f"Your mother is {data['family']['mother']}, with a double degree in MA Kannada.",
            
            # Friends
            'friends': f"Your closest friends are {', '.join(data['close_friends'])}. Your school friends include {', '.join(data['school_friends'][:3])}.",
            'best_friend': f"Your closest friends are {' and '.join(data['close_friends'])}. They've been there for you through tough times.",
            'dhatri': "Dhatri is your old school friend who reconnected with you and has been incredibly helpful over the past year.",
            'shashank': "Shashank B R became a close friend during your 4th semester. He helped you through your heartbreak and coincidentally went through a breakup himself.",
            
            # Relationships
            'heartbreak': f"You dated {data['college_friend']} for about a month in 4th semester, but she had feelings for another guy. It devastated you for several semesters.",
            'love': f"You were heartbroken by {data['college_friend']}. You decided to remain a bachelor and focus on career, knowledge, spirituality, and family.",
            'relationship': "You decided to pursue being a bachelor your whole life after your heartbreak, dedicating yourself to career, technology, and family.",
            
            # Education journey
            'school': f"You studied at {data['school']} in ICSE board, scoring {data['scores']['10th']} in 10th standard.",
            'scores': f"You scored {data['scores']['10th']} in 10th, {data['scores']['2nd_puc']} in 2nd PUC, and {data['scores']['engineering_cgpa']} CGPA in engineering.",
            'branch_change': f"You started in Electrical and Electronics, then worked extremely hard in first year to score {data['scores']['engineering_cgpa']} CGPA to change your branch to Information Science.",
            
            # Career
            'internships': f"You've done internships at: {', '.join(data['internships'])}.",
            'offers': f"You have job offers from: {', '.join(data['job_offers'])}.",
            'experience': f"You worked at Anthropod.in as a Full Stack Engineer, building custom AI chatbots with GPT. Currently interning at Vxceed.",
            
            # Personal
            'workout': f"You workout at home for {data['workout']} with dumbbells (4kg and 7.5kg sets). You're not allowed to go to the gym.",
            'fitness': f"You do {data['workout']} at home because you're not allowed to go to the gym. You use 4kg and 7.5kg dumbbell sets.",
            'mentor': f"Your mentor is {data['mentor']}, who suggested your branch change and has motivated you throughout your engineering degree.",
            
            # Inspiration
            'goals': f"Your goals: {', '.join(data['goals'][:2])}. You want to remain a bachelor and focus on career.",
            'dream': "Your dream is to buy Mercedes cars and reach the epitome of success in emerging technology.",
            'mercedes': "Your dream is to buy Mercedes cars. You're heavily motivated to achieve your financial goals.",
            'role_models': f"Your role models include: {', '.join(data['role_models'][:4])}, and more.",
            'inspiration': f"You're inspired by {', '.join(data['role_models'][:3])}, and tech movies like Iron Man.",
            'elon': "Elon Musk is one of your biggest inspirations. You're motivated by tech industrialists and their achievements.",
            'steve_jobs': "Steve Jobs is one of your role models. You're inspired by how he founded Apple.",
            
            # Interests
            'interests': f"You love {', '.join(data['favorite_subjects'])}. You're brilliant, quick, and love coding.",
            'physics': "You love quantum physics and astrophysics. You're inspired by scientists like Brian Greene, Einstein, and Stephen Hawking.",
            'coding': "You love coding! When motivated, you'll go to the ends of the earth to finish the job.",
            
            # Strengths
            'strengths': f"You are {', '.join(data['strengths'])}.",
            'personality': "You're brilliant, quick, and motivated. You love science, technology, and family.",
        }
        
        return facts
    
    def _build_keyword_map(self) -> Dict[str, List[str]]:
        """Build keyword to fact mapping for fast lookup"""
        keyword_map = {
            'name': ['name', 'called', 'who are you', 'introduce'],
            'birthday': ['birthday', 'birth', 'born', 'age', 'old'],
            'family': ['family', 'parents', 'relatives'],
            'father': ['father', 'dad', 'papa'],
            'mother': ['mother', 'mom', 'mama'],
            'brother': ['brother', 'sibling'],
            'friends': ['friends', 'friendship'],
            'best_friend': ['best friend', 'close friend', 'closest'],
            'job': ['job', 'work', 'working', 'company'],
            'company': ['company', 'employer', 'workplace', 'speakup'],
            'salary': ['salary', 'earn', 'income', 'pay', 'stipend'],
            'college': ['college', 'university', 'study', 'studying'],
            'education': ['education', 'degree', 'semester'],
            'school': ['school', 'schooling'],
            'scores': ['score', 'marks', 'percentage', 'cgpa', 'grade'],
            'workout': ['workout', 'exercise', 'fitness', 'gym'],
            'fitness': ['fitness', 'training', 'physical'],
            'goals': ['goal', 'dream', 'ambition', 'future', 'plan'],
            'dream': ['dream', 'aspiration'],
            'mercedes': ['mercedes', 'car', 'vehicle'],
            'role_models': ['role model', 'inspiration', 'inspire', 'look up to'],
            'elon': ['elon', 'musk'],
            'steve_jobs': ['steve', 'jobs', 'apple'],
            'interests': ['interest', 'hobby', 'like', 'love', 'enjoy'],
            'physics': ['physics', 'quantum', 'astrophysics', 'science'],
            'coding': ['coding', 'programming', 'code', 'develop'],
            'heartbreak': ['heartbreak', 'broken heart', 'relationship', 'ex'],
            'love': ['love', 'girlfriend', 'dating', 'namratha'],
            'relationship': ['relationship', 'single', 'bachelor', 'marriage'],
            'mentor': ['mentor', 'guide', 'teacher', 'anand'],
            'internships': ['internship', 'intern', 'experience'],
            'offers': ['offer', 'placement', 'cognizant', 'infosys'],
            'branch_change': ['branch', 'change', 'electrical', 'information science'],
            'strengths': ['strength', 'good at', 'talent', 'skill'],
            'personality': ['personality', 'character', 'trait'],
        }
        
        return keyword_map
    
    def answer_personal_question(self, query: str) -> Optional[str]:
        """
        Answer personal questions using fast local processing
        Returns None if not a personal question
        """
        query_lower = query.lower()
        
        # Quick pattern matching for common questions
        if any(word in query_lower for word in ['who are you', 'your name', 'introduce yourself']):
            return self.quick_facts.get('full_name')
        
        # Find best matching fact using fuzzy matching
        best_match = None
        best_score = 0
        
        for fact_key, keywords in self.keyword_map.items():
            for keyword in keywords:
                score = fuzz.partial_ratio(keyword.lower(), query_lower)
                if score > best_score:
                    best_score = score
                    best_match = fact_key
        
        # If we have a strong match (>60%), return the fact
        if best_score > 60 and best_match in self.quick_facts:
            return self.quick_facts[best_match]
        
        # Fallback: search in raw text for specific names or terms
        if best_score > 50:
            return self._search_raw_text(query)
        
        return None
    
    def _search_raw_text(self, query: str) -> Optional[str]:
        """Search raw text for specific information"""
        raw_text = self.personal_data.get('raw_text', '')
        query_lower = query.lower()
        
        # Extract key terms from query
        key_terms = [word for word in query_lower.split() if len(word) > 3]
        
        if not key_terms:
            return None
        
        # Find sentences containing key terms
        sentences = raw_text.split('.')
        relevant_sentences = []
        
        for sentence in sentences:
            sentence_lower = sentence.lower()
            matches = sum(1 for term in key_terms if term in sentence_lower)
            if matches >= len(key_terms) * 0.5:  # At least 50% of terms match
                relevant_sentences.append(sentence.strip())
        
        if relevant_sentences:
            return ' '.join(relevant_sentences[:2]) + '.'  # Return top 2 sentences
        
        return None
    
    def is_personal_question(self, query: str) -> bool:
        """Check if query is about personal information"""
        personal_indicators = [
            'your', 'you', 'family', 'friend', 'work', 'job', 'study',
            'name', 'age', 'born', 'birthday', 'goal', 'dream',
            'father', 'mother', 'brother', 'college', 'company',
        ]
        
        query_lower = query.lower()
        return any(indicator in query_lower for indicator in personal_indicators)
    
    def get_context_for_wit(self) -> Dict[str, any]:
        """Get personal context for wit generation"""
        return {
            'name': self.personal_data['name'],
            'company': self.personal_data['current_company'],
            'workout_duration': '2.5 hours',
            'dream_car': 'Mercedes',
            'role_models': self.personal_data['role_models'][:3],
            'goals': self.personal_data['goals'][:2],
        }


# Global instance
local_personal_info = LocalPersonalInfoModel()


# Helper function
def answer_personal(query: str) -> Optional[str]:
    """Quick helper to answer personal questions"""
    return local_personal_info.answer_personal_question(query)

