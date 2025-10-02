"""
JARVIS Holographic Dashboard UI - Phase 4
PyQt5-based futuristic GUI inspired by Tony Stark's holographic displays
Shows system status, AI activity, and provides visual feedback
"""

import sys
from datetime import datetime
from typing import Optional, Dict, Any

try:
    from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                                  QHBoxLayout, QLabel, QFrame, QProgressBar, QTextEdit)
    from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QThread
    from PyQt5.QtGui import QFont, QPalette, QColor, QLinearGradient, QBrush
    PYQT_AVAILABLE = True
except ImportError:
    PYQT_AVAILABLE = False
    # PyQt5 is optional - holographic UI disabled but everything else works fine
    # Create dummy classes to prevent NameError when PyQt5 is not installed
    class QThread:
        pass
    class QApplication:
        pass
    class QMainWindow:
        pass
    def pyqtSignal(*args, **kwargs):
        return None
    Qt = None
    QTimer = None
    QWidget = None
    QVBoxLayout = None
    QHBoxLayout = None
    QLabel = None
    QFrame = None
    QProgressBar = None
    QTextEdit = None
    QFont = None
    QPalette = None
    QColor = None
    QLinearGradient = None
    QBrush = None


class HologramUpdateThread(QThread):
    """Thread for updating hologram data without blocking UI"""
    update_signal = pyqtSignal(dict)
    
    def __init__(self):
        super().__init__()
        self.running = True
    
    def run(self):
        """Update loop"""
        import time
        import psutil
        
        while self.running:
            try:
                # Gather system data
                data = {
                    'cpu_percent': psutil.cpu_percent(interval=1),
                    'memory_percent': psutil.virtual_memory().percent,
                    'disk_percent': psutil.disk_usage('/').percent,
                    'timestamp': datetime.now().strftime('%I:%M:%S %p')
                }
                
                # Try to get battery (if available)
                try:
                    battery = psutil.sensors_battery()
                    if battery:
                        data['battery_percent'] = battery.percent
                        data['battery_plugged'] = battery.power_plugged
                except:
                    pass
                
                self.update_signal.emit(data)
                time.sleep(2)  # Update every 2 seconds
                
            except Exception as e:
                print(f"Hologram update error: {e}")
                time.sleep(5)
    
    def stop(self):
        """Stop the update thread"""
        self.running = False


