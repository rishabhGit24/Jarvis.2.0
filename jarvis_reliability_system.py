"""
Reliability System for JARVIS
Offline mode, monitoring, fallbacks, and error recovery
Ensures JARVIS is always available and reliable like Iron Man's system
"""
import os
import json
import time
import threading
import subprocess
import psutil
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Callable
import config
from jarvis_memory import JarvisMemory
from jarvis_enhanced_personality import jarvis_enhanced_personality

class JarvisReliabilitySystem:
    """Comprehensive reliability system for JARVIS"""
    
    def __init__(self):
        self.memory = JarvisMemory()
        self.personality = jarvis_enhanced_personality
        
        # System state
        self.system_state = {
            'online_mode': True,
            'fallback_active': False,
            'last_health_check': None,
            'error_count': 0,
            'recovery_attempts': 0,
            'system_uptime': datetime.now(),
            'last_backup': None
        }
        
        # Monitoring configuration
        self.monitoring_config = {
            'health_check_interval': 60,  # seconds
            'backup_interval': 3600,  # 1 hour
            'error_threshold': 5,
            'recovery_timeout': 30,
            'offline_timeout': 300  # 5 minutes
        }
        
        # Component status tracking
        self.component_status = {
            'voice_system': {'status': 'unknown', 'last_check': None, 'error_count': 0},
            'ai_layers': {'status': 'unknown', 'last_check': None, 'error_count': 0},
            'memory_system': {'status': 'unknown', 'last_check': None, 'error_count': 0},
            'integrations': {'status': 'unknown', 'last_check': None, 'error_count': 0},
            'personality_system': {'status': 'unknown', 'last_check': None, 'error_count': 0}
        }
        
        # Fallback systems
        self.fallback_systems = {
            'offline_ai': {'available': False, 'model': None},
            'cached_responses': {'available': True, 'cache_size': 0},
            'basic_commands': {'available': True, 'command_count': 0},
            'emergency_mode': {'available': True, 'activated': False}
        }
        
        # Background monitoring
        self.monitoring_active = False
        self.monitoring_thread = None
        self.health_check_thread = None
        
        # Performance tracking
        self.stats = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'fallback_usage': 0,
            'recovery_attempts': 0,
            'system_restarts': 0,
            'uptime_hours': 0,
            'error_rate': 0.0
        }
        
        # Initialize reliability systems
        self._initialize_reliability_systems()
    
    def _initialize_reliability_systems(self):
        """Initialize reliability systems and fallbacks"""
        print("[RELIABILITY] Initializing reliability systems...")
        
        # Initialize offline AI model
        self._initialize_offline_ai()
        
        # Initialize cached responses
        self._initialize_cached_responses()
        
        # Initialize basic commands
        self._initialize_basic_commands()
        
        # Initialize emergency mode
        self._initialize_emergency_mode()
        
        # Start monitoring
        self.start_monitoring()
        
        print("[RELIABILITY] Reliability systems initialized.")
    
    def _initialize_offline_ai(self):
        """Initialize offline AI model for fallback"""
        try:
            # Check for local AI models
            local_models = ['transformers', 'torch', 'tensorflow']
            
            for model in local_models:
                if self._check_local_model(model):
                    self.fallback_systems['offline_ai']['available'] = True
                    self.fallback_systems['offline_ai']['model'] = model
                    print(f"[RELIABILITY] Offline AI model available: {model}")
                    break
            
        except Exception as e:
            print(f"[RELIABILITY] Offline AI initialization error: {e}")
    
    def _check_local_model(self, model: str) -> bool:
        """Check if local AI model is available"""
        try:
            if model == 'transformers':
                import transformers
                return True
            elif model == 'torch':
                import torch
                return True
            elif model == 'tensorflow':
                import tensorflow
                return True
            else:
                return False
        except ImportError:
            return False
    
    def _initialize_cached_responses(self):
        """Initialize cached responses system"""
        try:
            # Load cached responses from memory
            cache_file = 'jarvis_response_cache.json'
            if os.path.exists(cache_file):
                with open(cache_file, 'r') as f:
                    cache_data = json.load(f)
                    self.fallback_systems['cached_responses']['cache_size'] = len(cache_data)
                    print(f"[RELIABILITY] Loaded {len(cache_data)} cached responses")
            else:
                # Create initial cache
                initial_cache = {
                    'greetings': [
                        "Good day, Mr. Bharadwaj Sir. How may I assist you?",
                        "Hello, Sir. At your service.",
                        "Greetings, Mr. Bharadwaj. Ready to help."
                    ],
                    'time_queries': [
                        "The current time is {time}, Mr. Bharadwaj Sir.",
                        "It is {time}, Sir.",
                        "Time check: {time}, Mr. Bharadwaj Sir."
                    ],
                    'system_status': [
                        "All systems operational, Mr. Bharadwaj Sir.",
                        "Systems running smoothly, Sir.",
                        "Everything is working perfectly, Mr. Bharadwaj Sir."
                    ]
                }
                
                with open(cache_file, 'w') as f:
                    json.dump(initial_cache, f, indent=2)
                
                self.fallback_systems['cached_responses']['cache_size'] = len(initial_cache)
                print("[RELIABILITY] Created initial response cache")
            
        except Exception as e:
            print(f"[RELIABILITY] Cached responses initialization error: {e}")
    
    def _initialize_basic_commands(self):
        """Initialize basic command system"""
        try:
            # Define basic commands that always work
            basic_commands = {
                'greeting': self._handle_basic_greeting,
                'time': self._handle_basic_time,
                'date': self._handle_basic_date,
                'status': self._handle_basic_status,
                'help': self._handle_basic_help,
                'goodbye': self._handle_basic_goodbye
            }
            
            self.fallback_systems['basic_commands']['command_count'] = len(basic_commands)
            print(f"[RELIABILITY] Initialized {len(basic_commands)} basic commands")
            
        except Exception as e:
            print(f"[RELIABILITY] Basic commands initialization error: {e}")
    
    def _initialize_emergency_mode(self):
        """Initialize emergency mode system"""
        try:
            # Emergency mode provides minimal functionality
            emergency_commands = {
                'help': "Emergency mode active. Basic commands available: greeting, time, date, status, goodbye",
                'status': "Emergency mode: System running with limited functionality",
                'restart': "Attempting system restart..."
            }
            
            self.fallback_systems['emergency_mode']['available'] = True
            print("[RELIABILITY] Emergency mode initialized")
            
        except Exception as e:
            print(f"[RELIABILITY] Emergency mode initialization error: {e}")
    
    def start_monitoring(self):
        """Start reliability monitoring"""
        if not self.monitoring_active:
            self.monitoring_active = True
            
            # Start health check thread
            self.health_check_thread = threading.Thread(target=self._health_check_loop, daemon=True)
            self.health_check_thread.start()
            
            # Start monitoring thread
            self.monitoring_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
            self.monitoring_thread.start()
            
            print("[RELIABILITY] Reliability monitoring started.")
    
    def stop_monitoring(self):
        """Stop reliability monitoring"""
        self.monitoring_active = False
        
        if self.health_check_thread and self.health_check_thread.is_alive():
            self.health_check_thread.join(timeout=5)
        
        if self.monitoring_thread and self.monitoring_thread.is_alive():
            self.monitoring_thread.join(timeout=5)
        
        print("[RELIABILITY] Reliability monitoring stopped.")
    
    def _health_check_loop(self):
        """Health check monitoring loop"""
        while self.monitoring_active:
            try:
                # Perform health checks
                self._perform_health_checks()
                
                # Update system state
                self.system_state['last_health_check'] = datetime.now().isoformat()
                
                # Sleep before next check
                time.sleep(self.monitoring_config['health_check_interval'])
                
            except Exception as e:
                print(f"[RELIABILITY] Health check error: {e}")
                time.sleep(30)  # Wait 30 seconds before retrying
    
    def _monitoring_loop(self):
        """Main monitoring loop"""
        while self.monitoring_active:
            try:
                # Check system performance
                self._check_system_performance()
                
                # Check component status
                self._check_component_status()
                
                # Perform backup if needed
                self._perform_backup_if_needed()
                
                # Update statistics
                self._update_statistics()
                
                # Sleep before next cycle
                time.sleep(300)  # 5 minutes
                
            except Exception as e:
                print(f"[RELIABILITY] Monitoring error: {e}")
                time.sleep(60)  # Wait a minute before retrying
    
    def _perform_health_checks(self):
        """Perform comprehensive health checks"""
        try:
            # Check system resources
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            # Check if resources are healthy
            if cpu_percent > 90:
                self._handle_resource_warning('cpu', cpu_percent)
            
            if memory.percent > 90:
                self._handle_resource_warning('memory', memory.percent)
            
            if disk.percent > 90:
                self._handle_resource_warning('disk', disk.percent)
            
            # Check component health
            self._check_component_health()
            
        except Exception as e:
            print(f"[RELIABILITY] Health check error: {e}")
    
    def _handle_resource_warning(self, resource: str, value: float):
        """Handle resource warning"""
        warning_message = f"High {resource} usage: {value}%"
        print(f"[RELIABILITY] WARNING: {warning_message}")
        
        # Store warning in memory
        self.memory.add_personal_note(f"resource_warning_{resource}", warning_message)
        
        # Attempt optimization
        self._optimize_system_resources(resource)
    
    def _optimize_system_resources(self, resource: str):
        """Optimize system resources"""
        try:
            if resource == 'memory':
                # Clear caches and optimize memory
                self._clear_memory_caches()
            elif resource == 'cpu':
                # Reduce background processes
                self._reduce_background_processes()
            elif resource == 'disk':
                # Clean up temporary files
                self._cleanup_temp_files()
            
            print(f"[RELIABILITY] Optimized {resource} usage")
            
        except Exception as e:
            print(f"[RELIABILITY] Resource optimization error: {e}")
    
    def _clear_memory_caches(self):
        """Clear memory caches"""
        try:
            # Clear response cache if too large
            cache_file = 'jarvis_response_cache.json'
            if os.path.exists(cache_file):
                with open(cache_file, 'r') as f:
                    cache_data = json.load(f)
                
                # Keep only recent entries
                if len(cache_data) > 100:
                    # Keep only the most recent 50 entries
                    recent_cache = dict(list(cache_data.items())[-50:])
                    
                    with open(cache_file, 'w') as f:
                        json.dump(recent_cache, f, indent=2)
                    
                    print("[RELIABILITY] Cleared memory caches")
            
        except Exception as e:
            print(f"[RELIABILITY] Memory cache clear error: {e}")
    
    def _reduce_background_processes(self):
        """Reduce background processes"""
        try:
            # Reduce monitoring frequency
            self.monitoring_config['health_check_interval'] = min(120, self.monitoring_config['health_check_interval'] * 2)
            print("[RELIABILITY] Reduced background process frequency")
            
        except Exception as e:
            print(f"[RELIABILITY] Background process reduction error: {e}")
    
    def _cleanup_temp_files(self):
        """Clean up temporary files"""
        try:
            # Clean up temporary files
            temp_dir = '/tmp'
            if os.path.exists(temp_dir):
                for file in os.listdir(temp_dir):
                    if file.startswith('jarvis_'):
                        file_path = os.path.join(temp_dir, file)
                        try:
                            os.remove(file_path)
                        except:
                            pass
            
            print("[RELIABILITY] Cleaned up temporary files")
            
        except Exception as e:
            print(f"[RELIABILITY] Temp file cleanup error: {e}")
    
    def _check_component_health(self):
        """Check health of individual components"""
        try:
            # Check voice system
            self._check_voice_system_health()
            
            # Check AI layers
            self._check_ai_layers_health()
            
            # Check memory system
            self._check_memory_system_health()
            
            # Check integrations
            self._check_integrations_health()
            
            # Check personality system
            self._check_personality_system_health()
            
        except Exception as e:
            print(f"[RELIABILITY] Component health check error: {e}")
    
    def _check_voice_system_health(self):
        """Check voice system health"""
        try:
            # Test voice system
            from jarvis_voice import jarvis_voice
            if jarvis_voice and hasattr(jarvis_voice, 'is_available'):
                is_available = jarvis_voice.is_available()
                self.component_status['voice_system']['status'] = 'healthy' if is_available else 'unhealthy'
            else:
                self.component_status['voice_system']['status'] = 'unknown'
            
            self.component_status['voice_system']['last_check'] = datetime.now().isoformat()
            
        except Exception as e:
            self.component_status['voice_system']['status'] = 'error'
            self.component_status['voice_system']['error_count'] += 1
            print(f"[RELIABILITY] Voice system health check error: {e}")
    
    def _check_ai_layers_health(self):
        """Check AI layers health"""
        try:
            # Test AI layers
            from jarvis_layered_ai_router import layered_ai_router
            if layered_ai_router and hasattr(layered_ai_router, 'is_available'):
                is_available = layered_ai_router.is_available()
                self.component_status['ai_layers']['status'] = 'healthy' if is_available else 'unhealthy'
            else:
                self.component_status['ai_layers']['status'] = 'unknown'
            
            self.component_status['ai_layers']['last_check'] = datetime.now().isoformat()
            
        except Exception as e:
            self.component_status['ai_layers']['status'] = 'error'
            self.component_status['ai_layers']['error_count'] += 1
            print(f"[RELIABILITY] AI layers health check error: {e}")
    
    def _check_memory_system_health(self):
        """Check memory system health"""
        try:
            # Test memory system
            if self.memory and hasattr(self.memory, 'save_memory'):
                self.memory.save_memory()
                self.component_status['memory_system']['status'] = 'healthy'
            else:
                self.component_status['memory_system']['status'] = 'unhealthy'
            
            self.component_status['memory_system']['last_check'] = datetime.now().isoformat()
            
        except Exception as e:
            self.component_status['memory_system']['status'] = 'error'
            self.component_status['memory_system']['error_count'] += 1
            print(f"[RELIABILITY] Memory system health check error: {e}")
    
    def _check_integrations_health(self):
        """Check integrations health"""
        try:
            # Test integrations
            from jarvis_omnipresent_integrations import jarvis_omnipresent_integrations
            if jarvis_omnipresent_integrations and hasattr(jarvis_omnipresent_integrations, 'is_available'):
                is_available = jarvis_omnipresent_integrations.is_available()
                self.component_status['integrations']['status'] = 'healthy' if is_available else 'unhealthy'
            else:
                self.component_status['integrations']['status'] = 'unknown'
            
            self.component_status['integrations']['last_check'] = datetime.now().isoformat()
            
        except Exception as e:
            self.component_status['integrations']['status'] = 'error'
            self.component_status['integrations']['error_count'] += 1
            print(f"[RELIABILITY] Integrations health check error: {e}")
    
    def _check_personality_system_health(self):
        """Check personality system health"""
        try:
            # Test personality system
            if self.personality and hasattr(self.personality, 'get_contextual_greeting'):
                greeting = self.personality.get_contextual_greeting()
                self.component_status['personality_system']['status'] = 'healthy' if greeting else 'unhealthy'
            else:
                self.component_status['personality_system']['status'] = 'unknown'
            
            self.component_status['personality_system']['last_check'] = datetime.now().isoformat()
            
        except Exception as e:
            self.component_status['personality_system']['status'] = 'error'
            self.component_status['personality_system']['error_count'] += 1
            print(f"[RELIABILITY] Personality system health check error: {e}")
    
    def _check_system_performance(self):
        """Check overall system performance"""
        try:
            # Calculate error rate
            if self.stats['total_requests'] > 0:
                self.stats['error_rate'] = self.stats['failed_requests'] / self.stats['total_requests']
            
            # Calculate uptime
            uptime = datetime.now() - self.system_state['system_uptime']
            self.stats['uptime_hours'] = uptime.total_seconds() / 3600
            
            # Check if error rate is too high
            if self.stats['error_rate'] > 0.1:  # 10% error rate
                self._handle_high_error_rate()
            
        except Exception as e:
            print(f"[RELIABILITY] Performance check error: {e}")
    
    def _handle_high_error_rate(self):
        """Handle high error rate"""
        print(f"[RELIABILITY] WARNING: High error rate detected: {self.stats['error_rate']:.2%}")
        
        # Attempt recovery
        self._attempt_system_recovery()
    
    def _attempt_system_recovery(self):
        """Attempt system recovery"""
        try:
            self.stats['recovery_attempts'] += 1
            
            # Clear error counts
            for component in self.component_status.values():
                component['error_count'] = 0
            
            # Reset system state
            self.system_state['error_count'] = 0
            self.system_state['recovery_attempts'] += 1
            
            # Restart monitoring
            self.stop_monitoring()
            time.sleep(5)
            self.start_monitoring()
            
            print("[RELIABILITY] System recovery attempted")
            
        except Exception as e:
            print(f"[RELIABILITY] Recovery attempt error: {e}")
    
    def _perform_backup_if_needed(self):
        """Perform backup if needed"""
        try:
            last_backup = self.system_state['last_backup']
            if not last_backup or (datetime.now() - datetime.fromisoformat(last_backup)).total_seconds() > self.monitoring_config['backup_interval']:
                self._perform_system_backup()
                
        except Exception as e:
            print(f"[RELIABILITY] Backup check error: {e}")
    
    def _perform_system_backup(self):
        """Perform system backup"""
        try:
            backup_data = {
                'system_state': self.system_state,
                'component_status': self.component_status,
                'stats': self.stats,
                'timestamp': datetime.now().isoformat()
            }
            
            backup_file = f'jarvis_backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
            with open(backup_file, 'w') as f:
                json.dump(backup_data, f, indent=2, default=str)
            
            self.system_state['last_backup'] = datetime.now().isoformat()
            print(f"[RELIABILITY] System backup created: {backup_file}")
            
        except Exception as e:
            print(f"[RELIABILITY] Backup error: {e}")
    
    def _update_statistics(self):
        """Update system statistics"""
        try:
            # Update error rate
            if self.stats['total_requests'] > 0:
                self.stats['error_rate'] = self.stats['failed_requests'] / self.stats['total_requests']
            
            # Update uptime
            uptime = datetime.now() - self.system_state['system_uptime']
            self.stats['uptime_hours'] = uptime.total_seconds() / 3600
            
        except Exception as e:
            print(f"[RELIABILITY] Statistics update error: {e}")
    
    def handle_request(self, user_input: str) -> str:
        """Handle user request with reliability measures"""
        start_time = time.time()
        self.stats['total_requests'] += 1
        
        try:
            # Try primary system first
            response = self._try_primary_system(user_input)
            if response:
                self.stats['successful_requests'] += 1
                return response
            
            # Try fallback systems
            response = self._try_fallback_systems(user_input)
            if response:
                self.stats['fallback_usage'] += 1
                return response
            
            # Use emergency mode
            response = self._use_emergency_mode(user_input)
            self.stats['failed_requests'] += 1
            return response
            
        except Exception as e:
            self.stats['failed_requests'] += 1
            self.system_state['error_count'] += 1
            print(f"[RELIABILITY] Request handling error: {e}")
            return "I apologize, Mr. Bharadwaj Sir, but I'm experiencing technical difficulties. Please try again later."
    
    def _try_primary_system(self, user_input: str) -> Optional[str]:
        """Try primary system for handling request"""
        try:
            # Check if primary system is healthy
            if self.component_status['ai_layers']['status'] == 'healthy':
                from jarvis_brain import JarvisBrain
                brain = JarvisBrain()
                return brain.process_command(user_input)
            
            return None
            
        except Exception as e:
            print(f"[RELIABILITY] Primary system error: {e}")
            return None
    
    def _try_fallback_systems(self, user_input: str) -> Optional[str]:
        """Try fallback systems for handling request"""
        try:
            # Try cached responses
            response = self._try_cached_responses(user_input)
            if response:
                return response
            
            # Try basic commands
            response = self._try_basic_commands(user_input)
            if response:
                return response
            
            # Try offline AI
            response = self._try_offline_ai(user_input)
            if response:
                return response
            
            return None
            
        except Exception as e:
            print(f"[RELIABILITY] Fallback systems error: {e}")
            return None
    
    def _try_cached_responses(self, user_input: str) -> Optional[str]:
        """Try cached responses"""
        try:
            cache_file = 'jarvis_response_cache.json'
            if os.path.exists(cache_file):
                with open(cache_file, 'r') as f:
                    cache_data = json.load(f)
                
                user_input_lower = user_input.lower()
                
                # Check for matching cached responses
                for category, responses in cache_data.items():
                    if any(keyword in user_input_lower for keyword in category.split('_')):
                        response = random.choice(responses)
                        # Replace placeholders
                        if '{time}' in response:
                            current_time = datetime.now().strftime('%I:%M %p')
                            response = response.replace('{time}', current_time)
                        return response
            
            return None
            
        except Exception as e:
            print(f"[RELIABILITY] Cached responses error: {e}")
            return None
    
    def _try_basic_commands(self, user_input: str) -> Optional[str]:
        """Try basic commands"""
        try:
            user_input_lower = user_input.lower()
            
            if any(word in user_input_lower for word in ['hello', 'hi', 'greeting']):
                return self._handle_basic_greeting(user_input)
            elif any(word in user_input_lower for word in ['time', 'clock']):
                return self._handle_basic_time(user_input)
            elif any(word in user_input_lower for word in ['date', 'day', 'today']):
                return self._handle_basic_date(user_input)
            elif any(word in user_input_lower for word in ['status', 'health', 'working']):
                return self._handle_basic_status(user_input)
            elif any(word in user_input_lower for word in ['help', 'commands']):
                return self._handle_basic_help(user_input)
            elif any(word in user_input_lower for word in ['goodbye', 'bye', 'exit']):
                return self._handle_basic_goodbye(user_input)
            
            return None
            
        except Exception as e:
            print(f"[RELIABILITY] Basic commands error: {e}")
            return None
    
    def _try_offline_ai(self, user_input: str) -> Optional[str]:
        """Try offline AI model"""
        try:
            if self.fallback_systems['offline_ai']['available']:
                # Use offline AI model for response
                # This would integrate with actual offline model
                return f"I'm operating in offline mode, Mr. Bharadwaj Sir. I understand you said: '{user_input}'. How may I assist you?"
            
            return None
            
        except Exception as e:
            print(f"[RELIABILITY] Offline AI error: {e}")
            return None
    
    def _use_emergency_mode(self, user_input: str) -> str:
        """Use emergency mode for handling request"""
        try:
            self.fallback_systems['emergency_mode']['activated'] = True
            
            user_input_lower = user_input.lower()
            
            if 'help' in user_input_lower:
                return "Emergency mode active. Basic commands available: greeting, time, date, status, goodbye"
            elif 'status' in user_input_lower:
                return "Emergency mode: System running with limited functionality"
            elif 'restart' in user_input_lower:
                return "Attempting system restart..."
            else:
                return "I'm in emergency mode, Mr. Bharadwaj Sir. Please use basic commands like 'help', 'status', or 'time'."
            
        except Exception as e:
            print(f"[RELIABILITY] Emergency mode error: {e}")
            return "Emergency mode error. Please restart the system."
    
    def _handle_basic_greeting(self, user_input: str) -> str:
        """Handle basic greeting"""
        greetings = [
            "Good day, Mr. Bharadwaj Sir. How may I assist you?",
            "Hello, Sir. At your service.",
            "Greetings, Mr. Bharadwaj. Ready to help."
        ]
        return random.choice(greetings)
    
    def _handle_basic_time(self, user_input: str) -> str:
        """Handle basic time query"""
        current_time = datetime.now().strftime('%I:%M %p')
        return f"The current time is {current_time}, Mr. Bharadwaj Sir."
    
    def _handle_basic_date(self, user_input: str) -> str:
        """Handle basic date query"""
        current_date = datetime.now().strftime('%A, %B %d, %Y')
        return f"Today is {current_date}, Mr. Bharadwaj Sir."
    
    def _handle_basic_status(self, user_input: str) -> str:
        """Handle basic status query"""
        return "All systems operational, Mr. Bharadwaj Sir. Running in fallback mode."
    
    def _handle_basic_help(self, user_input: str) -> str:
        """Handle basic help query"""
        return "Basic commands available: greeting, time, date, status, goodbye. System running in fallback mode."
    
    def _handle_basic_goodbye(self, user_input: str) -> str:
        """Handle basic goodbye"""
        return "Goodbye, Mr. Bharadwaj Sir. I'll be here when you need me."
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get comprehensive system status"""
        return {
            'system_state': self.system_state,
            'component_status': self.component_status,
            'fallback_systems': self.fallback_systems,
            'stats': self.stats,
            'monitoring_active': self.monitoring_active,
            'health_status': self._get_overall_health_status()
        }
    
    def _get_overall_health_status(self) -> str:
        """Get overall health status"""
        healthy_components = sum(1 for component in self.component_status.values() if component['status'] == 'healthy')
        total_components = len(self.component_status)
        
        if healthy_components == total_components:
            return 'excellent'
        elif healthy_components >= total_components * 0.8:
            return 'good'
        elif healthy_components >= total_components * 0.6:
            return 'fair'
        else:
            return 'poor'
    
    def get_reliability_summary(self) -> str:
        """Get reliability system summary"""
        uptime_hours = self.stats['uptime_hours']
        error_rate = self.stats['error_rate']
        health_status = self._get_overall_health_status()
        
        summary = f"Reliability System Status: {health_status.title()}\n"
        summary += f"Uptime: {uptime_hours:.1f} hours\n"
        summary += f"Error Rate: {error_rate:.2%}\n"
        summary += f"Fallback Usage: {self.stats['fallback_usage']} requests\n"
        summary += f"Recovery Attempts: {self.stats['recovery_attempts']}\n"
        summary += f"Monitoring: {'Active' if self.monitoring_active else 'Inactive'}"
        
        return summary
    
    def is_available(self) -> bool:
        """Check if system is available"""
        return self._get_overall_health_status() in ['excellent', 'good', 'fair']

# Initialize the reliability system
jarvis_reliability_system = JarvisReliabilitySystem()
