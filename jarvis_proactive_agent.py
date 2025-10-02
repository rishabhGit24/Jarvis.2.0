"""
JARVIS Proactive Agent - Phase 2
Predictive and anticipatory AI that monitors context and proactively assists
Implements ML-based pattern learning for user need prediction
"""

import threading
import time
import schedule
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Callable
import config

# Import for ML predictions
try:
    from sklearn.ensemble import RandomForestClassifier
    import numpy as np
    ML_AVAILABLE = True
except Exception:
    ML_AVAILABLE = False
    print("⚠️  scikit-learn not available. ML predictions disabled.")

# News API for tech updates
try:
    import requests
    NEWS_API_AVAILABLE = True
except Exception:
    NEWS_API_AVAILABLE = False

# Import memory and personal bio
try:
    from jarvis_memory import JarvisMemory
    MEMORY_AVAILABLE = True
except Exception:
    MEMORY_AVAILABLE = False
    JarvisMemory = None

try:
    from jarvis_personal_bio import personal_bio_analyzer
    BIO_AVAILABLE = True
except Exception:
    BIO_AVAILABLE = False
    personal_bio_analyzer = None


class ProactiveAgent:
    """
    Proactive AI agent that anticipates user needs and provides suggestions
    Monitors time, system status, user patterns, and external context
    """
    
    def __init__(self, voice_callback: Optional[Callable] = None):
        self.voice_callback = voice_callback  # Function to speak proactively
        self.memory = JarvisMemory() if MEMORY_AVAILABLE else None
        self.is_running = False
        self.scheduler_thread = None
        
        # User preferences from config
        self.workout_time = getattr(config, 'WORKOUT_REMINDER_TIME', '18:00')
        self.proactive_interval = getattr(config, 'PROACTIVE_CHECK_INTERVAL', 30)
        self.tech_news_interval = getattr(config, 'TECH_NEWS_INTERVAL', 60)
        
        # Proactive suggestions history
        self.suggestion_history = []
        self.last_suggestion_time = None
        self.suggestions_file = 'jarvis_proactive_history.json'
        self._load_history()
        
        # ML model for prediction (if available)
        self.ml_model = None
        self.user_patterns = {
            'hourly_activities': {},
            'frequent_queries': {},
            'interests': []
        }
        
        if ML_AVAILABLE and config.ML_PREDICTION_ENABLED:
            self._initialize_ml_model()
        
        # Monitoring flags
        self.last_workout_reminder = None
        self.last_tech_news = None
        self.last_system_check = None
    
    def start(self):
        """Start the proactive agent in background"""
        if self.is_running:
            print("Proactive agent already running")
            return
        
        self.is_running = True
        
        # Schedule proactive checks
        self._setup_schedules()
        
        # Start scheduler thread
        self.scheduler_thread = threading.Thread(target=self._run_scheduler, daemon=True)
        self.scheduler_thread.start()
        
        print(f"✅ Proactive agent started (check interval: {self.proactive_interval} min)")
    
    def stop(self):
        """Stop the proactive agent"""
        self.is_running = False
        if self.scheduler_thread:
            self.scheduler_thread.join(timeout=2)
        print("Proactive agent stopped")
    
    def _setup_schedules(self):
        """Setup scheduled tasks"""
        # Workout reminder
        schedule.every().day.at(self.workout_time).do(self._suggest_workout)
        
        # Tech news updates
        schedule.every(self.tech_news_interval).minutes.do(self._check_tech_news)
        
        # General proactive checks
        schedule.every(self.proactive_interval).minutes.do(self._proactive_check)
        
        # System health check (every hour)
        schedule.every().hour.do(self._check_system_health)
        
        # Pattern learning (every 6 hours)
        schedule.every(6).hours.do(self._learn_patterns)
    
    def _run_scheduler(self):
        """Run the scheduler loop"""
        while self.is_running:
            schedule.run_pending()
            time.sleep(1)
    
    def _suggest_workout(self):
        """Suggest workout if user hasn't done it today"""
        try:
            current_time = datetime.now()
            
            # Check if already reminded today
            if self.last_workout_reminder:
                if self.last_workout_reminder.date() == current_time.date():
                    return  # Already reminded today
            
            # Check memory for workout activity
            if self.memory:
                history = self._get_today_activities()
                if any('workout' in str(activity).lower() for activity in history):
                    return  # User already did workout
            
            # Generate proactive workout suggestion
            suggestions = [
                f"Mr. Bharadwaj Sir, it's {self.workout_time} - your dedicated workout time. Shall I queue your 2.5-hour fitness playlist? Remember, discipline today means success tomorrow.",
                f"Sir, workout time has arrived. As Elon Musk says, 'Work like hell.' Let's start with your fitness routine.",
                f"Good evening, Sir. Time for your 2.5-hour training session. Those Mercedes cars won't buy themselves! Shall we begin?",
                f"Mr. Bharadwaj, your fitness routine awaits. Peak physical condition = peak mental performance. Ready when you are, Sir."
            ]
            
            message = random.choice(suggestions) if NEWS_API_AVAILABLE else suggestions[0]
            self._speak_proactively(message)
            self._log_suggestion('workout_reminder', message)
            
            self.last_workout_reminder = current_time
            
        except Exception as e:
            print(f"Workout suggestion error: {e}")
    
    def _check_tech_news(self):
        """Check for relevant tech news and provide updates"""
        try:
            current_time = datetime.now()
            
            # Rate limiting: don't check too frequently
            if self.last_tech_news:
                time_diff = (current_time - self.last_tech_news).total_seconds() / 60
                if time_diff < self.tech_news_interval:
                    return
            
            # Get tech news (requires NEWS_API_KEY in config)
            if not hasattr(config, 'NEWS_API_KEY') or not config.NEWS_API_KEY:
                return
            
            news_items = self._fetch_tech_news()
            
            if news_items:
                # Pick most relevant news
                relevant_news = self._filter_relevant_news(news_items)
                
                if relevant_news:
                    title = relevant_news[0]['title']
                    source = relevant_news[0]['source']
                    
                    message = f"Quick update, Mr. Bharadwaj Sir: {title} - via {source}. Thought you'd find this relevant to your interests in emerging technology."
                    
                    self._speak_proactively(message)
                    self._log_suggestion('tech_news', message)
            
            self.last_tech_news = current_time
            
        except Exception as e:
            print(f"Tech news check error: {e}")
    
    def _fetch_tech_news(self) -> List[Dict]:
        """Fetch tech news from News API"""
        try:
            if not NEWS_API_AVAILABLE:
                return []
            
            url = "https://newsapi.org/v2/top-headlines"
            params = {
                'apiKey': config.NEWS_API_KEY,
                'q': 'AI OR "artificial intelligence" OR quantum OR "Elon Musk" OR Tesla OR SpaceX OR technology',
                'language': 'en',
                'pageSize': 5,
                'sortBy': 'publishedAt'
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                articles = data.get('articles', [])
                
                return [
                    {
                        'title': article['title'],
                        'source': article['source']['name'],
                        'url': article['url'],
                        'published': article['publishedAt']
                    }
                    for article in articles
                ]
            
            return []
            
        except Exception as e:
            print(f"News API error: {e}")
            return []
    
    def _filter_relevant_news(self, news_items: List[Dict]) -> List[Dict]:
        """Filter news based on user interests"""
        if not BIO_AVAILABLE or not personal_bio_analyzer:
            return news_items
        
        try:
            # Get user interests from bio
            interests = personal_bio_analyzer.analysis_results.get('interests', {})
            
            # Keywords from interests
            interest_keywords = ['ai', 'quantum', 'technology', 'elon musk', 'tesla', 'spacex', 
                                'coding', 'software', 'physics', 'mercedes']
            
            # Score each news item
            scored_news = []
            for item in news_items:
                title_lower = item['title'].lower()
                score = sum(1 for keyword in interest_keywords if keyword in title_lower)
                scored_news.append((score, item))
            
            # Sort by relevance
            scored_news.sort(key=lambda x: x[0], reverse=True)
            
            # Return top relevant items
            return [item for score, item in scored_news if score > 0]
            
        except Exception:
            return news_items
    
    def _proactive_check(self):
        """General proactive check for user assistance opportunities"""
        try:
            current_hour = datetime.now().hour
            
            # Learn from patterns
            if self.memory:
                self._analyze_current_context()
            
            # Time-based proactive suggestions
            if current_hour < 6:
                # Very late night - suggest rest
                if random.random() < 0.3:  # 30% chance to avoid annoyance
                    message = "Mr. Bharadwaj Sir, it's rather late. Even Jarvis recommends sleep for optimal performance. Shall I set a morning alarm?"
                    self._speak_proactively(message)
                    self._log_suggestion('late_night', message)
            
            elif 12 <= current_hour < 14:
                # Lunch time
                if random.random() < 0.2:
                    message = "Sir, it's lunch hour. A proper break enhances productivity. Shall I pause notifications?"
                    self._speak_proactively(message)
                    self._log_suggestion('lunch_break', message)
            
        except Exception as e:
            print(f"Proactive check error: {e}")
    
    def _check_system_health(self):
        """Check system health and provide alerts"""
        try:
            import psutil
            
            # Check CPU
            cpu_percent = psutil.cpu_percent(interval=1)
            if cpu_percent > 85:
                message = f"Mr. Bharadwaj Sir, CPU usage is at {cpu_percent}%. Shall I identify resource-intensive processes?"
                self._speak_proactively(message)
                self._log_suggestion('high_cpu', message)
            
            # Check memory
            memory = psutil.virtual_memory()
            if memory.percent > 85:
                message = f"Sir, memory usage is at {memory.percent}%. I recommend closing unused applications."
                self._speak_proactively(message)
                self._log_suggestion('high_memory', message)
            
            # Check battery (if available)
            try:
                battery = psutil.sensors_battery()
                if battery and not battery.power_plugged and battery.percent < 20:
                    message = f"Mr. Bharadwaj, battery at {battery.percent}%. I suggest plugging in the charger, Sir."
                    self._speak_proactively(message)
                    self._log_suggestion('low_battery', message)
            except:
                pass
            
            self.last_system_check = datetime.now()
            
        except Exception as e:
            print(f"System health check error: {e}")
    
    def _analyze_current_context(self):
        """Analyze current context and provide intelligent suggestions"""
        try:
            if not self.memory:
                return
            
            # Get recent activities
            recent_history = self._get_recent_activities()
            
            # Detect patterns
            if len(recent_history) > 5:
                # Check for repeated file searches
                file_searches = [act for act in recent_history if 'file' in str(act).lower()]
                if len(file_searches) > 3:
                    message = "Sir, I notice multiple file searches. Would you like me to reorganize your workspace or create shortcuts?"
                    self._speak_proactively(message)
                    self._log_suggestion('file_organization', message)
                
                # Check for weather queries
                weather_queries = [act for act in recent_history if 'weather' in str(act).lower()]
                if len(weather_queries) > 2:
                    message = "Mr. Bharadwaj, shall I provide daily weather briefings automatically?"
                    self._speak_proactively(message)
                    self._log_suggestion('weather_automation', message)
            
        except Exception as e:
            print(f"Context analysis error: {e}")
    
    def _learn_patterns(self):
        """Learn user patterns using ML (if available)"""
        try:
            if not ML_AVAILABLE or not self.memory:
                return
            
            # Collect historical data
            history = self._get_all_activities()
            
            # Extract features (hour of day, day of week, query type)
            # Train simple model to predict likely user needs
            
            # Store patterns
            current_hour = datetime.now().hour
            
            for activity in history:
                query = str(activity.get('query', ''))
                
                # Count activities by hour
                if current_hour not in self.user_patterns['hourly_activities']:
                    self.user_patterns['hourly_activities'][current_hour] = []
                self.user_patterns['hourly_activities'][current_hour].append(query)
            
            print("✅ User patterns updated")
            
        except Exception as e:
            print(f"Pattern learning error: {e}")
    
    def _initialize_ml_model(self):
        """Initialize ML model for predictions"""
        try:
            if not ML_AVAILABLE:
                return
            
            # Simple Random Forest classifier for need prediction
            self.ml_model = RandomForestClassifier(n_estimators=10, random_state=42)
            print("✅ ML prediction model initialized")
            
        except Exception as e:
            print(f"ML model init error: {e}")
    
    def predict_user_need(self) -> Optional[str]:
        """Predict what user might need based on patterns"""
        try:
            if not self.ml_model or not self.memory:
                return None
            
            current_hour = datetime.now().hour
            day_of_week = datetime.now().weekday()
            
            # Check historical patterns for this time
            if current_hour in self.user_patterns['hourly_activities']:
                common_activities = self.user_patterns['hourly_activities'][current_hour]
                
                if common_activities:
                    # Find most common query type
                    from collections import Counter
                    counter = Counter([self._categorize_query(q) for q in common_activities])
                    most_common = counter.most_common(1)[0][0]
                    
                    return f"Based on your patterns, you typically {most_common} at this hour. Need assistance, Sir?"
            
            return None
            
        except Exception as e:
            print(f"Prediction error: {e}")
            return None
    
    def _categorize_query(self, query: str) -> str:
        """Categorize query type"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ['file', 'search', 'find']):
            return 'search for files'
        elif any(word in query_lower for word in ['weather', 'temperature']):
            return 'check weather'
        elif any(word in query_lower for word in ['system', 'cpu', 'memory']):
            return 'check system status'
        elif any(word in query_lower for word in ['what', 'who', 'explain']):
            return 'ask knowledge questions'
        else:
            return 'work on various tasks'
    
    def _speak_proactively(self, message: str):
        """Speak proactively (interrupt user politely)"""
        if self.voice_callback:
            try:
                self.voice_callback(message)
            except Exception as e:
                print(f"Proactive speech error: {e}")
        else:
            print(f"[PROACTIVE] {message}")
    
    def _log_suggestion(self, suggestion_type: str, message: str):
        """Log proactive suggestion"""
        log_entry = {
            'type': suggestion_type,
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        
        self.suggestion_history.append(log_entry)
        
        # Keep history limited
        if len(self.suggestion_history) > 100:
            self.suggestion_history = self.suggestion_history[-100:]
        
        # Save to file
        self._save_history()
    
    def _save_history(self):
        """Save suggestion history to file"""
        try:
            with open(self.suggestions_file, 'w') as f:
                json.dump(self.suggestion_history, f, indent=2)
        except Exception as e:
            print(f"History save error: {e}")
    
    def _load_history(self):
        """Load suggestion history from file"""
        try:
            if os.path.exists(self.suggestions_file):
                with open(self.suggestions_file, 'r') as f:
                    self.suggestion_history = json.load(f)
        except Exception as e:
            print(f"History load error: {e}")
            self.suggestion_history = []
    
    def _get_today_activities(self) -> List[Dict]:
        """Get today's activities from memory"""
        if not self.memory:
            return []
        
        try:
            # Get conversation history from today
            today = datetime.now().date()
            return [
                entry for entry in getattr(self.memory, 'conversations', [])
                if 'timestamp' in entry and 
                datetime.fromisoformat(entry['timestamp']).date() == today
            ]
        except Exception:
            return []
    
    def _get_recent_activities(self, hours: int = 2) -> List[Dict]:
        """Get recent activities from memory"""
        if not self.memory:
            return []
        
        try:
            cutoff_time = datetime.now() - timedelta(hours=hours)
            return [
                entry for entry in getattr(self.memory, 'conversations', [])
                if 'timestamp' in entry and 
                datetime.fromisoformat(entry['timestamp']) > cutoff_time
            ]
        except Exception:
            return []
    
    def _get_all_activities(self) -> List[Dict]:
        """Get all activities from memory"""
        if not self.memory:
            return []
        
        try:
            return getattr(self.memory, 'conversations', [])
        except Exception:
            return []
    
    def get_stats(self) -> Dict[str, Any]:
        """Get proactive agent statistics"""
        return {
            'is_running': self.is_running,
            'total_suggestions': len(self.suggestion_history),
            'last_suggestion': self.last_suggestion_time.isoformat() if self.last_suggestion_time else None,
            'workout_reminders': sum(1 for s in self.suggestion_history if s['type'] == 'workout_reminder'),
            'tech_news_updates': sum(1 for s in self.suggestion_history if s['type'] == 'tech_news'),
            'system_alerts': sum(1 for s in self.suggestion_history if s['type'] in ['high_cpu', 'high_memory', 'low_battery']),
            'ml_enabled': ML_AVAILABLE and config.ML_PREDICTION_ENABLED
        }


# Import for random selection
import random

# Global instance (initialized when voice is available)
proactive_agent = None


def initialize_proactive_agent(voice_callback: Callable = None) -> ProactiveAgent:
    """Initialize and start the proactive agent"""
    global proactive_agent
    
    if proactive_agent is None:
        proactive_agent = ProactiveAgent(voice_callback)
        
        if config.PROACTIVE_MODE:
            proactive_agent.start()
    
    return proactive_agent


def shutdown_proactive_agent():
    """Shutdown the proactive agent"""
    global proactive_agent
    
    if proactive_agent:
        proactive_agent.stop()
        proactive_agent = None