class HologramDashboard(QMainWindow):
    """Main holographic dashboard window"""
    
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("JARVIS HOLOGRAM - Personal AI Dashboard")
        self.setGeometry(100, 100, 1200, 800)
        
        # Futuristic color scheme (Cyan/Blue like Iron Man)
        self.colors = {
            'background': '#000814',
            'panel': '#001d3d',
            'accent': '#00d9ff',
            'text': '#00f5ff',
            'warning': '#ffd60a',
            'critical': '#ff006e'
        }
        
        # Apply futuristic theme
        self._setup_theme()
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Header
        self._create_header(main_layout)
        
        # Body (system status and AI activity)
        body_layout = QHBoxLayout()
        main_layout.addLayout(body_layout)
        
        # Left panel: System Status
        self._create_system_panel(body_layout)
        
        # Right panel: AI Activity
        self._create_ai_panel(body_layout)
        
        # Footer: Status bar
        self._create_footer(main_layout)
        
        # Update thread
        self.update_thread = HologramUpdateThread()
        self.update_thread.update_signal.connect(self._update_system_data)
        self.update_thread.start()
        
        # AI activity buffer
        self.ai_activities = []
    
    def _setup_theme(self):
        """Setup futuristic dark theme"""
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {self.colors['background']};
            }}
            QLabel {{
                color: {self.colors['text']};
                font-family: 'Courier New', monospace;
            }}
            QFrame {{
                background-color: {self.colors['panel']};
                border: 2px solid {self.colors['accent']};
                border-radius: 10px;
                padding: 10px;
            }}
            QProgressBar {{
                border: 2px solid {self.colors['accent']};
                border-radius: 5px;
                text-align: center;
                color: {self.colors['text']};
                background-color: {self.colors['panel']};
            }}
            QProgressBar::chunk {{
                background-color: {self.colors['accent']};
            }}
            QTextEdit {{
                background-color: {self.colors['panel']};
                border: 2px solid {self.colors['accent']};
                color: {self.colors['text']};
                font-family: 'Courier New', monospace;
                font-size: 12px;
            }}
        """)
    
    def _create_header(self, layout):
        """Create header with JARVIS branding"""
        header_frame = QFrame()
        header_frame.setMinimumHeight(100)
        header_layout = QVBoxLayout()
        header_frame.setLayout(header_layout)
        
        # Title
        title_label = QLabel("J.A.R.V.I.S.")
        title_font = QFont('Courier New', 32, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title_label)
        
        # Subtitle
        subtitle_label = QLabel("Just A Rather Very Intelligent System")
        subtitle_font = QFont('Courier New', 14)
        subtitle_label.setFont(subtitle_font)
        subtitle_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(subtitle_label)
        
        # User info
        self.user_label = QLabel(f"User: Mr. Bharadwaj R | Status: ONLINE")
        user_font = QFont('Courier New', 12)
        self.user_label.setFont(user_font)
        self.user_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(self.user_label)
        
        layout.addWidget(header_frame)
    
    def _create_system_panel(self, layout):
        """Create system status panel"""
        system_frame = QFrame()
        system_frame.setMinimumWidth(400)
        system_layout = QVBoxLayout()
        system_frame.setLayout(system_layout)
        
        # Panel title
        title = QLabel("SYSTEM STATUS")
        title_font = QFont('Courier New', 18, QFont.Bold)
        title.setFont(title_font)
        system_layout.addWidget(title)
        
        # CPU
        cpu_label = QLabel("CPU Usage:")
        system_layout.addWidget(cpu_label)
        self.cpu_bar = QProgressBar()
        self.cpu_bar.setMinimum(0)
        self.cpu_bar.setMaximum(100)
        system_layout.addWidget(self.cpu_bar)
        
        # Memory
        memory_label = QLabel("Memory Usage:")
        system_layout.addWidget(memory_label)
        self.memory_bar = QProgressBar()
        self.memory_bar.setMinimum(0)
        self.memory_bar.setMaximum(100)
        system_layout.addWidget(self.memory_bar)
        
        # Disk
        disk_label = QLabel("Disk Usage:")
        system_layout.addWidget(disk_label)
        self.disk_bar = QProgressBar()
        self.disk_bar.setMinimum(0)
        self.disk_bar.setMaximum(100)
        system_layout.addWidget(self.disk_bar)
        
        # Battery (if available)
        self.battery_label = QLabel("Battery: N/A")
        system_layout.addWidget(self.battery_label)
        self.battery_bar = QProgressBar()
        self.battery_bar.setMinimum(0)
        self.battery_bar.setMaximum(100)
        system_layout.addWidget(self.battery_bar)
        
        # Time
        self.time_label = QLabel(f"Time: {datetime.now().strftime('%I:%M:%S %p')}")
        time_font = QFont('Courier New', 14)
        self.time_label.setFont(time_font)
        system_layout.addWidget(self.time_label)
        
        system_layout.addStretch()
        layout.addWidget(system_frame)
    
    def _create_ai_panel(self, layout):
        """Create AI activity panel"""
        ai_frame = QFrame()
        ai_frame.setMinimumWidth(700)
        ai_layout = QVBoxLayout()
        ai_frame.setLayout(ai_layout)
        
        # Panel title
        title = QLabel("AI ACTIVITY LOG")
        title_font = QFont('Courier New', 18, QFont.Bold)
        title.setFont(title_font)
        ai_layout.addWidget(title)
        
        # Activity log
        self.activity_log = QTextEdit()
        self.activity_log.setReadOnly(True)
        self.activity_log.setMinimumHeight(500)
        ai_layout.addWidget(self.activity_log)
        
        # Current task
        self.current_task_label = QLabel("Current Task: Idle")
        task_font = QFont('Courier New', 12, QFont.Bold)
        self.current_task_label.setFont(task_font)
        ai_layout.addWidget(self.current_task_label)
        
        layout.addWidget(ai_frame)
    
    def _create_footer(self, layout):
        """Create footer status bar"""
        footer_frame = QFrame()
        footer_frame.setMinimumHeight(60)
        footer_layout = QHBoxLayout()
        footer_frame.setLayout(footer_layout)
        
        # Status indicators
        self.status_label = QLabel("Status: OPERATIONAL")
        footer_layout.addWidget(self.status_label)
        
        footer_layout.addStretch()
        
        # Version info
        version_label = QLabel("JARVIS v3.0 PHASE 4")
        footer_layout.addWidget(version_label)
        
        layout.addWidget(footer_frame)
    
    def _update_system_data(self, data: Dict[str, Any]):
        """Update system data displays"""
        try:
            # Update progress bars
            cpu = data.get('cpu_percent', 0)
            self.cpu_bar.setValue(int(cpu))
            self.cpu_bar.setFormat(f"{cpu:.1f}%")
            
            # Color coding
            if cpu > 80:
                self.cpu_bar.setStyleSheet(f"QProgressBar::chunk {{ background-color: {self.colors['critical']}; }}")
            elif cpu > 60:
                self.cpu_bar.setStyleSheet(f"QProgressBar::chunk {{ background-color: {self.colors['warning']}; }}")
            else:
                self.cpu_bar.setStyleSheet(f"QProgressBar::chunk {{ background-color: {self.colors['accent']}; }}")
            
            memory = data.get('memory_percent', 0)
            self.memory_bar.setValue(int(memory))
            self.memory_bar.setFormat(f"{memory:.1f}%")
            
            disk = data.get('disk_percent', 0)
            self.disk_bar.setValue(int(disk))
            self.disk_bar.setFormat(f"{disk:.1f}%")
            
            # Battery
            if 'battery_percent' in data:
                battery = data['battery_percent']
                self.battery_bar.setValue(int(battery))
                self.battery_bar.setFormat(f"{battery:.1f}%")
                
                plugged = "Charging" if data.get('battery_plugged') else "Discharging"
                self.battery_label.setText(f"Battery: {plugged}")
                
                if battery < 20 and not data.get('battery_plugged'):
                    self.battery_bar.setStyleSheet(f"QProgressBar::chunk {{ background-color: {self.colors['critical']}; }}")
            
            # Time
            self.time_label.setText(f"Time: {data.get('timestamp', 'N/A')}")
            
        except Exception as e:
            print(f"UI update error: {e}")
    
    def log_ai_activity(self, activity: str):
        """Log AI activity to the display"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        log_entry = f"[{timestamp}] {activity}"
        
        self.ai_activities.append(log_entry)
        
        # Keep last 100 entries
        if len(self.ai_activities) > 100:
            self.ai_activities = self.ai_activities[-100:]
        
        # Update display
        self.activity_log.setText('\n'.join(reversed(self.ai_activities)))
        
        # Scroll to bottom
        scrollbar = self.activity_log.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
    
    def set_current_task(self, task: str):
        """Set current task display"""
        self.current_task_label.setText(f"Current Task: {task}")
    
    def set_status(self, status: str, level: str = 'normal'):
        """Set status message"""
        color = self.colors['text']
        if level == 'warning':
            color = self.colors['warning']
        elif level == 'critical':
            color = self.colors['critical']
        
        self.status_label.setStyleSheet(f"color: {color};")
        self.status_label.setText(f"Status: {status}")
    
    def closeEvent(self, event):
        """Handle window close"""
        if self.update_thread:
            self.update_thread.stop()
            self.update_thread.wait()
        event.accept()


