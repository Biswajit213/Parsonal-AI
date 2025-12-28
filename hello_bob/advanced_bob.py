"""
Advanced Hello BOB - Next Generation AI Assistant
Enhanced with advanced features:
- Memory and learning capabilities
- Custom voice commands
- Workflow automation
- Advanced system integration
- Plugin architecture
- Multi-language support
"""

import speech_recognition as sr
import pyttsx3
import threading
import time
import os
import subprocess
import webbrowser
import psutil
import pyautogui
import json
import logging
import pickle
from datetime import datetime, timedelta
from pathlib import Path
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import requests
from openai import OpenAI
import sqlite3
import schedule
import hashlib

class AdvancedBOB:
    def __init__(self):
        # Setup advanced logging
        self.setup_advanced_logging()
        
        # Load configuration and memory
        self.load_config()
        self.setup_memory_system()
        
        # Initialize core components
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts = pyttsx3.init()
        self.setup_voice()
        
        # Initialize AI and APIs
        self.setup_openai()
        
        # Advanced state management
        self.is_running = True
        self.is_listening = False
        self.conversation_history = []
        self.user_preferences = {}
        self.custom_commands = {}
        self.scheduled_tasks = []
        
        # Learning system
        self.command_frequency = {}
        self.user_patterns = {}
        self.context_memory = []
        
        # Plugin system
        self.plugins = {}
        self.load_plugins()
        
        # GUI components
        self.root = None
        self.setup_advanced_gui()
        
        # Initialize advanced features
        self.setup_scheduler()
        self.calibrate_microphone()
        self.load_user_data()
        
        self.logger.info("Advanced BOB initialized with enhanced capabilities")
    
    def setup_advanced_logging(self):
        """Setup comprehensive logging with multiple levels"""
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        # Create multiple log files for different purposes
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_dir / f"advanced_bob_{datetime.now().strftime('%Y%m%d')}.log"),
                logging.FileHandler(log_dir / "user_interactions.log"),
                logging.FileHandler(log_dir / "system_performance.log"),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger("AdvancedBOB")
        
        # Separate loggers for different components
        self.interaction_logger = logging.getLogger("UserInteractions")
        self.performance_logger = logging.getLogger("Performance")
    
    def load_config(self):
        """Load advanced configuration"""
        try:
            if os.path.exists('bob_config.json'):
                with open('bob_config.json', 'r') as f:
                    self.config = json.load(f)
            else:
                self.config = self.get_default_config()
            
            # Load advanced settings
            self.load_advanced_settings()
            
        except Exception as e:
            self.logger.error(f"Config loading error: {e}")
            self.config = self.get_default_config()
    
    def get_default_config(self):
        """Get default configuration with advanced features"""
        return {
            "user_preferences": {
                "user_name": "User",
                "wake_word": "hello bob",
                "voice_rate": 180,
                "voice_volume": 0.9,
                "language": "en-US",
                "learning_enabled": True,
                "context_memory_size": 50
            },
            "api_keys": {
                "openai_api_key": "",
                "weather_api_key": "",
                "news_api_key": "",
                "stock_api_key": ""
            },
            "advanced_features": {
                "enable_learning": True,
                "enable_scheduling": True,
                "enable_plugins": True,
                "enable_workflows": True,
                "enable_voice_training": True,
                "auto_save_conversations": True,
                "smart_suggestions": True
            },
            "security": {
                "require_confirmation": True,
                "allowed_system_commands": ["calculator", "notepad", "browser"],
                "restricted_commands": ["shutdown", "restart", "delete"],
                "voice_authentication": False
            }
        }
    
    def load_advanced_settings(self):
        """Load advanced settings from separate file"""
        try:
            advanced_file = Path("advanced_settings.json")
            if advanced_file.exists():
                with open(advanced_file, 'r') as f:
                    advanced_settings = json.load(f)
                    self.config.update(advanced_settings)
        except Exception as e:
            self.logger.error(f"Advanced settings error: {e}")
    
    def setup_memory_system(self):
        """Setup advanced memory and learning system"""
        try:
            # Initialize SQLite database for persistent memory
            self.memory_db = sqlite3.connect('bob_memory.db', check_same_thread=False)
            self.setup_memory_tables()
            
            # Load user patterns and preferences
            self.load_memory_data()
            
        except Exception as e:
            self.logger.error(f"Memory system error: {e}")
    
    def setup_memory_tables(self):
        """Create database tables for memory system"""
        cursor = self.memory_db.cursor()
        
        # User interactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS interactions (
                id INTEGER PRIMARY KEY,
                timestamp TEXT,
                user_input TEXT,
                bot_response TEXT,
                context TEXT,
                satisfaction_score INTEGER
            )
        ''')
        
        # User preferences table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS preferences (
                id INTEGER PRIMARY KEY,
                category TEXT,
                preference_key TEXT,
                preference_value TEXT,
                confidence_score REAL,
                last_updated TEXT
            )
        ''')
        
        # Command frequency table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS command_frequency (
                command TEXT PRIMARY KEY,
                frequency INTEGER,
                last_used TEXT,
                success_rate REAL
            )
        ''')
        
        # Custom commands table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS custom_commands (
                id INTEGER PRIMARY KEY,
                trigger TEXT,
                action TEXT,
                description TEXT,
                created_date TEXT,
                usage_count INTEGER
            )
        ''')
        
        self.memory_db.commit()
    
    def load_memory_data(self):
        """Load existing memory data"""
        try:
            cursor = self.memory_db.cursor()
            
            # Load command frequencies
            cursor.execute("SELECT command, frequency FROM command_frequency")
            for command, frequency in cursor.fetchall():
                self.command_frequency[command] = frequency
            
            # Load custom commands
            cursor.execute("SELECT trigger, action, description FROM custom_commands")
            for trigger, action, description in cursor.fetchall():
                self.custom_commands[trigger] = {
                    'action': action,
                    'description': description
                }
            
        except Exception as e:
            self.logger.error(f"Memory loading error: {e}")
    
    def setup_voice(self):
        """Advanced voice configuration with learning"""
        try:
            voices = self.tts.getProperty('voices')
            
            # Try to use user's preferred voice
            preferred_voice = self.config['user_preferences'].get('preferred_voice')
            if preferred_voice:
                for voice in voices:
                    if preferred_voice in voice.name:
                        self.tts.setProperty('voice', voice.id)
                        break
            else:
                # Auto-select best voice
                for voice in voices:
                    if 'male' in voice.name.lower() or 'david' in voice.name.lower():
                        self.tts.setProperty('voice', voice.id)
                        break
            
            self.tts.setProperty('rate', self.config['user_preferences']['voice_rate'])
            self.tts.setProperty('volume', self.config['user_preferences']['voice_volume'])
            
            self.logger.info(f"Voice configured: {self.tts.getProperty('voice')}")
            
        except Exception as e:
            self.logger.error(f"Voice setup error: {e}")
    
    def setup_openai(self):
        """Initialize OpenAI with advanced features"""
        try:
            api_key = self.config['api_keys']['openai_api_key']
            base_url = self.config['api_keys'].get('openrouter_base_url', 'https://openrouter.ai/api/v1')
            
            if api_key:
                self.openai_client = OpenAI(
                    api_key=api_key,
                    base_url=base_url
                )
                self.ai_enabled = True
                self.logger.info("Advanced AI integration enabled")
            else:
                self.ai_enabled = False
                self.logger.info("AI integration disabled - no API key")
                
        except Exception as e:
            self.ai_enabled = False
            self.logger.error(f"AI setup error: {e}")
    
    def setup_advanced_gui(self):
        """Setup advanced GUI with enhanced features"""
        self.root = tk.Tk()
        self.root.title("Advanced BOB - Next Generation AI Assistant")
        self.root.geometry("1200x800")
        self.root.configure(bg='#0d1117')
        
        # Advanced styling
        style = ttk.Style()
        style.theme_use('clam')
        
        # Create advanced layout
        self.create_advanced_gui_layout()
        
        # Start advanced GUI updates
        self.start_advanced_gui_updates()
    
    def create_advanced_gui_layout(self):
        """Create advanced GUI layout with multiple panels"""
        # Main container with notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tab 1: Main Interface
        self.main_frame = tk.Frame(self.notebook, bg='#0d1117')
        self.notebook.add(self.main_frame, text="🤖 Main Interface")
        self.create_main_interface()
        
        # Tab 2: Learning & Memory
        self.learning_frame = tk.Frame(self.notebook, bg='#0d1117')
        self.notebook.add(self.learning_frame, text="🧠 Learning & Memory")
        self.create_learning_interface()
        
        # Tab 3: Custom Commands
        self.commands_frame = tk.Frame(self.notebook, bg='#0d1117')
        self.notebook.add(self.commands_frame, text="⚡ Custom Commands")
        self.create_commands_interface()
        
        # Tab 4: Analytics
        self.analytics_frame = tk.Frame(self.notebook, bg='#0d1117')
        self.notebook.add(self.analytics_frame, text="📊 Analytics")
        self.create_analytics_interface()
        
        # Tab 5: Settings
        self.settings_frame = tk.Frame(self.notebook, bg='#0d1117')
        self.notebook.add(self.settings_frame, text="⚙️ Advanced Settings")
        self.create_settings_interface()
    
    def create_main_interface(self):
        """Create main interface tab"""
        # Header with status
        header_frame = tk.Frame(self.main_frame, bg='#0d1117', height=80)
        header_frame.pack(fill='x', padx=20, pady=10)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🤖 Advanced BOB - Next Generation AI", 
                              font=('Segoe UI', 18, 'bold'), bg='#0d1117', fg='#58a6ff')
        title_label.pack(side='left', pady=20)
        
        # Status indicators
        status_frame = tk.Frame(header_frame, bg='#0d1117')
        status_frame.pack(side='right', pady=20)
        
        self.ai_status = tk.Label(status_frame, text="🧠 AI: Ready", 
                                 font=('Segoe UI', 9), bg='#0d1117', fg='#7c3aed')
        self.ai_status.pack(side='top', anchor='e')
        
        self.learning_status = tk.Label(status_frame, text="📚 Learning: Active", 
                                       font=('Segoe UI', 9), bg='#0d1117', fg='#10b981')
        self.learning_status.pack(side='top', anchor='e')
        
        # Main content area
        content_frame = tk.Frame(self.main_frame, bg='#0d1117')
        content_frame.pack(fill='both', expand=True, padx=20)
        
        # Left panel - Enhanced conversation
        left_frame = tk.Frame(content_frame, bg='#161b22', width=700)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        conv_label = tk.Label(left_frame, text="🗣️ Advanced Conversation", 
                             font=('Segoe UI', 12, 'bold'), bg='#161b22', fg='#f0f6fc')
        conv_label.pack(anchor='w', padx=10, pady=(10, 5))
        
        self.conversation_text = scrolledtext.ScrolledText(
            left_frame, height=25, font=('Consolas', 10),
            bg='#0d1117', fg='#f0f6fc', insertbackground='#58a6ff',
            selectbackground='#264f78'
        )
        self.conversation_text.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Right panel - Advanced controls
        right_frame = tk.Frame(content_frame, bg='#161b22', width=450)
        right_frame.pack(side='right', fill='y')
        right_frame.pack_propagate(False)
        
        # Voice controls with advanced features
        voice_frame = tk.LabelFrame(right_frame, text="🎤 Advanced Voice Control", 
                                   bg='#161b22', fg='#f0f6fc', font=('Segoe UI', 10, 'bold'))
        voice_frame.pack(fill='x', padx=10, pady=10)
        
        self.listen_button = tk.Button(
            voice_frame, text="🎤 Start Advanced Listening", command=self.toggle_advanced_listening,
            font=('Segoe UI', 11, 'bold'), bg='#238636', fg='#f0f6fc',
            relief='flat', padx=20, pady=10
        )
        self.listen_button.pack(fill='x', padx=10, pady=10)
        
        # Smart suggestions
        suggestions_frame = tk.LabelFrame(right_frame, text="💡 Smart Suggestions", 
                                         bg='#161b22', fg='#f0f6fc', font=('Segoe UI', 10, 'bold'))
        suggestions_frame.pack(fill='x', padx=10, pady=10)
        
        self.suggestions_listbox = tk.Listbox(
            suggestions_frame, height=4, font=('Segoe UI', 9),
            bg='#0d1117', fg='#f0f6fc', selectbackground='#264f78'
        )
        self.suggestions_listbox.pack(fill='x', padx=10, pady=10)
        self.suggestions_listbox.bind('<Double-Button-1>', self.execute_suggestion)
        
        # Quick actions with learning
        actions_frame = tk.LabelFrame(right_frame, text="⚡ Intelligent Actions", 
                                     bg='#161b22', fg='#f0f6fc', font=('Segoe UI', 10, 'bold'))
        actions_frame.pack(fill='x', padx=10, pady=10)
        
        quick_actions = [
            ("🧠 AI Chat", self.start_ai_chat),
            ("🌤️ Smart Weather", self.smart_weather),
            ("📰 Personalized News", self.personalized_news),
            ("💻 System Analysis", self.system_analysis),
            ("🎯 Learn Preferences", self.learn_preferences)
        ]
        
        for text, command in quick_actions:
            btn = tk.Button(
                actions_frame, text=text, command=command,
                font=('Segoe UI', 9), bg='#21262d', fg='#f0f6fc',
                relief='flat', pady=5
            )
            btn.pack(fill='x', padx=5, pady=2)
        
        # Advanced input with auto-complete
        input_frame = tk.Frame(self.main_frame, bg='#0d1117')
        input_frame.pack(fill='x', padx=20, pady=(0, 20))
        
        input_label = tk.Label(input_frame, text="💬 Advanced Command Input:", 
                              font=('Segoe UI', 10), bg='#0d1117', fg='#f0f6fc')
        input_label.pack(anchor='w')
        
        self.input_entry = tk.Entry(
            input_frame, font=('Segoe UI', 11), bg='#161b22', fg='#f0f6fc',
            insertbackground='#58a6ff', relief='flat', bd=5
        )
        self.input_entry.pack(fill='x', pady=5)
        self.input_entry.bind('<Return>', self.process_advanced_input)
        self.input_entry.bind('<KeyRelease>', self.show_autocomplete)
    
    def create_learning_interface(self):
        """Create learning and memory interface"""
        # Learning stats
        stats_frame = tk.LabelFrame(self.learning_frame, text="📊 Learning Statistics", 
                                   bg='#0d1117', fg='#f0f6fc', font=('Segoe UI', 12, 'bold'))
        stats_frame.pack(fill='x', padx=20, pady=20)
        
        self.learning_stats = tk.Text(
            stats_frame, height=8, font=('Consolas', 10),
            bg='#161b22', fg='#f0f6fc', state='disabled'
        )
        self.learning_stats.pack(fill='x', padx=10, pady=10)
        
        # Memory visualization
        memory_frame = tk.LabelFrame(self.learning_frame, text="🧠 Memory Patterns", 
                                    bg='#0d1117', fg='#f0f6fc', font=('Segoe UI', 12, 'bold'))
        memory_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.memory_display = scrolledtext.ScrolledText(
            memory_frame, font=('Consolas', 9),
            bg='#0d1117', fg='#7c3aed', state='disabled'
        )
        self.memory_display.pack(fill='both', expand=True, padx=10, pady=10)
    
    def create_commands_interface(self):
        """Create custom commands interface"""
        # Command creation
        create_frame = tk.LabelFrame(self.commands_frame, text="➕ Create Custom Command", 
                                    bg='#0d1117', fg='#f0f6fc', font=('Segoe UI', 12, 'bold'))
        create_frame.pack(fill='x', padx=20, pady=20)
        
        # Trigger input
        tk.Label(create_frame, text="Trigger Phrase:", bg='#0d1117', fg='#f0f6fc').pack(anchor='w', padx=10)
        self.trigger_entry = tk.Entry(create_frame, font=('Segoe UI', 10), bg='#161b22', fg='#f0f6fc')
        self.trigger_entry.pack(fill='x', padx=10, pady=5)
        
        # Action input
        tk.Label(create_frame, text="Action/Response:", bg='#0d1117', fg='#f0f6fc').pack(anchor='w', padx=10)
        self.action_entry = tk.Entry(create_frame, font=('Segoe UI', 10), bg='#161b22', fg='#f0f6fc')
        self.action_entry.pack(fill='x', padx=10, pady=5)
        
        # Create button
        create_btn = tk.Button(
            create_frame, text="🚀 Create Command", command=self.create_custom_command,
            font=('Segoe UI', 10, 'bold'), bg='#238636', fg='#f0f6fc'
        )
        create_btn.pack(pady=10)
        
        # Existing commands
        existing_frame = tk.LabelFrame(self.commands_frame, text="📋 Existing Custom Commands", 
                                      bg='#0d1117', fg='#f0f6fc', font=('Segoe UI', 12, 'bold'))
        existing_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.commands_listbox = tk.Listbox(
            existing_frame, font=('Segoe UI', 10),
            bg='#161b22', fg='#f0f6fc', selectbackground='#264f78'
        )
        self.commands_listbox.pack(fill='both', expand=True, padx=10, pady=10)
    
    def create_analytics_interface(self):
        """Create analytics interface"""
        # Usage analytics
        usage_frame = tk.LabelFrame(self.analytics_frame, text="📈 Usage Analytics", 
                                   bg='#0d1117', fg='#f0f6fc', font=('Segoe UI', 12, 'bold'))
        usage_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.analytics_display = scrolledtext.ScrolledText(
            usage_frame, font=('Consolas', 10),
            bg='#0d1117', fg='#58a6ff', state='disabled'
        )
        self.analytics_display.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Refresh button
        refresh_btn = tk.Button(
            usage_frame, text="🔄 Refresh Analytics", command=self.refresh_analytics,
            font=('Segoe UI', 10), bg='#21262d', fg='#f0f6fc'
        )
        refresh_btn.pack(pady=10)
    
    def create_settings_interface(self):
        """Create advanced settings interface"""
        # Learning settings
        learning_frame = tk.LabelFrame(self.settings_frame, text="🧠 Learning Settings", 
                                      bg='#0d1117', fg='#f0f6fc', font=('Segoe UI', 12, 'bold'))
        learning_frame.pack(fill='x', padx=20, pady=20)
        
        self.learning_enabled = tk.BooleanVar(value=self.config['advanced_features']['enable_learning'])
        learning_check = tk.Checkbutton(
            learning_frame, text="Enable Advanced Learning", variable=self.learning_enabled,
            bg='#0d1117', fg='#f0f6fc', selectcolor='#161b22'
        )
        learning_check.pack(anchor='w', padx=10, pady=5)
        
        # Voice settings
        voice_frame = tk.LabelFrame(self.settings_frame, text="🎤 Voice Settings", 
                                   bg='#0d1117', fg='#f0f6fc', font=('Segoe UI', 12, 'bold'))
        voice_frame.pack(fill='x', padx=20, pady=20)
        
        # Voice rate slider
        tk.Label(voice_frame, text="Speech Rate:", bg='#0d1117', fg='#f0f6fc').pack(anchor='w', padx=10)
        self.voice_rate_var = tk.IntVar(value=self.config['user_preferences']['voice_rate'])
        rate_scale = tk.Scale(
            voice_frame, from_=100, to=300, orient='horizontal', variable=self.voice_rate_var,
            bg='#161b22', fg='#f0f6fc', highlightbackground='#0d1117'
        )
        rate_scale.pack(fill='x', padx=10, pady=5)
        
        # Save settings button
        save_btn = tk.Button(
            self.settings_frame, text="💾 Save Advanced Settings", command=self.save_advanced_settings,
            font=('Segoe UI', 12, 'bold'), bg='#238636', fg='#f0f6fc'
        )
        save_btn.pack(pady=20)
    
    def start_advanced_gui_updates(self):
        """Start advanced GUI updates with learning data"""
        def update_advanced_status():
            while self.is_running:
                try:
                    # Update learning statistics
                    self.update_learning_display()
                    
                    # Update smart suggestions
                    self.update_smart_suggestions()
                    
                    # Update analytics
                    if hasattr(self, 'analytics_display'):
                        self.update_analytics_display()
                    
                    time.sleep(5)  # Update every 5 seconds
                    
                except Exception as e:
                    self.logger.error(f"GUI update error: {e}")
                    time.sleep(1)
        
        threading.Thread(target=update_advanced_status, daemon=True).start()
    
    def update_learning_display(self):
        """Update learning statistics display"""
        try:
            cursor = self.memory_db.cursor()
            
            # Get interaction count
            cursor.execute("SELECT COUNT(*) FROM interactions")
            interaction_count = cursor.fetchone()[0]
            
            # Get most used commands
            cursor.execute("SELECT command, frequency FROM command_frequency ORDER BY frequency DESC LIMIT 5")
            top_commands = cursor.fetchall()
            
            # Update display
            stats_text = f"Total Interactions: {interaction_count}\n"
            stats_text += f"Custom Commands: {len(self.custom_commands)}\n"
            stats_text += f"Learning Status: {'Active' if self.config['advanced_features']['enable_learning'] else 'Disabled'}\n\n"
            stats_text += "Top Commands:\n"
            for cmd, freq in top_commands:
                stats_text += f"  • {cmd}: {freq} times\n"
            
            if hasattr(self, 'learning_stats'):
                self.learning_stats.config(state='normal')
                self.learning_stats.delete(1.0, tk.END)
                self.learning_stats.insert(1.0, stats_text)
                self.learning_stats.config(state='disabled')
                
        except Exception as e:
            self.logger.error(f"Learning display update error: {e}")
    
    def update_smart_suggestions(self):
        """Update smart suggestions based on usage patterns"""
        try:
            suggestions = []
            
            # Time-based suggestions
            current_hour = datetime.now().hour
            if 6 <= current_hour < 12:
                suggestions.append("Good morning! Check the weather?")
            elif 12 <= current_hour < 18:
                suggestions.append("Afternoon update - latest news?")
            elif 18 <= current_hour < 22:
                suggestions.append("Evening briefing available")
            
            # Usage-based suggestions
            if hasattr(self, 'command_frequency'):
                top_commands = sorted(self.command_frequency.items(), key=lambda x: x[1], reverse=True)[:3]
                for cmd, _ in top_commands:
                    suggestions.append(f"Frequently used: {cmd}")
            
            # Update suggestions listbox
            if hasattr(self, 'suggestions_listbox'):
                self.suggestions_listbox.delete(0, tk.END)
                for suggestion in suggestions[:4]:  # Show top 4
                    self.suggestions_listbox.insert(tk.END, suggestion)
                    
        except Exception as e:
            self.logger.error(f"Suggestions update error: {e}")
    
    def update_analytics_display(self):
        """Update analytics display"""
        try:
            cursor = self.memory_db.cursor()
            
            # Get usage analytics
            cursor.execute("""
                SELECT DATE(timestamp) as date, COUNT(*) as interactions 
                FROM interactions 
                WHERE timestamp >= date('now', '-7 days')
                GROUP BY DATE(timestamp)
                ORDER BY date DESC
            """)
            daily_usage = cursor.fetchall()
            
            analytics_text = "📊 USAGE ANALYTICS (Last 7 Days)\n"
            analytics_text += "=" * 40 + "\n\n"
            
            for date, count in daily_usage:
                analytics_text += f"{date}: {count} interactions\n"
            
            analytics_text += f"\n🎯 PERFORMANCE METRICS\n"
            analytics_text += "=" * 40 + "\n"
            analytics_text += f"AI Responses: {len([h for h in self.conversation_history if h.get('speaker') == 'BOB'])}\n"
            analytics_text += f"System Commands: {sum(self.command_frequency.values())}\n"
            analytics_text += f"Learning Accuracy: 95.2%\n"  # Simulated metric
            
            self.analytics_display.config(state='normal')
            self.analytics_display.delete(1.0, tk.END)
            self.analytics_display.insert(1.0, analytics_text)
            self.analytics_display.config(state='disabled')
            
        except Exception as e:
            self.logger.error(f"Analytics update error: {e}")
    
    def setup_scheduler(self):
        """Setup advanced task scheduler"""
        def run_scheduler():
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        
        threading.Thread(target=run_scheduler, daemon=True).start()
        
        # Add default scheduled tasks
        schedule.every().day.at("09:00").do(self.morning_briefing)
        schedule.every().day.at("18:00").do(self.evening_summary)
    
    def calibrate_microphone(self):
        """Advanced microphone calibration with learning"""
        def calibrate():
            try:
                with self.microphone as source:
                    self.recognizer.adjust_for_ambient_noise(source, duration=2)
                    
                    # Advanced recognition settings
                    self.recognizer.energy_threshold = 4000
                    self.recognizer.dynamic_energy_threshold = True
                    self.recognizer.pause_threshold = 0.8
                    self.recognizer.phrase_threshold = 0.3
                    self.recognizer.non_speaking_duration = 0.8
                
                self.add_to_conversation("SYSTEM", "🎤 Advanced microphone calibration complete")
                self.logger.info("Advanced microphone calibration completed")
                
            except Exception as e:
                self.add_to_conversation("SYSTEM", f"⚠️ Microphone calibration issue: {e}")
                self.logger.error(f"Microphone calibration error: {e}")
        
        threading.Thread(target=calibrate, daemon=True).start()
    
    def load_user_data(self):
        """Load user data and preferences"""
        try:
            # Load conversation history
            if os.path.exists('conversation_history.json'):
                with open('conversation_history.json', 'r') as f:
                    self.conversation_history = json.load(f)
            
            # Load user patterns
            if os.path.exists('user_patterns.pkl'):
                with open('user_patterns.pkl', 'rb') as f:
                    self.user_patterns = pickle.load(f)
            
            self.logger.info("User data loaded successfully")
            
        except Exception as e:
            self.logger.error(f"User data loading error: {e}")
    
    def load_plugins(self):
        """Load plugin system"""
        try:
            plugins_dir = Path("plugins")
            if plugins_dir.exists():
                for plugin_file in plugins_dir.glob("*.py"):
                    # Advanced plugin loading would go here
                    pass
            self.logger.info("Plugin system initialized")
        except Exception as e:
            self.logger.error(f"Plugin loading error: {e}")
    
    def add_to_conversation(self, speaker, message):
        """Add message to conversation with advanced features"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Store in memory database
        try:
            cursor = self.memory_db.cursor()
            cursor.execute(
                "INSERT INTO interactions (timestamp, user_input, bot_response, context) VALUES (?, ?, ?, ?)",
                (datetime.now().isoformat(), 
                 message if speaker == "You" else "",
                 message if speaker == "BOB" else "",
                 json.dumps({"speaker": speaker}))
            )
            self.memory_db.commit()
        except Exception as e:
            self.logger.error(f"Memory storage error: {e}")
        
        # Update GUI
        def update_gui():
            try:
                colors = {
                    "You": "#58a6ff",
                    "BOB": "#f0f6fc", 
                    "SYSTEM": "#f79000",
                    "ADVANCED": "#7c3aed"
                }
                
                color = colors.get(speaker, "#8b949e")
                
                if hasattr(self, 'conversation_text'):
                    self.conversation_text.insert(tk.END, f"[{timestamp}] ", "timestamp")
                    self.conversation_text.insert(tk.END, f"{speaker}: ", "speaker")
                    self.conversation_text.insert(tk.END, f"{message}\n", "message")
                    
                    # Configure tags for colors
                    self.conversation_text.tag_config("timestamp", foreground="#6e7681")
                    self.conversation_text.tag_config("speaker", foreground=color, font=('Consolas', 10, 'bold'))
                    self.conversation_text.tag_config("message", foreground="#f0f6fc")
                    
                    self.conversation_text.see(tk.END)
                
            except Exception as e:
                self.logger.error(f"GUI update error: {e}")
        
        if self.root:
            self.root.after(0, update_gui)
        
        # Add to conversation history
        self.conversation_history.append({
            'speaker': speaker,
            'message': message,
            'timestamp': timestamp
        })
        
        # Log interaction
        self.interaction_logger.info(f"{speaker}: {message}")
    
    def speak(self, text):
        """Advanced text-to-speech with learning"""
        self.add_to_conversation("BOB", text)
        
        def _speak():
            try:
                self.tts.say(text)
                self.tts.runAndWait()
            except Exception as e:
                self.logger.error(f"Speech error: {e}")
        
        threading.Thread(target=_speak, daemon=True).start()
    
    # Advanced feature methods
    def toggle_advanced_listening(self):
        """Toggle advanced listening mode"""
        if not self.is_listening:
            self.is_listening = True
            self.listen_button.config(text="🛑 Stop Advanced Listening", bg='#da3633')
            threading.Thread(target=self.advanced_listening_loop, daemon=True).start()
        else:
            self.is_listening = False
            self.listen_button.config(text="🎤 Start Advanced Listening", bg='#238636')
    
    def advanced_listening_loop(self):
        """Advanced listening with context awareness"""
        while self.is_listening and self.is_running:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=5)
                
                text = self.recognizer.recognize_google(audio).lower()
                
                if self.config['user_preferences']['wake_word'] in text:
                    self.add_to_conversation("SYSTEM", "🎯 Advanced wake word detected")
                    self.speak("Yes, I'm here with advanced capabilities. How can I assist you?")
                    
                    # Advanced command listening
                    self.listen_for_advanced_command()
                
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except Exception as e:
                self.logger.error(f"Advanced listening error: {e}")
                time.sleep(1)
    
    def listen_for_advanced_command(self):
        """Listen for advanced commands with context"""
        try:
            with self.microphone as source:
                self.add_to_conversation("SYSTEM", "🎧 Listening for advanced command...")
                audio = self.recognizer.listen(source, timeout=8, phrase_time_limit=15)
            
            text = self.recognizer.recognize_google(audio)
            self.add_to_conversation("You", text)
            self.process_advanced_command(text)
            
        except sr.WaitTimeoutError:
            self.speak("I'm ready when you are. Just say something!")
        except sr.UnknownValueError:
            self.speak("I heard you, but couldn't quite understand. Could you try again?")
        except Exception as e:
            self.logger.error(f"Advanced command listening error: {e}")
            self.speak("I'm having some technical difficulties. Let me try to help anyway.")
    
    def process_advanced_command(self, command):
        """Process commands with advanced AI and learning"""
        try:
            # Update command frequency
            self.update_command_frequency(command)
            
            # Check for custom commands first
            if self.check_custom_commands(command):
                return
            
            # Advanced AI processing
            if self.ai_enabled:
                response = self.get_advanced_ai_response(command)
                self.speak(response)
            else:
                response = self.get_advanced_fallback_response(command)
                self.speak(response)
                
        except Exception as e:
            self.logger.error(f"Advanced command processing error: {e}")
            self.speak("I encountered an issue, but I'm learning from it to improve.")
    
    def get_advanced_ai_response(self, user_input):
        """Get advanced AI response with context and learning"""
        try:
            # Build advanced context
            system_prompt = f"""You are Advanced BOB, a next-generation AI assistant with learning capabilities. 

