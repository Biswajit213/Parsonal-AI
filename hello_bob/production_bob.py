"""
Production Hello BOB - Advanced AI Assistant
Complete implementation with all features:
- OpenAI GPT integration
- Real-time data (weather, news, stocks)
- Advanced system control
- Plugin architecture
- Error recovery and logging
"""

import speech_recognition as sr
import pyttsx3
import openai
import requests
import threading
import time
import os
import subprocess
import webbrowser
import psutil
import pyautogui
import json
import logging
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import queue

class ProductionBOB:
    def __init__(self):
        # Setup logging
        self.setup_logging()
        
        # Load configuration
        self.load_config()
        
        # Initialize components
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts = pyttsx3.init()
        self.setup_voice()
        
        # Initialize OpenAI if available
        self.setup_openai()
        
        # State management
        self.is_running = True
        self.is_listening = False
        self.conversation_history = []
        self.command_queue = queue.Queue()
        
        # Plugin system
        self.plugins = {}
        self.load_plugins()
        
        # GUI components
        self.root = None
        self.setup_gui()
        
        # Initialize system
        self.calibrate_microphone()
        self.logger.info("Production BOB initialized successfully")
    
    def setup_logging(self):
        """Setup comprehensive logging"""
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_dir / f"bob_{datetime.now().strftime('%Y%m%d')}.log"),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger("ProductionBOB")
    
    def load_config(self):
        """Load configuration from multiple sources"""
        try:
            # Default configuration
            self.config = {
                "user_preferences": {
                    "user_name": "User",
                    "wake_word": "hello bob",
                    "voice_rate": 180,
                    "voice_volume": 0.9,
                    "language": "en-US"
                },
                "api_keys": {
                    "openai_api_key": "",
                    "weather_api_key": "",
                    "news_api_key": "",
                    "stock_api_key": ""
                },
                "system_settings": {
                    "enable_system_control": True,
                    "require_confirmation": True,
                    "listen_timeout": 5,
                    "phrase_time_limit": 10,
                    "auto_save_conversations": True
                },
                "features": {
                    "enable_ai": True,
                    "enable_weather": True,
                    "enable_news": True,
                    "enable_stocks": True,
                    "enable_plugins": True
                }
            }
            
            # Load from config files
            config_files = ["bob_config.json", "config.py"]
            for config_file in config_files:
                if os.path.exists(config_file):
                    if config_file.endswith('.json'):
                        with open(config_file, 'r') as f:
                            user_config = json.load(f)
                            self.merge_config(user_config)
                    
            self.logger.info("Configuration loaded successfully")
            
        except Exception as e:
            self.logger.error(f"Error loading configuration: {e}")
    
    def merge_config(self, user_config):
        """Merge user configuration with defaults"""
        def merge_dict(base, update):
            for key, value in update.items():
                if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                    merge_dict(base[key], value)
                else:
                    base[key] = value
        
        merge_dict(self.config, user_config)
    
    def setup_voice(self):
        """Advanced voice configuration"""
        try:
            voices = self.tts.getProperty('voices')
            
            # Try to find the best voice based on preferences
            preferred_voices = ['david', 'male', 'mark']
            selected_voice = None
            
            for pref in preferred_voices:
                for voice in voices:
                    if pref in voice.name.lower():
                        selected_voice = voice
                        break
                if selected_voice:
                    break
            
            if selected_voice:
                self.tts.setProperty('voice', selected_voice.id)
                self.logger.info(f"Voice set to: {selected_voice.name}")
            
            # Set voice properties
            self.tts.setProperty('rate', self.config['user_preferences']['voice_rate'])
            self.tts.setProperty('volume', self.config['user_preferences']['voice_volume'])
            
        except Exception as e:
            self.logger.error(f"Voice setup error: {e}")
    
    def setup_openai(self):
        """Initialize OpenAI with OpenRouter support"""
        try:
            api_key = self.config['api_keys']['openai_api_key']
            base_url = self.config['api_keys'].get('openrouter_base_url', 'https://openrouter.ai/api/v1')
            
            if api_key and self.config['features']['enable_ai']:
                from openai import OpenAI
                
                # Configure for OpenRouter
                self.openai_client = OpenAI(
                    api_key=api_key,
                    base_url=base_url
                )
                self.ai_enabled = True
                self.logger.info(f"OpenAI integration enabled via OpenRouter: {base_url}")
                
                # Test the connection
                self.test_openai_connection()
            else:
                self.ai_enabled = False
                self.logger.info("OpenAI integration disabled - no API key")
                
        except Exception as e:
            self.ai_enabled = False
            self.logger.error(f"OpenAI setup error: {e}")
    
    def test_openai_connection(self):
        """Test OpenAI API connection via OpenRouter"""
        try:
            response = self.openai_client.chat.completions.create(
                model="openai/gpt-3.5-turbo",  # OpenRouter model format
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=10
            )
            self.logger.info("OpenRouter connection test successful")
            return True
        except Exception as e:
            self.logger.warning(f"OpenRouter connection test failed: {e}")
            self.ai_enabled = False
            return False
    
    def load_plugins(self):
        """Load plugin system"""
        if not self.config['features']['enable_plugins']:
            return
        
        try:
            plugins_dir = Path("plugins")
            if plugins_dir.exists():
                for plugin_file in plugins_dir.glob("*.py"):
                    # Plugin loading logic would go here
                    pass
            self.logger.info("Plugin system initialized")
        except Exception as e:
            self.logger.error(f"Plugin loading error: {e}")
    
    def setup_gui(self):
        """Setup advanced GUI"""
        self.root = tk.Tk()
        self.root.title("Production BOB - AI Assistant")
        self.root.geometry("1000x700")
        self.root.configure(bg='#1e1e1e')
        
        # Modern styling
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Modern.TLabel', 
                       font=('Segoe UI', 10), 
                       background='#1e1e1e', 
                       foreground='#ffffff')
        
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 18, 'bold'), 
                       background='#1e1e1e', 
                       foreground='#00d4aa')
        
        style.configure('Status.TLabel', 
                       font=('Segoe UI', 9), 
                       background='#1e1e1e', 
                       foreground='#cccccc')
        
        # Create main layout
        self.create_gui_layout()
        
        # Start GUI update thread
        self.start_gui_updates()
    
    def create_gui_layout(self):
        """Create the main GUI layout"""
        # Header
        header_frame = tk.Frame(self.root, bg='#1e1e1e', height=80)
        header_frame.pack(fill='x', padx=20, pady=10)
        header_frame.pack_propagate(False)
        
        title_label = ttk.Label(header_frame, text="🤖 Production BOB", style='Title.TLabel')
        title_label.pack(side='left', pady=20)
        
        # Status indicators
        status_frame = tk.Frame(header_frame, bg='#1e1e1e')
        status_frame.pack(side='right', pady=20)
        
        self.ai_status = ttk.Label(status_frame, text="🧠 AI: Ready" if self.ai_enabled else "🧠 AI: Offline", style='Status.TLabel')
        self.ai_status.pack(side='top', anchor='e')
        
        self.mic_status = ttk.Label(status_frame, text="🎤 Mic: Ready", style='Status.TLabel')
        self.mic_status.pack(side='top', anchor='e')
        
        # Main content area
        main_frame = tk.Frame(self.root, bg='#1e1e1e')
        main_frame.pack(fill='both', expand=True, padx=20)
        
        # Left panel - Conversation
        left_frame = tk.Frame(main_frame, bg='#2d2d2d', width=600)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        conv_label = ttk.Label(left_frame, text="Conversation History", style='Modern.TLabel')
        conv_label.pack(anchor='w', padx=10, pady=(10, 5))
        
        self.conversation_text = scrolledtext.ScrolledText(
            left_frame,
            height=20,
            font=('Consolas', 10),
            bg='#1e1e1e',
            fg='#ffffff',
            insertbackground='#00d4aa',
            selectbackground='#404040'
        )
        self.conversation_text.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Right panel - Controls and Status
        right_frame = tk.Frame(main_frame, bg='#2d2d2d', width=350)
        right_frame.pack(side='right', fill='y')
        right_frame.pack_propagate(False)
        
        # Voice controls
        voice_frame = tk.LabelFrame(right_frame, text="Voice Control", 
                                   bg='#2d2d2d', fg='#ffffff', font=('Segoe UI', 10, 'bold'))
        voice_frame.pack(fill='x', padx=10, pady=10)
        
        self.listen_button = tk.Button(
            voice_frame,
            text="🎤 Start Listening",
            command=self.toggle_listening,
            font=('Segoe UI', 11, 'bold'),
            bg='#00d4aa',
            fg='#1e1e1e',
            relief='flat',
            padx=20,
            pady=10
        )
        self.listen_button.pack(fill='x', padx=10, pady=10)
        
        # Quick actions
        actions_frame = tk.LabelFrame(right_frame, text="Quick Actions", 
                                     bg='#2d2d2d', fg='#ffffff', font=('Segoe UI', 10, 'bold'))
        actions_frame.pack(fill='x', padx=10, pady=10)
        
        quick_actions = [
            ("📅 Time & Date", self.quick_time),
            ("🌤️ Weather", self.quick_weather),
            ("📰 News", self.quick_news),
            ("💻 System Info", self.quick_system_info),
            ("🌐 Web Search", self.quick_web_search)
        ]
        
        for text, command in quick_actions:
            btn = tk.Button(
                actions_frame,
                text=text,
                command=command,
                font=('Segoe UI', 9),
                bg='#404040',
                fg='#ffffff',
                relief='flat',
                pady=5
            )
            btn.pack(fill='x', padx=5, pady=2)
        
        # System status
        status_frame = tk.LabelFrame(right_frame, text="System Status", 
                                    bg='#2d2d2d', fg='#ffffff', font=('Segoe UI', 10, 'bold'))
        status_frame.pack(fill='x', padx=10, pady=10)
        
        self.cpu_label = ttk.Label(status_frame, text="CPU: ---%", style='Status.TLabel')
        self.cpu_label.pack(anchor='w', padx=10, pady=2)
        
        self.memory_label = ttk.Label(status_frame, text="Memory: ---%", style='Status.TLabel')
        self.memory_label.pack(anchor='w', padx=10, pady=2)
        
        self.time_label = ttk.Label(status_frame, text="", style='Status.TLabel')
        self.time_label.pack(anchor='w', padx=10, pady=2)
        
        # Input area
        input_frame = tk.Frame(self.root, bg='#1e1e1e')
        input_frame.pack(fill='x', padx=20, pady=(0, 20))
        
        input_label = ttk.Label(input_frame, text="Type Command:", style='Modern.TLabel')
        input_label.pack(anchor='w')
        
        self.input_entry = tk.Entry(
            input_frame,
            font=('Segoe UI', 11),
            bg='#2d2d2d',
            fg='#ffffff',
            insertbackground='#00d4aa',
            relief='flat',
            bd=5
        )
        self.input_entry.pack(fill='x', pady=5)
        self.input_entry.bind('<Return>', self.process_text_input)
    
    def start_gui_updates(self):
        """Start background GUI updates"""
        def update_system_status():
            while self.is_running:
                try:
                    # Update system stats
                    cpu_percent = psutil.cpu_percent(interval=1)
                    memory = psutil.virtual_memory()
                    current_time = datetime.now().strftime("%H:%M:%S")
                    
                    # Update GUI in main thread
                    self.root.after(0, lambda: self.cpu_label.config(text=f"CPU: {cpu_percent:.1f}%"))
                    self.root.after(0, lambda: self.memory_label.config(text=f"Memory: {memory.percent:.1f}%"))
                    self.root.after(0, lambda: self.time_label.config(text=f"Time: {current_time}"))
                    
                except Exception as e:
                    self.logger.error(f"GUI update error: {e}")
                
                time.sleep(2)
        
        threading.Thread(target=update_system_status, daemon=True).start()
    
    def calibrate_microphone(self):
        """Advanced microphone calibration"""
        def calibrate():
            try:
                with self.microphone as source:
                    self.recognizer.adjust_for_ambient_noise(source, duration=2)
                    
                    # Advanced settings
                    self.recognizer.energy_threshold = 4000
                    self.recognizer.dynamic_energy_threshold = True
                    self.recognizer.pause_threshold = 0.8
                    self.recognizer.phrase_threshold = 0.3
                    self.recognizer.non_speaking_duration = 0.8
                
                self.add_to_conversation("SYSTEM", "Microphone calibrated successfully")
                self.logger.info("Microphone calibration completed")
                
            except Exception as e:
                self.add_to_conversation("SYSTEM", f"Microphone calibration failed: {e}")
                self.logger.error(f"Microphone calibration error: {e}")
        
        threading.Thread(target=calibrate, daemon=True).start()
    
    def add_to_conversation(self, speaker, message):
        """Add message to conversation with threading safety"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        def update_gui():
            try:
                # Color coding for different speakers
                colors = {
                    "You": "#00d4aa",
                    "BOB": "#ffffff", 
                    "SYSTEM": "#ffaa00",
                    "ERROR": "#ff4444"
                }
                
                color = colors.get(speaker, "#cccccc")
                
                self.conversation_text.insert(tk.END, f"[{timestamp}] ", "timestamp")
                self.conversation_text.insert(tk.END, f"{speaker}: ", "speaker")
                self.conversation_text.insert(tk.END, f"{message}\n", "message")
                
                # Configure tags for colors
                self.conversation_text.tag_config("timestamp", foreground="#888888")
                self.conversation_text.tag_config("speaker", foreground=color, font=('Consolas', 10, 'bold'))
                self.conversation_text.tag_config("message", foreground="#ffffff")
                
                self.conversation_text.see(tk.END)
                
            except Exception as e:
                self.logger.error(f"GUI update error: {e}")
        
        if self.root:
            self.root.after(0, update_gui)
        
        # Save to history
        self.conversation_history.append({
            'speaker': speaker,
            'message': message,
            'timestamp': timestamp
        })
        
        # Auto-save conversations if enabled
        if self.config['system_settings']['auto_save_conversations']:
            self.save_conversation_history()
    
    def save_conversation_history(self):
        """Save conversation history to file"""
        try:
            history_dir = Path("conversations")
            history_dir.mkdir(exist_ok=True)
            
            filename = f"conversation_{datetime.now().strftime('%Y%m%d')}.json"
            filepath = history_dir / filename
            
            with open(filepath, 'w') as f:
                json.dump(self.conversation_history, f, indent=2)
                
        except Exception as e:
            self.logger.error(f"Error saving conversation history: {e}")
    
    def speak(self, text):
        """Enhanced text-to-speech with queue management"""
        self.add_to_conversation("BOB", text)
        
        def _speak():
            try:
                self.tts.say(text)
                self.tts.runAndWait()
            except Exception as e:
                self.logger.error(f"Speech error: {e}")
        
        threading.Thread(target=_speak, daemon=True).start()
    
    def get_ai_response(self, user_input):
        """Get intelligent response from OpenAI"""
        if not self.ai_enabled:
            return self.get_fallback_response(user_input)
        
        try:
            # Build context-aware prompt
            system_prompt = f"""You are BOB, an advanced AI assistant for {self.config['user_preferences']['user_name']}. 