class HologramUIManager:
    """Manager for the holographic UI"""
    
    def __init__(self):
        self.app = None
        self.dashboard = None
        self.is_enabled = False
    
    def initialize(self) -> bool:
        """Initialize the holographic UI"""
        if not PYQT_AVAILABLE:
            print("⚠️  Cannot initialize hologram UI: PyQt5 not available")
            return False
        
        try:
            # Check if config enables hologram UI
            import config
            if not hasattr(config, 'HOLOGRAM_UI_ENABLED') or not config.HOLOGRAM_UI_ENABLED:
                print("ℹ️  Hologram UI disabled in config")
                return False
            
            # Create QApplication if it doesn't exist
            if not QApplication.instance():
                self.app = QApplication(sys.argv)
            else:
                self.app = QApplication.instance()
            
            # Create dashboard
            self.dashboard = HologramDashboard()
            self.is_enabled = True
            
            print("✅ Holographic UI initialized")
            return True
            
        except Exception as e:
            print(f"❌ Failed to initialize hologram UI: {e}")
            return False
    
    def show(self):
        """Show the holographic dashboard"""
        if self.dashboard:
            self.dashboard.show()
    
    def hide(self):
        """Hide the holographic dashboard"""
        if self.dashboard:
            self.dashboard.hide()
    
    def log_activity(self, activity: str):
        """Log AI activity"""
        if self.dashboard:
            self.dashboard.log_ai_activity(activity)
    
    def set_task(self, task: str):
        """Set current task"""
        if self.dashboard:
            self.dashboard.set_current_task(task)
    
    def set_status(self, status: str, level: str = 'normal'):
        """Set status message"""
        if self.dashboard:
            self.dashboard.set_status(status, level)
    
    def run(self):
        """Run the UI event loop (blocking)"""
        if self.app and self.dashboard:
            self.dashboard.show()
            return self.app.exec_()
    
    def shutdown(self):
        """Shutdown the holographic UI"""
        if self.dashboard:
            self.dashboard.close()
            self.dashboard = None
        
        self.is_enabled = False


# Global instance
hologram_ui = HologramUIManager()


# Helper functions for easy integration
def initialize_hologram_ui() -> bool:
    """Initialize holographic UI"""
    return hologram_ui.initialize()


def show_hologram():
    """Show holographic dashboard"""
    hologram_ui.show()


def hide_hologram():
    """Hide holographic dashboard"""
    hologram_ui.hide()


def log_to_hologram(activity: str):
    """Log activity to hologram"""
    hologram_ui.log_activity(activity)


def set_hologram_task(task: str):
    """Set current task on hologram"""
    hologram_ui.set_task(task)


def set_hologram_status(status: str, level: str = 'normal'):
    """Set hologram status"""
    hologram_ui.set_status(status, level)

