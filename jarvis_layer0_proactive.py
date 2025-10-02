"""
Layer 0: Proactive Agent for JARVIS
Background monitoring, pattern recognition, and proactive suggestions
Inspired by Iron Man's JARVIS - anticipates needs and provides unsolicited assistance
"""
import threading
import time
import schedule
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Callable
import config
from jarvis_memory import JarvisMemory
from jarvis_personal_bio import personal_bio_analyzer
from jarvis_butler_personality import JarvisButlerPersonality
from jarvis_weather import JarvisWeather
from jarvis_system_control import JarvisSystemControl

class Layer0ProactiveAgent:
    """Proactive agent that monitors patterns and provides unsolicited assistance"""
    
    def __init__(self):
        self.memory = JarvisMemory()
        self.butler_personality = JarvisButlerPersonality()
        self.weather = JarvisWeather()
        self.system_control = JarvisSystemControl()
        
        # Proactive monitoring settings
        self.monitoring_active = True
        self.suggestion_interval = 300  # 5 minutes
        self.pattern_analysis_interval = 1800  # 30 minutes
        
        # User patterns and preferences
        self.user_patterns = {
            'workout_times': [],
            'frequent_queries': {},
            'time_based_activities': {},
            'weather_preferences': {},
            'system_usage_patterns': {}
        }
        
        # Proactive suggestions queue
        self.suggestion_queue = []
        self.max_suggestions = 5
        
        # Background monitoring thread
        self.monitoring_thread = None
        self.running = False
        
        # Callback for delivering suggestions
        self.suggestion_callback = None
        
        # Performance tracking
        self.stats = {
            'suggestions_generated': 0,
            'suggestions_accepted': 0,
            'patterns_learned': 0,
            'monitoring_cycles': 0
        }
        
        # Load existing patterns
        self._load_user_patterns()
        
        # Schedule proactive tasks
        self._schedule_proactive_tasks()
    
    def start_monitoring(self, suggestion_callback: Optional[Callable] = None):
        """Start background monitoring for proactive assistance"""
        self.suggestion_callback = suggestion_callback
        self.running = True
        
        if self.monitoring_thread is None or not self.monitoring_thread.is_alive():
            self.monitoring_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
            self.monitoring_thread.start()
            print("[LAYER 0] Proactive monitoring started, Mr. Bharadwaj Sir.")
    
    def stop_monitoring(self):
        """Stop background monitoring"""
        self.running = False
        if self.monitoring_thread and self.monitoring_thread.is_alive():
            self.monitoring_thread.join(timeout=5)
        print("[LAYER 0] Proactive monitoring stopped, Mr. Bharadwaj Sir.")
    
    def _monitoring_loop(self):
        """Main monitoring loop for proactive assistance"""
        while self.running:
            try:
                # Analyze user patterns
                self._analyze_user_patterns()
                
                # Check for proactive opportunities
                self._check_proactive_opportunities()
                
                # Process suggestion queue
                self._process_suggestion_queue()
                
                # Update monitoring stats
                self.stats['monitoring_cycles'] += 1
                
                # Sleep before next cycle
                time.sleep(self.suggestion_interval)
                
            except Exception as e:
                print(f"[LAYER 0] Monitoring error: {e}")
                time.sleep(60)  # Wait a minute before retrying
    
    def _schedule_proactive_tasks(self):
        """Schedule recurring proactive tasks"""
        # Morning routine check (8 AM)
        schedule.every().day.at("08:00").do(self._morning_routine_check)
        
        # Workout reminder (6 PM - based on user's 2.5 hour daily workout)
        schedule.every().day.at("18:00").do(self._workout_reminder)
        
        # Evening summary (9 PM)
        schedule.every().day.at("21:00").do(self._evening_summary)
        
        # Weather check (every 4 hours)
        schedule.every(4).hours.do(self._weather_alert_check)
        
        # System health check (every 2 hours)
        schedule.every(2).hours.do(self._system_health_check)
        
        # Pattern analysis (every 30 minutes)
        schedule.every(30).minutes.do(self._analyze_user_patterns)
    
    def _morning_routine_check(self):
        """Check morning routine and provide proactive suggestions"""
        current_hour = datetime.now().hour
        
        if 7 <= current_hour <= 9:  # Morning window
            suggestions = []
            
            # Check weather for the day
            try:
                weather_data = self.weather.get_weather_summary()
                if "rain" in weather_data.lower() or "storm" in weather_data.lower():
                    suggestions.append("I notice it's going to rain today, Mr. Bharadwaj Sir. You might want to plan indoor activities or bring an umbrella.")
            except:
                pass
            
            # Check system status
            try:
                cpu_percent = self.system_control.get_cpu_usage()
                if cpu_percent > 80:
                    suggestions.append("Your system is running at high CPU usage, Mr. Bharadwaj Sir. Would you like me to optimize it?")
            except:
                pass
            
            # Check for important dates
            important_dates = self._check_important_dates()
            if important_dates:
                suggestions.extend(important_dates)
            
            # Add suggestions to queue
            for suggestion in suggestions:
                self._add_suggestion("morning_routine", suggestion)
    
    def _workout_reminder(self):
        """Remind about workout time based on user's fitness routine"""
        current_hour = datetime.now().hour
        
        if 17 <= current_hour <= 19:  # Evening workout window
            # Check if user has been active recently
            recent_activity = self._check_recent_activity()
            
            if not recent_activity:
                suggestion = "It's 6 PM, Mr. Bharadwaj Sir. Time for your 2.5-hour workout routine. Shall I prepare your workout playlist or check the gym schedule?"
                self._add_suggestion("workout_reminder", suggestion)
    
    def _evening_summary(self):
        """Provide evening summary and next day preparation"""
        current_hour = datetime.now().hour
        
        if 20 <= current_hour <= 22:  # Evening window
            # Generate daily summary
            daily_summary = self._generate_daily_summary()
            
            # Check tomorrow's weather
            try:
                tomorrow_weather = self.weather.get_weather_forecast()
                if tomorrow_weather and 'forecasts' in tomorrow_weather:
                    tomorrow = tomorrow_weather['forecasts'][0]
                    weather_suggestion = f"Tomorrow's weather: {tomorrow['description']}, High {tomorrow['high_temp']}, Low {tomorrow['low_temp']}. Plan accordingly, Mr. Bharadwaj Sir."
                    self._add_suggestion("evening_summary", weather_suggestion)
            except:
                pass
            
            # Suggest next day preparation
            preparation_suggestion = "Would you like me to prepare a summary of today's accomplishments and plan for tomorrow, Mr. Bharadwaj Sir?"
            self._add_suggestion("evening_summary", preparation_suggestion)
    
    def _weather_alert_check(self):
        """Check for weather alerts and provide proactive warnings"""
        try:
            weather_data = self.weather.get_weather_summary()
            
            # Check for severe weather
            severe_keywords = ['storm', 'thunderstorm', 'heavy rain', 'snow', 'ice', 'fog']
            for keyword in severe_keywords:
                if keyword in weather_data.lower():
                    alert = f"Weather alert: {weather_data}. You might want to adjust your plans, Mr. Bharadwaj Sir."
                    self._add_suggestion("weather_alert", alert)
                    break
            
            # Check for temperature extremes
            if "high" in weather_data.lower() and any(temp in weather_data for temp in ["30", "35", "40"]):
                suggestion = "It's quite hot today, Mr. Bharadwaj Sir. Stay hydrated and consider indoor activities."
                self._add_suggestion("weather_alert", suggestion)
            
        except Exception as e:
            print(f"[LAYER 0] Weather alert check error: {e}")
    
    def _system_health_check(self):
        """Monitor system health and provide proactive maintenance suggestions"""
        try:
            # Check CPU usage
            cpu_percent = self.system_control.get_cpu_usage()
            if cpu_percent > 85:
                suggestion = f"System CPU usage is at {cpu_percent}%, Mr. Bharadwaj Sir. Would you like me to optimize performance?"
                self._add_suggestion("system_health", suggestion)
            
            # Check memory usage
            memory_percent = self.system_control.get_memory_usage()
            if memory_percent > 90:
                suggestion = f"Memory usage is at {memory_percent}%, Mr. Bharadwaj Sir. Consider closing some applications."
                self._add_suggestion("system_health", suggestion)
            
            # Check disk space
            disk_percent = self.system_control.get_disk_usage()
            if disk_percent > 85:
                suggestion = f"Disk space is at {disk_percent}%, Mr. Bharadwaj Sir. Would you like me to help clean up files?"
                self._add_suggestion("system_health", suggestion)
            
        except Exception as e:
            print(f"[LAYER 0] System health check error: {e}")
    
    def _analyze_user_patterns(self):
        """Analyze user behavior patterns for proactive assistance"""
        try:
            # Analyze conversation history
            conversation_history = self.memory.memory_data.get('conversation_history', [])
            
            if conversation_history:
                # Analyze time-based patterns
                time_patterns = {}
                for conversation in conversation_history[-50:]:  # Last 50 conversations
                    timestamp = datetime.fromisoformat(conversation['timestamp'])
                    hour = timestamp.hour
                    time_period = self._get_time_period(hour)
                    
                    if time_period not in time_patterns:
                        time_patterns[time_period] = []
                    time_patterns[time_period].append(conversation['user_input'])
                
                # Update user patterns
                self.user_patterns['time_based_activities'] = time_patterns
                
                # Analyze frequent queries
                query_counts = {}
                for conversation in conversation_history[-100:]:  # Last 100 conversations
                    query = conversation['user_input'].lower()
                    query_counts[query] = query_counts.get(query, 0) + 1
                
                # Update frequent queries
                self.user_patterns['frequent_queries'] = dict(sorted(query_counts.items(), key=lambda x: x[1], reverse=True)[:10])
                
                # Save patterns
                self._save_user_patterns()
                
                self.stats['patterns_learned'] += 1
                
        except Exception as e:
            print(f"[LAYER 0] Pattern analysis error: {e}")
    
    def _check_proactive_opportunities(self):
        """Check for opportunities to provide proactive assistance"""
        try:
            current_time = datetime.now()
            current_hour = current_time.hour
            
            # Check for patterns that suggest proactive assistance
            time_patterns = self.user_patterns.get('time_based_activities', {})
            current_period = self._get_time_period(current_hour)
            
            if current_period in time_patterns:
                # User is active during this time period
                recent_queries = time_patterns[current_period][-5:]  # Last 5 queries
                
                # Look for patterns that suggest proactive assistance
                for query in recent_queries:
                    if any(keyword in query.lower() for keyword in ['weather', 'temperature', 'forecast']):
                        # User frequently asks about weather - provide proactive weather updates
                        if not self._has_recent_suggestion('weather'):
                            weather_suggestion = "I notice you often check the weather, Mr. Bharadwaj Sir. Would you like me to provide regular weather updates?"
                            self._add_suggestion("weather_proactive", weather_suggestion)
                    
                    elif any(keyword in query.lower() for keyword in ['system', 'cpu', 'memory', 'status']):
                        # User frequently checks system status - provide proactive system monitoring
                        if not self._has_recent_suggestion('system'):
                            system_suggestion = "I see you monitor system performance regularly, Mr. Bharadwaj Sir. I can provide proactive system health alerts."
                            self._add_suggestion("system_proactive", system_suggestion)
                    
                    elif any(keyword in query.lower() for keyword in ['file', 'search', 'find', 'locate']):
                        # User frequently searches for files - suggest file organization
                        if not self._has_recent_suggestion('files'):
                            file_suggestion = "I notice you search for files frequently, Mr. Bharadwaj Sir. Would you like me to help organize your files better?"
                            self._add_suggestion("file_organization", file_suggestion)
            
        except Exception as e:
            print(f"[LAYER 0] Proactive opportunity check error: {e}")
    
    def _process_suggestion_queue(self):
        """Process and deliver suggestions from the queue"""
        if not self.suggestion_queue or not self.suggestion_callback:
            return
        
        # Get the next suggestion
        suggestion = self.suggestion_queue.pop(0)
        
        # Deliver the suggestion
        try:
            self.suggestion_callback(suggestion['message'], suggestion['type'])
            self.stats['suggestions_generated'] += 1
        except Exception as e:
            print(f"[LAYER 0] Error delivering suggestion: {e}")
    
    def _add_suggestion(self, suggestion_type: str, message: str):
        """Add a suggestion to the queue"""
        if len(self.suggestion_queue) >= self.max_suggestions:
            return  # Queue is full
        
        suggestion = {
            'type': suggestion_type,
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        
        self.suggestion_queue.append(suggestion)
    
    def _has_recent_suggestion(self, suggestion_type: str) -> bool:
        """Check if a similar suggestion was made recently"""
        recent_time = datetime.now() - timedelta(hours=1)
        
        for suggestion in self.suggestion_queue:
            if suggestion['type'] == suggestion_type:
                suggestion_time = datetime.fromisoformat(suggestion['timestamp'])
                if suggestion_time > recent_time:
                    return True
        
        return False
    
    def _get_time_period(self, hour: int) -> str:
        """Get time period from hour"""
        if 5 <= hour < 12:
            return "morning"
        elif 12 <= hour < 17:
            return "afternoon"
        elif 17 <= hour < 21:
            return "evening"
        else:
            return "night"
    
    def _check_important_dates(self) -> List[str]:
        """Check for important dates and provide reminders"""
        suggestions = []
        today = datetime.now().date()
        
        # Check for birthdays, anniversaries, etc.
        # This would integrate with calendar data in a real implementation
        # For now, we'll use the personal bio information
        
        try:
            personality_profile = personal_bio_analyzer.get_personality_profile()
            if 'basic_info' in personality_profile:
                basic_info = personality_profile['basic_info']
                
                # Check for birthday
                if 'birth_date' in basic_info:
                    birth_date = datetime.strptime(basic_info['birth_date'], '%Y-%m-%d').date()
                    if today.month == birth_date.month and today.day == birth_date.day:
                        age = today.year - birth_date.year
                        suggestions.append(f"Happy Birthday, Mr. Bharadwaj Sir! You're {age} years old today. How would you like to celebrate?")
                
                # Check for work anniversaries
                if 'career' in basic_info and 'current_company' in basic_info['career']:
                    # This would need actual start date data
                    pass
                
        except Exception as e:
            print(f"[LAYER 0] Important dates check error: {e}")
        
        return suggestions
    
    def _check_recent_activity(self) -> bool:
        """Check if user has been active recently"""
        try:
            last_interaction = self.memory.memory_data.get('last_interaction')
            if last_interaction:
                last_time = datetime.fromisoformat(last_interaction)
                time_diff = datetime.now() - last_time
                return time_diff.total_seconds() < 3600  # Active within last hour
        except:
            pass
        
        return False
    
    def _generate_daily_summary(self) -> str:
        """Generate a summary of the day's activities"""
        try:
            conversation_history = self.memory.memory_data.get('conversation_history', [])
            today = datetime.now().date()
            
            # Filter today's conversations
            today_conversations = []
            for conversation in conversation_history:
                timestamp = datetime.fromisoformat(conversation['timestamp'])
                if timestamp.date() == today:
                    today_conversations.append(conversation)
            
            if today_conversations:
                summary = f"Today you had {len(today_conversations)} interactions with me, Mr. Bharadwaj Sir. "
                
                # Analyze common themes
                themes = {}
                for conversation in today_conversations:
                    query = conversation['user_input'].lower()
                    if 'weather' in query:
                        themes['weather'] = themes.get('weather', 0) + 1
                    elif 'system' in query or 'cpu' in query or 'memory' in query:
                        themes['system'] = themes.get('system', 0) + 1
                    elif 'file' in query or 'search' in query:
                        themes['files'] = themes.get('files', 0) + 1
                    elif 'time' in query or 'date' in query:
                        themes['time'] = themes.get('time', 0) + 1
                
                if themes:
                    top_theme = max(themes.items(), key=lambda x: x[1])
                    summary += f"Your main focus today was on {top_theme[0]} ({top_theme[1]} queries)."
                
                return summary
            else:
                return "No interactions recorded today, Mr. Bharadwaj Sir."
                
        except Exception as e:
            print(f"[LAYER 0] Daily summary error: {e}")
            return "Unable to generate daily summary, Mr. Bharadwaj Sir."
    
    def _load_user_patterns(self):
        """Load user patterns from memory"""
        try:
            patterns_file = 'jarvis_user_patterns.json'
            if os.path.exists(patterns_file):
                with open(patterns_file, 'r') as f:
                    self.user_patterns = json.load(f)
        except Exception as e:
            print(f"[LAYER 0] Error loading user patterns: {e}")
    
    def _save_user_patterns(self):
        """Save user patterns to memory"""
        try:
            patterns_file = 'jarvis_user_patterns.json'
            with open(patterns_file, 'w') as f:
                json.dump(self.user_patterns, f, indent=2, default=str)
        except Exception as e:
            print(f"[LAYER 0] Error saving user patterns: {e}")
    
    def get_proactive_suggestion(self, context: str = "") -> str:
        """Get a proactive suggestion based on current context"""
        try:
            current_hour = datetime.now().hour
            time_period = self._get_time_period(current_hour)
            
            # Generate context-aware suggestions
            if time_period == "morning":
                suggestions = [
                    "Good morning, Mr. Bharadwaj Sir. Shall I check your schedule for today?",
                    "Morning, Sir. Would you like me to prepare a weather report for your day?",
                    "Good morning, Mr. Bharadwaj Sir. I can help you plan your day efficiently."
                ]
            elif time_period == "afternoon":
                suggestions = [
                    "Afternoon, Mr. Bharadwaj Sir. How is your day progressing?",
                    "Good afternoon, Sir. Would you like me to check on anything specific?",
                    "Afternoon, Mr. Bharadwaj Sir. I'm here to assist with whatever you need."
                ]
            elif time_period == "evening":
                suggestions = [
                    "Good evening, Mr. Bharadwaj Sir. Time for your workout routine?",
                    "Evening, Sir. Shall I prepare a summary of today's activities?",
                    "Good evening, Mr. Bharadwaj Sir. How can I help you wind down?"
                ]
            else:
                suggestions = [
                    "Working late tonight, Mr. Bharadwaj Sir? How may I assist?",
                    "Evening, Sir. Burning the midnight oil? What can I do for you?",
                    "Late evening, Mr. Bharadwaj Sir. I remain at your service."
                ]
            
            import random
            return random.choice(suggestions)
            
        except Exception as e:
            return "How may I assist you, Mr. Bharadwaj Sir?"
    
    def get_stats(self) -> Dict[str, Any]:
        """Get proactive agent statistics"""
        return {
            'monitoring_active': self.monitoring_active,
            'suggestions_generated': self.stats['suggestions_generated'],
            'suggestions_accepted': self.stats['suggestions_accepted'],
            'patterns_learned': self.stats['patterns_learned'],
            'monitoring_cycles': self.stats['monitoring_cycles'],
            'suggestion_queue_size': len(self.suggestion_queue),
            'user_patterns': len(self.user_patterns)
        }
    
    def is_available(self) -> bool:
        """Check if proactive agent is available"""
        return self.monitoring_active and self.running

# Initialize the proactive agent
layer0_proactive_agent = Layer0ProactiveAgent()
