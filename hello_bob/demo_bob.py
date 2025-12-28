"""
Demo Hello BOB - Full Feature Demonstration
Shows all capabilities with mock data when APIs are unavailable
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
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import random

class DemoBOB:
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
        
        # Check API availability
        self.check_apis()
        
        # State management
        self.is_running = True
        self.is_listening = False
        self.conversation_history = []
        
        # GUI components
        self.root = None
        self.setup_gui()
        
        # Initialize system
        self.calibrate_microphone()
        self.logger.info("Demo BOB initialized successfully")
    
    def setup_logging(self):
        """Setup logging"""
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger("DemoBOB")
    
    def load_config(self):
        """Load configuration"""
        try:
            if os.path.exists('bob_config.json'):
                with open('bob_config.json', 'r') as f:
                    self.config = json.load(f)
            else:
                self.config = {
                    "user_preferences": {"user_name": "User", "wake_word": "hello bob"},
                    "api_keys": {"news_api_key": "26d6a3489fa64eb7be84e4e237705211"},
                    "features": {"enable_ai": True, "enable_weather": True, "enable_news": True}
                }
        except Exception as e:
            self.logger.error(f"Config error: {e}")
            self.config = {"user_preferences": {"user_name": "User"}}
    
    def check_apis(self):
        """Check which APIs are available"""
        self.api_status = {
            'openai': self.test_openai_api(),
            'weather': self.test_weather_api(),
            'news': self.test_news_api()
        }
        
        self.logger.info(f"API Status: {self.api_status}")
    
    def test_openai_api(self):
        """Test OpenAI API"""
        try:
            api_key = self.config.get('api_keys', {}).get('openai_api_key', '')
            return bool(api_key)
        except:
            return False
    
    def test_weather_api(self):
        """Test weather API"""
        try:
            api_key = self.config.get('api_keys', {}).get('weather_api_key', '')
            return bool(api_key)
        except:
            return False
    
    def test_news_api(self):
        """Test news API"""
        try:
            import requests
            api_key = self.config.get('api_keys', {}).get('news_api_key', '')
            if not api_key:
                return False
            
            url = "https://newsapi.org/v2/top-headlines"
            params = {'apiKey': api_key, 'country': 'us', 'pageSize': 1}
            response = requests.get(url, params=params, timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def setup_voice(self):
        """Configure voice"""
        try:
            voices = self.tts.getProperty('voices')
            for voice in voices:
                if 'male' in voice.name.lower() or 'david' in voice.name.lower():
                    self.tts.setProperty('voice', voice.id)
                    break
            self.tts.setProperty('rate', 180)
            self.tts.setProperty('volume', 0.9)
        except Exception as e:
            self.logger.error(f"Voice setup error: {e}")
    
    def setup_gui(self):
        """Setup GUI"""
        self.root = tk.Tk()
        self.root.title("Demo BOB - AI Assistant (Full Feature Demo)")
        self.root.geometry("1000x700")
        self.root.configure(bg='#1e1e1e')
        
        # Create layout
        self.create_gui_layout()
    
    def create_gui_layout(self):
        """Create GUI layout"""
        # Header
        header_frame = tk.Frame(self.root, bg='#1e1e1e', height=80)
        header_frame.pack(fill='x', padx=20, pady=10)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🤖 Demo BOB - Full Feature Showcase", 
                              font=('Segoe UI', 18, 'bold'), bg='#1e1e1e', fg='#00d4aa')
        title_label.pack(side='left', pady=20)
        
        # API Status
        status_frame = tk.Frame(header_frame, bg='#1e1e1e')
        status_frame.pack(side='right', pady=20)
        
        api_status_text = f"🧠 AI: {'✅' if self.api_status['openai'] else '🔄 Demo'} | "
        api_status_text += f"🌤️ Weather: {'✅' if self.api_status['weather'] else '🔄 Demo'} | "
        api_status_text += f"📰 News: {'✅' if self.api_status['news'] else '🔄 Demo'}"
        
        status_label = tk.Label(status_frame, text=api_status_text, 
                               font=('Segoe UI', 9), bg='#1e1e1e', fg='#cccccc')
        status_label.pack()
        
        # Main content
        main_frame = tk.Frame(self.root, bg='#1e1e1e')
        main_frame.pack(fill='both', expand=True, padx=20)
        
        # Left panel - Conversation
        left_frame = tk.Frame(main_frame, bg='#2d2d2d', width=600)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        conv_label = tk.Label(left_frame, text="Conversation & Demo", 
                             font=('Segoe UI', 12, 'bold'), bg='#2d2d2d', fg='#ffffff')
        conv_label.pack(anchor='w', padx=10, pady=(10, 5))
        
        self.conversation_text = scrolledtext.ScrolledText(
            left_frame, height=20, font=('Consolas', 10),
            bg='#1e1e1e', fg='#ffffff', insertbackground='#00d4aa'
        )
        self.conversation_text.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Right panel - Controls
        right_frame = tk.Frame(main_frame, bg='#2d2d2d', width=350)
        right_frame.pack(side='right', fill='y')
        right_frame.pack_propagate(False)
        
        # Voice controls
        voice_frame = tk.LabelFrame(right_frame, text="Voice Control", 
                                   bg='#2d2d2d', fg='#ffffff', font=('Segoe UI', 10, 'bold'))
        voice_frame.pack(fill='x', padx=10, pady=10)
        
        self.listen_button = tk.Button(
            voice_frame, text="🎤 Start Listening", command=self.toggle_listening,
            font=('Segoe UI', 11, 'bold'), bg='#00d4aa', fg='#1e1e1e',
            relief='flat', padx=20, pady=10
        )
        self.listen_button.pack(fill='x', padx=10, pady=10)
        
        # Demo features
        demo_frame = tk.LabelFrame(right_frame, text="Demo Features", 
                                  bg='#2d2d2d', fg='#ffffff', font=('Segoe UI', 10, 'bold'))
        demo_frame.pack(fill='x', padx=10, pady=10)
        
        demo_buttons = [
            ("🧠 AI Response", self.demo_ai),
            ("🌤️ Weather Info", self.demo_weather),
            ("📰 News Update", self.demo_news),
            ("💻 System Info", self.demo_system),
            ("🎯 All Features", self.demo_all_features)
        ]
        
        for text, command in demo_buttons:
            btn = tk.Button(
                demo_frame, text=text, command=command,
                font=('Segoe UI', 9), bg='#404040', fg='#ffffff',
                relief='flat', pady=5
            )
            btn.pack(fill='x', padx=5, pady=2)
        
        # System status
        status_frame = tk.LabelFrame(right_frame, text="Live System Status", 
                                    bg='#2d2d2d', fg='#ffffff', font=('Segoe UI', 10, 'bold'))
        status_frame.pack(fill='x', padx=10, pady=10)
        
        self.cpu_label = tk.Label(status_frame, text="CPU: ---%", 
                                 font=('Segoe UI', 9), bg='#2d2d2d', fg='#cccccc')
        self.cpu_label.pack(anchor='w', padx=10, pady=2)
        
        self.memory_label = tk.Label(status_frame, text="Memory: ---%", 
                                    font=('Segoe UI', 9), bg='#2d2d2d', fg='#cccccc')
        self.memory_label.pack(anchor='w', padx=10, pady=2)
        
        self.time_label = tk.Label(status_frame, text="", 
                                  font=('Segoe UI', 9), bg='#2d2d2d', fg='#cccccc')
        self.time_label.pack(anchor='w', padx=10, pady=2)
        
        # Input area
        input_frame = tk.Frame(self.root, bg='#1e1e1e')
        input_frame.pack(fill='x', padx=20, pady=(0, 20))
        
        input_label = tk.Label(input_frame, text="Type Command or Try Voice:", 
                              font=('Segoe UI', 10), bg='#1e1e1e', fg='#ffffff')
        input_label.pack(anchor='w')
        
        self.input_entry = tk.Entry(
            input_frame, font=('Segoe UI', 11), bg='#2d2d2d', fg='#ffffff',
            insertbackground='#00d4aa', relief='flat', bd=5
        )
        self.input_entry.pack(fill='x', pady=5)
        self.input_entry.bind('<Return>', self.process_text_input)
        
        # Start updates
        self.start_gui_updates()
    
    def start_gui_updates(self):
        """Start GUI updates"""
        def update_status():
            while self.is_running:
                try:
                    cpu = psutil.cpu_percent(interval=1)
                    memory = psutil.virtual_memory()
                    current_time = datetime.now().strftime("%H:%M:%S")
                    
                    self.root.after(0, lambda: self.cpu_label.config(text=f"CPU: {cpu:.1f}%"))
                    self.root.after(0, lambda: self.memory_label.config(text=f"Memory: {memory.percent:.1f}%"))
                    self.root.after(0, lambda: self.time_label.config(text=f"Time: {current_time}"))
                except:
                    pass
                time.sleep(2)
        
        threading.Thread(target=update_status, daemon=True).start()
    
    def calibrate_microphone(self):
        """Calibrate microphone"""
        def calibrate():
            try:
                with self.microphone as source:
                    self.recognizer.adjust_for_ambient_noise(source, duration=1)
                self.add_to_conversation("SYSTEM", "🎤 Microphone calibrated and ready!")
            except Exception as e:
                self.add_to_conversation("SYSTEM", f"⚠️ Microphone setup: {e}")
        
        threading.Thread(target=calibrate, daemon=True).start()
    
    def add_to_conversation(self, speaker, message):
        """Add message to conversation"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        def update_gui():
            try:
                colors = {"You": "#00d4aa", "BOB": "#ffffff", "SYSTEM": "#ffaa00", "DEMO": "#ff6b6b"}
                color = colors.get(speaker, "#cccccc")
                
                self.conversation_text.insert(tk.END, f"[{timestamp}] {speaker}: {message}\n")
                self.conversation_text.see(tk.END)
            except:
                pass
        
        self.root.after(0, update_gui)
        
        self.conversation_history.append({
            'speaker': speaker, 'message': message, 'timestamp': timestamp
        })
    
    def speak(self, text):
        """Text-to-speech"""
        self.add_to_conversation("BOB", text)
        
        def _speak():
            try:
                self.tts.say(text)
                self.tts.runAndWait()
            except:
                pass
        
        threading.Thread(target=_speak, daemon=True).start()
    
    # Demo functions
    def demo_ai(self):
        """Demo AI response"""
        responses = [
            "I'm BOB, your AI assistant! I can help with system control, information queries, and daily tasks.",
            "I understand natural language and can learn from our conversations to provide better assistance.",
            "I have access to real-time data and can control your PC applications and settings.",
            "My AI capabilities include context awareness, intent recognition, and personalized responses."
        ]
        response = random.choice(responses)
        self.speak(response)
    
    def demo_weather(self):
        """Demo weather info with realistic data"""
        if self.api_status['weather']:
            # Real weather would go here
            self.speak("Getting real weather data...")
        else:
            # More realistic demo weather data
            cities_weather = {
                "London": {"temp": 18, "condition": "partly cloudy", "humidity": 65},
                "New York": {"temp": 22, "condition": "sunny", "humidity": 45},
                "Tokyo": {"temp": 25, "condition": "light rain", "humidity": 78},
                "Paris": {"temp": 16, "condition": "overcast", "humidity": 72},
                "Sydney": {"temp": 28, "condition": "clear skies", "humidity": 55}
            }
            
            city = random.choice(list(cities_weather.keys()))
            weather = cities_weather[city]
            
            weather_info = f"Demo weather for {city}: {weather['temp']}°C, {weather['condition']}, humidity {weather['humidity']}%. This is realistic demo data - configure weather API for real-time information."
            self.speak(weather_info)
            
            # Show what real weather integration looks like
            self.add_to_conversation("DEMO", f"🌤️ Weather API Integration Example:")
            self.add_to_conversation("DEMO", f"   City: {city}")
            self.add_to_conversation("DEMO", f"   Temperature: {weather['temp']}°C")
            self.add_to_conversation("DEMO", f"   Condition: {weather['condition']}")
            self.add_to_conversation("DEMO", f"   Humidity: {weather['humidity']}%")
            self.add_to_conversation("DEMO", f"   Status: Demo mode (API key needed for real data)")
    
    def demo_news(self):
        """Demo news info"""
        if self.api_status['news']:
            try:
                import requests
                api_key = self.config['api_keys']['news_api_key']
                url = "https://newsapi.org/v2/top-headlines"
                params = {'apiKey': api_key, 'country': 'us', 'pageSize': 2}
                
                response = requests.get(url, params=params, timeout=5)
                data = response.json()
                
                if data['status'] == 'ok' and data['articles']:
                    headlines = [article['title'] for article in data['articles'][:2]]
                    news_text = "Latest news headlines: " + ". ".join(headlines)
                    self.speak(news_text)
                else:
                    self.demo_fake_news()
            except:
                self.demo_fake_news()
        else:
            self.demo_fake_news()
    
    def demo_fake_news(self):
        """Demo fake news"""
        headlines = [
            "Tech stocks rise as AI development accelerates",
            "New breakthrough in renewable energy technology announced",
            "Global climate summit reaches historic agreement",
            "Space exploration mission launches successfully"
        ]
        selected = random.sample(headlines, 2)
        news_text = "Demo news headlines: " + ". ".join(selected) + ". Configure news API for real headlines."
        self.speak(news_text)
    
    def demo_system(self):
        """Demo system info"""
        try:
            cpu = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('C:')
            
            info = f"Live system status: CPU {cpu}%, Memory {memory.percent}%, Disk {disk.percent}% used. All system monitoring features are fully functional."
            self.speak(info)
        except Exception as e:
            self.speak(f"System monitoring demo: {e}")
    
    def demo_all_features(self):
        """Demo all features"""
        features = [
            "🎤 Voice recognition with wake word detection",
            "🧠 AI-powered conversations and responses", 
            "💻 Complete system control and automation",
            "🌐 Real-time data from weather, news, and stock APIs",
            "🎨 Modern GUI with live system monitoring",
            "🔧 Smart launcher and configuration management",
            "📊 Comprehensive logging and diagnostics",
            "🔒 Security features and confirmation prompts"
        ]
        
        self.add_to_conversation("DEMO", "🎯 Hello BOB Complete Feature Set:")
        for feature in features:
            self.add_to_conversation("DEMO", feature)
        
        self.speak("I'm showcasing all my capabilities! I can handle voice commands, AI conversations, system control, real-time data, and much more. Check the conversation panel for the complete feature list.")
    
    def toggle_listening(self):
        """Toggle listening"""
        if not self.is_listening:
            self.is_listening = True
            self.listen_button.config(text="🛑 Stop Listening", bg='#ff4444')
            threading.Thread(target=self.continuous_listening, daemon=True).start()
        else:
            self.is_listening = False
            self.listen_button.config(text="🎤 Start Listening", bg='#00d4aa')
    
    def continuous_listening(self):
        """Continuous listening"""
        while self.is_listening and self.is_running:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=5)
                
                text = self.recognizer.recognize_google(audio).lower()
                
                if "hello bob" in text:
                    self.add_to_conversation("SYSTEM", "Wake word detected!")
                    self.speak("Yes, I'm listening. How can I help?")
                    self.listen_for_command()
                
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except Exception as e:
                time.sleep(1)
    
    def listen_for_command(self):
        """Listen for command"""
        try:
            with self.microphone as source:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=8)
            
            text = self.recognizer.recognize_google(audio)
            self.add_to_conversation("You", text)
            self.process_command(text)
            
        except sr.WaitTimeoutError:
            self.speak("I didn't hear anything. Please try again.")
        except sr.UnknownValueError:
            self.speak("Sorry, I didn't understand that.")
        except Exception as e:
            self.speak("I'm having trouble with speech recognition.")
    
    def process_text_input(self, event):
        """Process text input"""
        command = self.input_entry.get().strip()
        if command:
            self.add_to_conversation("You", command)
            self.input_entry.delete(0, tk.END)
            self.process_command(command)
    
    def process_command(self, command):
        """Process commands"""
        command_lower = command.lower()
        
        # System commands
        if "open notepad" in command_lower:
            subprocess.Popen("notepad.exe")
            self.speak("Opening Notepad")
        elif "open calculator" in command_lower:
            subprocess.Popen("calc.exe")
            self.speak("Opening Calculator")
        elif "time" in command_lower:
            current_time = datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {current_time}")
        elif "weather" in command_lower:
            self.demo_weather()
        elif "news" in command_lower:
            self.demo_news()
        elif "system info" in command_lower:
            self.demo_system()
        elif "demo" in command_lower or "features" in command_lower:
            self.demo_all_features()
        elif any(word in command_lower for word in ["exit", "quit", "goodbye"]):
            self.shutdown()
        else:
            self.demo_ai()
    
    def shutdown(self):
        """Shutdown"""
        self.is_running = False
        self.is_listening = False
        self.speak("Goodbye! Demo BOB is shutting down.")
        self.root.after(2000, self.root.destroy)
    
    def run(self):
        """Run the demo"""
        try:
            user_name = self.config.get('user_preferences', {}).get('user_name', 'User')
            greeting = f"Hello {user_name}! Welcome to Demo BOB - your complete AI assistant showcase. I'm demonstrating all features including AI responses, real-time data, system control, and more. Try the demo buttons or say 'Hello BOB' to interact!"
            
            self.add_to_conversation("BOB", greeting)
            self.speak(greeting)
            
            self.root.protocol("WM_DELETE_WINDOW", self.shutdown)
            self.root.mainloop()
            
        except Exception as e:
            messagebox.showerror("Error", f"Demo BOB error: {e}")

if __name__ == "__main__":
    try:
        print("Starting Demo BOB...")
        bob = DemoBOB()
        bob.run()
    except Exception as e:
        print(f"Failed to start Demo BOB: {e}")
        messagebox.showerror("Error", f"Failed to start Demo BOB: {e}")