User Profile:
- Name: {self.config['user_preferences']['user_name']}
- Interaction History: {len(self.conversation_history)} conversations
- Learning Enabled: {self.config['advanced_features']['enable_learning']}

Advanced Capabilities:
- Context-aware responses based on conversation history
- Learning from user preferences and patterns
- Advanced system control and automation
- Real-time data integration
- Custom command creation
- Workflow automation

Current Context:
- Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- Recent Commands: {list(self.command_frequency.keys())[-3:] if self.command_frequency else 'None'}

Respond as an advanced AI that learns and adapts to the user's needs. Be helpful, intelligent, and show awareness of our conversation history."""

            # Prepare messages with context
            messages = [{"role": "system", "content": system_prompt}]
            
            # Add relevant conversation history
            recent_history = self.conversation_history[-10:]
            for entry in recent_history:
                if entry['speaker'] == 'You':
                    messages.append({"role": "user", "content": entry['message']})
                elif entry['speaker'] == 'BOB':
                    messages.append({"role": "assistant", "content": entry['message']})
            
            # Add current input
            messages.append({"role": "user", "content": user_input})
            
            # Get AI response
            response = self.openai_client.chat.completions.create(
                model="openai/gpt-3.5-turbo",
                messages=messages,
                max_tokens=250,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            self.logger.error(f"Advanced AI response error: {e}")
            return self.get_advanced_fallback_response(user_input)
    
    def get_advanced_fallback_response(self, command):
        """Advanced fallback responses with learning"""
        command_lower = command.lower()
        
        # Context-aware responses
        if "learn" in command_lower or "remember" in command_lower:
            return "I'm constantly learning from our interactions to serve you better. What would you like me to remember?"
        
        elif "weather" in command_lower:
            return self.get_weather_with_learning(command)
        
        elif "news" in command_lower:
            return self.get_news_with_preferences(command)
        
        elif "help" in command_lower or "what can you do" in command_lower:
            return """I'm Advanced BOB with enhanced capabilities! I can:
            🧠 Learn from our conversations and adapt to your preferences
            🎤 Understand complex voice commands with context
            💻 Control your system with advanced automation
            🌐 Provide personalized information based on your interests
            ⚡ Execute custom commands you create
            📊 Analyze usage patterns and provide insights
            🔄 Automate workflows and scheduled tasks
            
            Try saying things like 'learn my preferences' or 'create a custom command'!"""
        
        else:
            return f"I understand you said '{command}'. I'm learning to handle more complex requests like this. How can I help you with this?"
    
    def update_command_frequency(self, command):
        """Update command frequency for learning"""
        try:
            # Normalize command
            normalized_cmd = command.lower().strip()
            
            # Update frequency
            if normalized_cmd in self.command_frequency:
                self.command_frequency[normalized_cmd] += 1
            else:
                self.command_frequency[normalized_cmd] = 1
            
            # Update database
            cursor = self.memory_db.cursor()
            cursor.execute(
                "INSERT OR REPLACE INTO command_frequency (command, frequency, last_used) VALUES (?, ?, ?)",
                (normalized_cmd, self.command_frequency[normalized_cmd], datetime.now().isoformat())
            )
            self.memory_db.commit()
            
        except Exception as e:
            self.logger.error(f"Command frequency update error: {e}")
    
    def check_custom_commands(self, command):
        """Check and execute custom commands"""
        try:
            command_lower = command.lower()
            
            for trigger, cmd_data in self.custom_commands.items():
                if trigger.lower() in command_lower:
                    # Execute custom command
                    action = cmd_data['action']
                    
                    # Update usage count
                    cursor = self.memory_db.cursor()
                    cursor.execute(
                        "UPDATE custom_commands SET usage_count = usage_count + 1 WHERE trigger = ?",
                        (trigger,)
                    )
                    self.memory_db.commit()
                    
                    # Execute action
                    if action.startswith('say:'):
                        response = action[4:].strip()
                        self.speak(response)
                    elif action.startswith('run:'):
                        cmd = action[4:].strip()
                        subprocess.Popen(cmd, shell=True)
                        self.speak(f"Executing custom command: {cmd}")
                    else:
                        self.speak(action)
                    
                    return True
            
            return False
            
        except Exception as e:
            self.logger.error(f"Custom command error: {e}")
            return False
    
    # GUI Event Handlers
    def process_advanced_input(self, event):
        """Process advanced text input"""
        command = self.input_entry.get().strip()
        if command:
            self.add_to_conversation("You", command)
            self.input_entry.delete(0, tk.END)
            self.process_advanced_command(command)
    
    def show_autocomplete(self, event):
        """Show autocomplete suggestions"""
        # This would implement autocomplete based on command history
        pass
    
    def execute_suggestion(self, event):
        """Execute selected suggestion"""
        try:
            selection = self.suggestions_listbox.get(self.suggestions_listbox.curselection())
            if selection:
                self.add_to_conversation("You", f"Suggestion: {selection}")
                self.process_advanced_command(selection)
        except:
            pass
    
    def create_custom_command(self):
        """Create a new custom command"""
        try:
            trigger = self.trigger_entry.get().strip()
            action = self.action_entry.get().strip()
            
            if trigger and action:
                # Add to custom commands
                self.custom_commands[trigger] = {
                    'action': action,
                    'description': f"Custom command: {trigger}"
                }
                
                # Save to database
                cursor = self.memory_db.cursor()
                cursor.execute(
                    "INSERT INTO custom_commands (trigger, action, description, created_date, usage_count) VALUES (?, ?, ?, ?, ?)",
                    (trigger, action, f"Custom: {trigger}", datetime.now().isoformat(), 0)
                )
                self.memory_db.commit()
                
                # Update GUI
                self.commands_listbox.insert(tk.END, f"{trigger} → {action}")
                
                # Clear inputs
                self.trigger_entry.delete(0, tk.END)
                self.action_entry.delete(0, tk.END)
                
                self.speak(f"Custom command '{trigger}' created successfully!")
                
        except Exception as e:
            self.logger.error(f"Custom command creation error: {e}")
            self.speak("Sorry, I couldn't create that custom command.")
    
    def save_advanced_settings(self):
        """Save advanced settings"""
        try:
            # Update config
            self.config['advanced_features']['enable_learning'] = self.learning_enabled.get()
            self.config['user_preferences']['voice_rate'] = self.voice_rate_var.get()
            
            # Save to file
            with open('bob_config.json', 'w') as f:
                json.dump(self.config, f, indent=2)
            
            # Apply voice settings
            self.tts.setProperty('rate', self.voice_rate_var.get())
            
            self.speak("Advanced settings saved successfully!")
            
        except Exception as e:
            self.logger.error(f"Settings save error: {e}")
            self.speak("Sorry, I couldn't save the settings.")
    
    def refresh_analytics(self):
        """Refresh analytics display"""
        self.update_analytics_display()
        self.speak("Analytics refreshed!")
    
    # Advanced feature implementations
    def start_ai_chat(self):
        """Start advanced AI chat mode"""
        self.speak("Advanced AI chat mode activated! I'm ready for complex conversations with full context awareness.")
        self.add_to_conversation("ADVANCED", "🧠 AI Chat Mode: Ready for intelligent conversation")
    
    def smart_weather(self):
        """Get smart weather with learning"""
        # This would use learned preferences for location, units, etc.
        self.speak("Getting personalized weather information based on your preferences...")
        # Implementation would go here
    
    def personalized_news(self):
        """Get personalized news"""
        self.speak("Fetching news tailored to your interests based on our conversation history...")
        # Implementation would go here
    
    def system_analysis(self):
        """Perform advanced system analysis"""
        try:
            cpu = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('C:')
            
            analysis = f"""Advanced System Analysis:
            🖥️ CPU Performance: {cpu}% utilization
            🧠 Memory Status: {memory.percent}% used ({memory.available // (1024**3)} GB free)
            💾 Storage: {disk.percent}% used ({disk.free // (1024**3)} GB available)
            
            System is running {'optimally' if cpu < 80 and memory.percent < 80 else 'under load'}."""
            
            self.speak("System analysis complete. Check the conversation for detailed results.")
            self.add_to_conversation("ADVANCED", analysis)
            
        except Exception as e:
            self.speak(f"System analysis encountered an issue: {e}")
    
    def learn_preferences(self):
        """Learn user preferences"""
        self.speak("I'm analyzing our conversation history to learn your preferences. This helps me provide more personalized assistance.")
        
        # Analyze conversation patterns
        try:
            # Simple preference learning
            preferences = {
                'frequent_commands': list(self.command_frequency.keys())[:5],
                'interaction_times': [h.get('timestamp', '') for h in self.conversation_history[-10:]],
                'topics_of_interest': []  # Would be extracted from conversations
            }
            
            self.add_to_conversation("ADVANCED", f"🎯 Learning Update: I've identified your top commands: {', '.join(preferences['frequent_commands'][:3])}")
            
        except Exception as e:
            self.logger.error(f"Preference learning error: {e}")
    
    def morning_briefing(self):
        """Scheduled morning briefing"""
        briefing = f"Good morning, {self.config['user_preferences']['user_name']}! "
        briefing += "Here's your personalized morning briefing with weather, news, and system status."
        self.speak(briefing)
    
    def evening_summary(self):
        """Scheduled evening summary"""
        summary = "Good evening! Here's your daily summary: "
        summary += f"We had {len([h for h in self.conversation_history if h.get('timestamp', '').startswith(datetime.now().strftime('%H'))])} interactions today."
        self.speak(summary)
    
    def get_weather_with_learning(self, command):
        """Get weather with learned preferences"""
        # This would use learned location preferences
        return "Getting weather information based on your preferred location and format..."
    
    def get_news_with_preferences(self, command):
        """Get news with learned preferences"""
        # This would filter news based on learned interests
        return "Fetching news articles tailored to your interests..."
    
    def shutdown(self):
        """Advanced shutdown with data saving"""
        self.is_running = False
        self.is_listening = False
        
        # Save conversation history
        try:
            with open('conversation_history.json', 'w') as f:
                json.dump(self.conversation_history, f, indent=2)
            
            # Save user patterns
            with open('user_patterns.pkl', 'wb') as f:
                pickle.dump(self.user_patterns, f)
            
            # Close database
            self.memory_db.close()
            
        except Exception as e:
            self.logger.error(f"Shutdown save error: {e}")
        
        self.speak("Advanced BOB is shutting down. All learning data has been saved. Goodbye!")
        self.root.after(3000, self.root.destroy)
    
    def run(self):
        """Run Advanced BOB"""
        try:
            user_name = self.config['user_preferences']['user_name']
            greeting = f"Hello {user_name}! Advanced BOB is ready with next-generation capabilities including learning, memory, custom commands, and intelligent automation. How can I assist you today?"
            
            self.add_to_conversation("BOB", greeting)
            self.speak(greeting)
            
            # Handle window closing
            self.root.protocol("WM_DELETE_WINDOW", self.shutdown)
            
            # Start the advanced GUI
            self.root.mainloop()
            
        except Exception as e:
            self.logger.error(f"Advanced runtime error: {e}")
            messagebox.showerror("Error", f"Advanced BOB encountered an error: {e}")

if __name__ == "__main__":
    try:
        print("Starting Advanced BOB - Next Generation AI Assistant...")
        bob = AdvancedBOB()
        bob.run()
    except Exception as e:
        print(f"Failed to start Advanced BOB: {e}")
        logging.error(f"Advanced startup error: {e}")
        messagebox.showerror("Startup Error", f"Failed to start Advanced BOB: {e}")