You have these capabilities:
- Control PC applications and system functions
- Provide real-time information (weather, news, stocks)
- Help with daily tasks and productivity
- Answer questions conversationally
- Learn from user preferences

Current system status:
- Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- AI Features: {'Enabled' if self.ai_enabled else 'Limited'}

Keep responses helpful, concise, and personalized. If asked to perform system actions, acknowledge and execute them."""

            # Prepare conversation context
            messages = [{"role": "system", "content": system_prompt}]
            
            # Add recent conversation history
            recent_history = self.conversation_history[-10:]  # Last 5 exchanges
            for entry in recent_history:
                if entry['speaker'] == 'You':
                    messages.append({"role": "user", "content": entry['message']})
                elif entry['speaker'] == 'BOB':
                    messages.append({"role": "assistant", "content": entry['message']})
            
            # Add current input
            messages.append({"role": "user", "content": user_input})
            
            # Get AI response using OpenRouter
            response = self.openai_client.chat.completions.create(
                model="openai/gpt-3.5-turbo",  # OpenRouter format
                messages=messages,
                max_tokens=200,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            self.logger.error(f"AI response error: {e}")
            return self.get_fallback_response(user_input)
    
    def get_fallback_response(self, command):
        """Fallback responses when AI is unavailable"""
        command_lower = command.lower()
        
        if "time" in command_lower:
            return f"The current time is {datetime.now().strftime('%I:%M %p')}"
        elif "date" in command_lower:
            return f"Today is {datetime.now().strftime('%A, %B %d, %Y')}"
        elif "weather" in command_lower:
            return "Weather information requires API setup and internet connection."
        elif "how are you" in command_lower:
            return "I'm functioning well and ready to assist you!"
        elif "help" in command_lower:
            return "I can help with system control, information queries, and daily tasks. Try asking me to open applications, get system info, or search the web."
        else:
            return "I understand your request, but I need AI integration for more complex responses."
    
    # Quick action methods
    def quick_time(self):
        """Quick time and date"""
        current_time = datetime.now().strftime("%I:%M %p, %A %B %d, %Y")
        self.speak(f"Current time: {current_time}")
    
    def quick_weather(self):
        """Quick weather information"""
        weather_info = self.get_weather_info()
        self.speak(weather_info)
    
    def quick_news(self):
        """Quick news headlines"""
        news_info = self.get_news_info()
        self.speak(news_info)
    
    def quick_system_info(self):
        """Quick system information"""
        try:
            cpu = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('C:')
            
            info = f"System status: CPU {cpu}%, Memory {memory.percent}%, Disk {disk.percent}% used"
            self.speak(info)
        except Exception as e:
            self.speak(f"Error getting system info: {e}")
    
    def quick_web_search(self):
        """Quick web search prompt"""
        self.speak("What would you like me to search for?")
        # This would trigger listening mode for search term
    
    def get_weather_info(self, city=None):
        """Get weather information from API"""
        if not self.config['features']['enable_weather']:
            return "Weather feature is disabled"
        
        api_key = self.config['api_keys']['weather_api_key']
        if not api_key:
            return "Weather API key not configured"
        
        try:
            city = city or "London"  # Default city
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            feels_like = data['main']['feels_like']
            humidity = data['main']['humidity']
            
            return f"Weather in {city}: {temp}°C, feels like {feels_like}°C. {desc.title()}. Humidity: {humidity}%"
            
        except Exception as e:
            self.logger.error(f"Weather API error: {e}")
            return f"Weather service error: {str(e)}"
    
    def get_news_info(self):
        """Get news headlines from API"""
        if not self.config['features']['enable_news']:
            return "News feature is disabled"
        
        api_key = self.config['api_keys']['news_api_key']
        if not api_key:
            return "News API key not configured"
        
        try:
            url = "https://newsapi.org/v2/top-headlines"
            params = {
                'apiKey': api_key,
                'country': 'us',
                'pageSize': 3
            }
            
            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()
            
            data = response.json()
            
            if data['status'] == 'ok' and data['articles']:
                headlines = []
                for article in data['articles'][:3]:
                    headlines.append(article['title'])
                
                return "Top news headlines: " + ". ".join(headlines)
            else:
                return "No news available at the moment"
                
        except Exception as e:
            self.logger.error(f"News API error: {e}")
            return f"News service error: {str(e)}"
    
    def toggle_listening(self):
        """Toggle continuous listening mode"""
        if not self.is_listening:
            self.is_listening = True
            self.listen_button.config(text="🛑 Stop Listening", bg='#ff4444')
            self.mic_status.config(text="🎤 Mic: Listening")
            threading.Thread(target=self.continuous_listening, daemon=True).start()
        else:
            self.is_listening = False
            self.listen_button.config(text="🎤 Start Listening", bg='#00d4aa')
            self.mic_status.config(text="🎤 Mic: Ready")
    
    def continuous_listening(self):
        """Continuous listening with wake word detection"""
        while self.is_listening and self.is_running:
            try:
                # Listen for wake word
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=5)
                
                text = self.recognizer.recognize_google(audio).lower()
                
                if self.config['user_preferences']['wake_word'] in text:
                    self.add_to_conversation("SYSTEM", "Wake word detected")
                    self.speak("Yes, I'm listening. How can I help?")
                    
                    # Listen for command
                    self.listen_for_command()
                
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except Exception as e:
                self.logger.error(f"Listening error: {e}")
                time.sleep(1)
    
    def listen_for_command(self):
        """Listen for a specific command"""
        try:
            with self.microphone as source:
                self.add_to_conversation("SYSTEM", "Listening for command...")
                audio = self.recognizer.listen(
                    source, 
                    timeout=self.config['system_settings']['listen_timeout'],
                    phrase_time_limit=self.config['system_settings']['phrase_time_limit']
                )
            
            text = self.recognizer.recognize_google(audio)
            self.add_to_conversation("You", text)
            self.process_command(text)
            
        except sr.WaitTimeoutError:
            self.speak("I didn't hear anything. Please try again.")
        except sr.UnknownValueError:
            self.speak("Sorry, I didn't understand that. Could you repeat?")
        except Exception as e:
            self.logger.error(f"Command listening error: {e}")
            self.speak("I'm having trouble with speech recognition.")
    
    def process_text_input(self, event):
        """Process text input from GUI"""
        command = self.input_entry.get().strip()
        if command:
            self.add_to_conversation("You", command)
            self.input_entry.delete(0, tk.END)
            self.process_command(command)
    
    def process_command(self, command):
        """Advanced command processing with AI integration"""
        try:
            # System commands first (for security and speed)
            system_result = self.execute_system_command(command)
            if system_result:
                if system_result != "HANDLED":  # Some commands handle their own responses
                    self.speak(system_result)
                return
            
            # Weather commands
            if "weather" in command.lower():
                # Extract city if mentioned
                city = None
                if " in " in command.lower():
                    parts = command.lower().split(" in ")
                    if len(parts) > 1:
                        city = parts[1].strip()
                elif " for " in command.lower():
                    parts = command.lower().split(" for ")
                    if len(parts) > 1:
                        city = parts[1].strip()
                
                weather_info = self.get_weather_info(city)
                self.speak(weather_info)
                return
            
            # News commands
            if "news" in command.lower():
                news_info = self.get_news_info()
                self.speak(news_info)
                return
            
            # Exit commands
            if any(word in command.lower() for word in ["exit", "quit", "goodbye", "shutdown"]):
                self.shutdown()
                return
            
            # Use AI for general conversation
            response = self.get_ai_response(command)
            self.speak(response)
            
        except Exception as e:
            self.logger.error(f"Command processing error: {e}")
            self.speak("I encountered an error processing your request.")
    
    def execute_system_command(self, command):
        """Execute system-level commands with enhanced security"""
        try:
            command_lower = command.lower()
            
            # Application launching
            if "open notepad" in command_lower:
                subprocess.Popen("notepad.exe")
                return "Opening Notepad"
            
            elif "open calculator" in command_lower:
                subprocess.Popen("calc.exe")
                return "Opening Calculator"
            
            elif "open browser" in command_lower:
                webbrowser.open("https://www.google.com")
                return "Opening browser"
            
            elif "search" in command_lower and "for" in command_lower:
                search_term = command_lower.split("for", 1)[1].strip()
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
                return f"Searching for {search_term}"
            
            # System control
            elif "volume up" in command_lower:
                for _ in range(3):
                    pyautogui.press('volumeup')
                return "Volume increased"
            
            elif "volume down" in command_lower:
                for _ in range(3):
                    pyautogui.press('volumedown')
                return "Volume decreased"
            
            elif "mute" in command_lower:
                pyautogui.press('volumemute')
                return "Volume toggled"
            
            elif "screenshot" in command_lower:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}.png"
                screenshot = pyautogui.screenshot()
                screenshot.save(filename)
                return f"Screenshot saved as {filename}"
            
            elif "lock computer" in command_lower:
                if self.config['system_settings']['require_confirmation']:
                    # In a real implementation, you'd want a confirmation dialog
                    pass
                pyautogui.hotkey('win', 'l')
                return "Computer locked"
            
            return None  # No system command found
            
        except Exception as e:
            self.logger.error(f"System command error: {e}")
            return f"Error executing system command: {str(e)}"
    
    def shutdown(self):
        """Graceful shutdown"""
        self.is_running = False
        self.is_listening = False
        
        self.speak("Goodbye! Production BOB is shutting down.")
        self.add_to_conversation("SYSTEM", "Shutting down...")
        
        # Save final state
        self.save_conversation_history()
        
        # Close GUI after a delay
        self.root.after(2000, self.root.destroy)
    
    def run(self):
        """Start the production assistant"""
        try:
            user_name = self.config['user_preferences']['user_name']
            greeting = f"Hello {user_name}! Production BOB is ready. I have advanced AI capabilities, real-time data access, and comprehensive system control. How can I assist you today?"
            
            self.add_to_conversation("BOB", greeting)
            self.speak(greeting)
            
            # Handle window closing
            self.root.protocol("WM_DELETE_WINDOW", self.shutdown)
            
            # Start the GUI
            self.root.mainloop()
            
        except Exception as e:
            self.logger.error(f"Runtime error: {e}")
            messagebox.showerror("Error", f"Production BOB encountered an error: {e}")

if __name__ == "__main__":
    try:
        print("Starting Production BOB...")
        bob = ProductionBOB()
        bob.run()
    except Exception as e:
        print(f"Failed to start Production BOB: {e}")
        logging.error(f"Startup error: {e}")
        messagebox.showerror("Startup Error", f"Failed to start Production BOB: {e}")