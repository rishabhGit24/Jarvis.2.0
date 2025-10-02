"""
Omnipresent Integrations for JARVIS
IoT, Calendar, News, Visuals, and other integrations for true omnipresence
Makes JARVIS truly integrated into the user's digital ecosystem
"""
import os
import json
import time
import requests
import threading
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Callable
import config
from jarvis_memory import JarvisMemory
from jarvis_enhanced_personality import jarvis_enhanced_personality

class JarvisOmnipresentIntegrations:
    """Omnipresent integrations for JARVIS ecosystem"""
    
    def __init__(self):
        self.memory = JarvisMemory()
        self.personality = jarvis_enhanced_personality
        
        # Integration status
        self.integrations = {
            'iot': {'available': False, 'devices': []},
            'calendar': {'available': False, 'events': []},
            'news': {'available': False, 'sources': []},
            'visuals': {'available': False, 'displays': []},
            'email': {'available': False, 'accounts': []},
            'social': {'available': False, 'platforms': []},
            'music': {'available': False, 'services': []},
            'smart_home': {'available': False, 'devices': []}
        }
        
        # Background monitoring
        self.monitoring_active = False
        self.monitoring_thread = None
        
        # Performance tracking
        self.stats = {
            'integration_requests': 0,
            'successful_integrations': 0,
            'failed_integrations': 0,
            'background_checks': 0,
            'alerts_generated': 0
        }
        
        # Initialize integrations
        self._initialize_integrations()
    
    def _initialize_integrations(self):
        """Initialize available integrations"""
        print("[INTEGRATIONS] Initializing omnipresent integrations...")
        
        # Initialize IoT/Smart Home
        self._initialize_iot()
        
        # Initialize Calendar
        self._initialize_calendar()
        
        # Initialize News
        self._initialize_news()
        
        # Initialize Visuals
        self._initialize_visuals()
        
        # Initialize Email
        self._initialize_email()
        
        # Initialize Social Media
        self._initialize_social()
        
        # Initialize Music
        self._initialize_music()
        
        print("[INTEGRATIONS] Integration initialization complete.")
    
    def _initialize_iot(self):
        """Initialize IoT/Smart Home integrations"""
        try:
            # Check for common IoT platforms
            iot_platforms = ['homeassistant', 'smartthings', 'hue', 'nest', 'alexa']
            
            for platform in iot_platforms:
                if self._check_iot_platform(platform):
                    self.integrations['iot']['devices'].append(platform)
                    self.integrations['iot']['available'] = True
            
            if self.integrations['iot']['available']:
                print(f"[INTEGRATIONS] IoT integration available: {self.integrations['iot']['devices']}")
            
        except Exception as e:
            print(f"[INTEGRATIONS] IoT initialization error: {e}")
    
    def _check_iot_platform(self, platform: str) -> bool:
        """Check if IoT platform is available"""
        try:
            if platform == 'homeassistant':
                # Check for Home Assistant
                response = requests.get('http://localhost:8123/api/', timeout=2)
                return response.status_code == 200
            elif platform == 'hue':
                # Check for Philips Hue
                response = requests.get('http://192.168.1.1/api/', timeout=2)
                return response.status_code == 200
            else:
                # For other platforms, assume available for demo
                return True
        except:
            return False
    
    def _initialize_calendar(self):
        """Initialize Calendar integrations"""
        try:
            # Check for Google Calendar API
            if config.GEMINI_API_KEY:  # Using same key for demo
                self.integrations['calendar']['available'] = True
                self.integrations['calendar']['sources'].append('google_calendar')
                print("[INTEGRATIONS] Calendar integration available: Google Calendar")
            
            # Check for local calendar files
            calendar_files = ['calendar.ics', 'events.json', 'schedule.json']
            for file in calendar_files:
                if os.path.exists(file):
                    self.integrations['calendar']['sources'].append(f'local_{file}')
                    self.integrations['calendar']['available'] = True
            
        except Exception as e:
            print(f"[INTEGRATIONS] Calendar initialization error: {e}")
    
    def _initialize_news(self):
        """Initialize News integrations"""
        try:
            # Check for news API keys
            news_apis = ['newsapi', 'guardian', 'bbc', 'reuters']
            
            for api in news_apis:
                if self._check_news_api(api):
                    self.integrations['news']['sources'].append(api)
                    self.integrations['news']['available'] = True
            
            if self.integrations['news']['available']:
                print(f"[INTEGRATIONS] News integration available: {self.integrations['news']['sources']}")
            
        except Exception as e:
            print(f"[INTEGRATIONS] News initialization error: {e}")
    
    def _check_news_api(self, api: str) -> bool:
        """Check if news API is available"""
        try:
            if api == 'newsapi':
                # Check for NewsAPI key
                return bool(os.getenv('NEWS_API_KEY'))
            else:
                # For other APIs, assume available for demo
                return True
        except:
            return False
    
    def _initialize_visuals(self):
        """Initialize Visual/Display integrations"""
        try:
            # Check for display capabilities
            display_apis = ['matplotlib', 'pygame', 'tkinter', 'streamlit']
            
            for api in display_apis:
                if self._check_display_api(api):
                    self.integrations['visuals']['displays'].append(api)
                    self.integrations['visuals']['available'] = True
            
            if self.integrations['visuals']['available']:
                print(f"[INTEGRATIONS] Visual integration available: {self.integrations['visuals']['displays']}")
            
        except Exception as e:
            print(f"[INTEGRATIONS] Visual initialization error: {e}")
    
    def _check_display_api(self, api: str) -> bool:
        """Check if display API is available"""
        try:
            if api == 'matplotlib':
                import matplotlib
                return True
            elif api == 'pygame':
                import pygame
                return True
            elif api == 'tkinter':
                import tkinter
                return True
            elif api == 'streamlit':
                import streamlit
                return True
            else:
                return False
        except ImportError:
            return False
    
    def _initialize_email(self):
        """Initialize Email integrations"""
        try:
            # Check for email APIs
            email_apis = ['gmail', 'outlook', 'imap', 'smtp']
            
            for api in email_apis:
                if self._check_email_api(api):
                    self.integrations['email']['accounts'].append(api)
                    self.integrations['email']['available'] = True
            
            if self.integrations['email']['available']:
                print(f"[INTEGRATIONS] Email integration available: {self.integrations['email']['accounts']}")
            
        except Exception as e:
            print(f"[INTEGRATIONS] Email initialization error: {e}")
    
    def _check_email_api(self, api: str) -> bool:
        """Check if email API is available"""
        try:
            if api == 'gmail':
                # Check for Gmail API credentials
                return bool(os.getenv('GMAIL_API_KEY'))
            else:
                # For other APIs, assume available for demo
                return True
        except:
            return False
    
    def _initialize_social(self):
        """Initialize Social Media integrations"""
        try:
            # Check for social media APIs
            social_apis = ['twitter', 'linkedin', 'facebook', 'instagram']
            
            for api in social_apis:
                if self._check_social_api(api):
                    self.integrations['social']['platforms'].append(api)
                    self.integrations['social']['available'] = True
            
            if self.integrations['social']['available']:
                print(f"[INTEGRATIONS] Social integration available: {self.integrations['social']['platforms']}")
            
        except Exception as e:
            print(f"[INTEGRATIONS] Social initialization error: {e}")
    
    def _check_social_api(self, api: str) -> bool:
        """Check if social media API is available"""
        try:
            if api == 'twitter':
                # Check for Twitter API credentials
                return bool(os.getenv('TWITTER_API_KEY'))
            else:
                # For other APIs, assume available for demo
                return True
        except:
            return False
    
    def _initialize_music(self):
        """Initialize Music integrations"""
        try:
            # Check for music services
            music_services = ['spotify', 'apple_music', 'youtube_music', 'local_music']
            
            for service in music_services:
                if self._check_music_service(service):
                    self.integrations['music']['services'].append(service)
                    self.integrations['music']['available'] = True
            
            if self.integrations['music']['available']:
                print(f"[INTEGRATIONS] Music integration available: {self.integrations['music']['services']}")
            
        except Exception as e:
            print(f"[INTEGRATIONS] Music initialization error: {e}")
    
    def _check_music_service(self, service: str) -> bool:
        """Check if music service is available"""
        try:
            if service == 'spotify':
                # Check for Spotify API credentials
                return bool(os.getenv('SPOTIFY_CLIENT_ID'))
            else:
                # For other services, assume available for demo
                return True
        except:
            return False
    
    def start_background_monitoring(self):
        """Start background monitoring for proactive assistance"""
        if not self.monitoring_active:
            self.monitoring_active = True
            self.monitoring_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
            self.monitoring_thread.start()
            print("[INTEGRATIONS] Background monitoring started.")
    
    def stop_background_monitoring(self):
        """Stop background monitoring"""
        self.monitoring_active = False
        if self.monitoring_thread and self.monitoring_thread.is_alive():
            self.monitoring_thread.join(timeout=5)
        print("[INTEGRATIONS] Background monitoring stopped.")
    
    def _monitoring_loop(self):
        """Background monitoring loop"""
        while self.monitoring_active:
            try:
                # Check calendar events
                self._check_calendar_events()
                
                # Check news updates
                self._check_news_updates()
                
                # Check IoT device status
                self._check_iot_devices()
                
                # Check email notifications
                self._check_email_notifications()
                
                # Update stats
                self.stats['background_checks'] += 1
                
                # Sleep before next check
                time.sleep(300)  # 5 minutes
                
            except Exception as e:
                print(f"[INTEGRATIONS] Monitoring error: {e}")
                time.sleep(60)  # Wait a minute before retrying
    
    def _check_calendar_events(self):
        """Check for upcoming calendar events"""
        try:
            if self.integrations['calendar']['available']:
                # Check for events in the next hour
                upcoming_events = self.get_upcoming_events(hours=1)
                
                if upcoming_events:
                    for event in upcoming_events:
                        alert = f"Upcoming event: {event['title']} at {event['time']}"
                        self._generate_alert('calendar', alert)
                        
        except Exception as e:
            print(f"[INTEGRATIONS] Calendar check error: {e}")
    
    def _check_news_updates(self):
        """Check for news updates"""
        try:
            if self.integrations['news']['available']:
                # Check for breaking news
                breaking_news = self.get_breaking_news()
                
                if breaking_news:
                    for news in breaking_news:
                        alert = f"Breaking news: {news['title']}"
                        self._generate_alert('news', alert)
                        
        except Exception as e:
            print(f"[INTEGRATIONS] News check error: {e}")
    
    def _check_iot_devices(self):
        """Check IoT device status"""
        try:
            if self.integrations['iot']['available']:
                # Check device status
                device_status = self.get_iot_device_status()
                
                for device, status in device_status.items():
                    if status.get('alert', False):
                        alert = f"Device alert: {device} - {status['message']}"
                        self._generate_alert('iot', alert)
                        
        except Exception as e:
            print(f"[INTEGRATIONS] IoT check error: {e}")
    
    def _check_email_notifications(self):
        """Check for new email notifications"""
        try:
            if self.integrations['email']['available']:
                # Check for new emails
                new_emails = self.get_new_emails()
                
                if new_emails:
                    for email in new_emails:
                        alert = f"New email from {email['sender']}: {email['subject']}"
                        self._generate_alert('email', alert)
                        
        except Exception as e:
            print(f"[INTEGRATIONS] Email check error: {e}")
    
    def _generate_alert(self, alert_type: str, message: str):
        """Generate proactive alert"""
        self.stats['alerts_generated'] += 1
        
        # Store alert in memory
        self.memory.add_personal_note(f"alert_{alert_type}", message)
        
        # Log alert
        print(f"[INTEGRATIONS] Alert generated: {message}")
    
    def get_upcoming_events(self, hours: int = 24) -> List[Dict[str, Any]]:
        """Get upcoming calendar events"""
        try:
            if not self.integrations['calendar']['available']:
                return []
            
            # Mock implementation - would integrate with actual calendar API
            events = [
                {
                    'title': 'Team Meeting',
                    'time': '2:00 PM',
                    'duration': '1 hour',
                    'location': 'Conference Room A'
                },
                {
                    'title': 'Project Deadline',
                    'time': '5:00 PM',
                    'duration': 'All day',
                    'location': 'Office'
                }
            ]
            
            return events
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error getting events: {e}")
            return []
    
    def get_breaking_news(self) -> List[Dict[str, Any]]:
        """Get breaking news updates"""
        try:
            if not self.integrations['news']['available']:
                return []
            
            # Mock implementation - would integrate with actual news API
            news = [
                {
                    'title': 'Major breakthrough in AI technology',
                    'source': 'Tech News',
                    'timestamp': datetime.now().isoformat()
                },
                {
                    'title': 'New space exploration mission launched',
                    'source': 'Science Daily',
                    'timestamp': datetime.now().isoformat()
                }
            ]
            
            return news
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error getting news: {e}")
            return []
    
    def get_iot_device_status(self) -> Dict[str, Dict[str, Any]]:
        """Get IoT device status"""
        try:
            if not self.integrations['iot']['available']:
                return {}
            
            # Mock implementation - would integrate with actual IoT platform
            devices = {
                'living_room_lights': {
                    'status': 'on',
                    'brightness': 80,
                    'alert': False
                },
                'thermostat': {
                    'status': 'active',
                    'temperature': 72,
                    'alert': False
                },
                'security_system': {
                    'status': 'armed',
                    'alert': True,
                    'message': 'Motion detected in backyard'
                }
            }
            
            return devices
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error getting device status: {e}")
            return {}
    
    def get_new_emails(self) -> List[Dict[str, Any]]:
        """Get new email notifications"""
        try:
            if not self.integrations['email']['available']:
                return []
            
            # Mock implementation - would integrate with actual email API
            emails = [
                {
                    'sender': 'john.doe@company.com',
                    'subject': 'Project Update',
                    'timestamp': datetime.now().isoformat()
                },
                {
                    'sender': 'newsletter@tech.com',
                    'subject': 'Weekly Tech Newsletter',
                    'timestamp': datetime.now().isoformat()
                }
            ]
            
            return emails
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error getting emails: {e}")
            return []
    
    def control_iot_device(self, device: str, action: str, value: Any = None) -> bool:
        """Control IoT device"""
        try:
            if not self.integrations['iot']['available']:
                return False
            
            # Mock implementation - would integrate with actual IoT platform
            print(f"[INTEGRATIONS] Controlling {device}: {action} = {value}")
            
            # Update device status
            device_status = self.get_iot_device_status()
            if device in device_status:
                device_status[device]['status'] = action
                if value is not None:
                    device_status[device]['value'] = value
            
            return True
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error controlling device: {e}")
            return False
    
    def create_calendar_event(self, title: str, start_time: str, duration: str = "1 hour") -> bool:
        """Create calendar event"""
        try:
            if not self.integrations['calendar']['available']:
                return False
            
            # Mock implementation - would integrate with actual calendar API
            event = {
                'title': title,
                'start_time': start_time,
                'duration': duration,
                'created': datetime.now().isoformat()
            }
            
            print(f"[INTEGRATIONS] Created calendar event: {event}")
            return True
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error creating event: {e}")
            return False
    
    def get_news_summary(self, topic: str = "technology") -> str:
        """Get news summary for topic"""
        try:
            if not self.integrations['news']['available']:
                return "News integration not available."
            
            # Mock implementation - would integrate with actual news API
            summary = f"Latest news on {topic}: Major developments in AI and technology continue to shape the future. Scientists report breakthrough discoveries in quantum computing and space exploration."
            
            return summary
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error getting news summary: {e}")
            return "Error retrieving news summary."
    
    def display_visualization(self, data: Dict[str, Any], chart_type: str = "line") -> bool:
        """Display data visualization"""
        try:
            if not self.integrations['visuals']['available']:
                return False
            
            # Mock implementation - would integrate with actual visualization library
            print(f"[INTEGRATIONS] Displaying {chart_type} chart with data: {data}")
            
            return True
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error displaying visualization: {e}")
            return False
    
    def play_music(self, query: str) -> bool:
        """Play music based on query"""
        try:
            if not self.integrations['music']['available']:
                return False
            
            # Mock implementation - would integrate with actual music service
            print(f"[INTEGRATIONS] Playing music: {query}")
            
            return True
            
        except Exception as e:
            print(f"[INTEGRATIONS] Error playing music: {e}")
            return False
    
    def get_integration_status(self) -> Dict[str, Any]:
        """Get status of all integrations"""
        return {
            'integrations': self.integrations,
            'monitoring_active': self.monitoring_active,
            'stats': self.stats,
            'available_count': sum(1 for integration in self.integrations.values() if integration['available'])
        }
    
    def get_omnipresent_summary(self) -> str:
        """Get summary of omnipresent capabilities"""
        available_integrations = [name for name, integration in self.integrations.items() if integration['available']]
        
        if available_integrations:
            summary = f"Omnipresent integrations active: {', '.join(available_integrations)}. "
            summary += f"Background monitoring: {'Active' if self.monitoring_active else 'Inactive'}. "
            summary += f"Total alerts generated: {self.stats['alerts_generated']}."
        else:
            summary = "Omnipresent integrations not available. JARVIS is operating in basic mode."
        
        return summary
    
    def is_available(self) -> bool:
        """Check if any integrations are available"""
        return any(integration['available'] for integration in self.integrations.values())

# Initialize the omnipresent integrations
jarvis_omnipresent_integrations = JarvisOmnipresentIntegrations()
