"""
Fixed Hello BOB - Improved Voice Recognition and Command Processing
Fixes issues with wake word detection and command execution
"""

import speech_recognition as sr
import pyttsx3
import threading
import time
import os
import subprocess
import webbrowser
import psutil
import json
import requests
from datetime import datetime
from openai import OpenAI

class FixedBOB:
    def __init__(self):
        # Load configuration
        self.load_config()
        
        # Initialize voice components
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts = pyttsx3.init()
        self.setup_voice()
        
        # Initialize AI
        self.setup_ai()
        
        # State management
        self.is_running = True
        self.is_listening = False
        self.conversation_history = []
        
        # Improved voice settings
        self.setup_improved_recognition()
        
        print("Fixed BOB initialized with improved voice handling")
    
    def load_config(self):
        """Load configuration"""
        try:
            if os.path.exists('bob_config.json'):
                with open('bob_config.json', 'r') as f:
                    self.config = json.load(f)
            else:
                self.config = {"user_preferences": {"user_name": "User", "wake_word": "hello bob"}}
        except Exception as e:
            print(f"Config error: {e}")
            self.config = {"user_preferences": {"user_name": "User", "wake_word": "hello bob"}}
    
    def setup_voice(self):
        """Setup improved voice system"""
        try:
            voices = self.tts.getProperty('voices')
            
            # Select best voice
            for voice in voices:
                if 'david' in voice.name.lower():
                    self.tts.setProperty('voice', voice.id)
                    print(f"Voice selected: {voice.name}")
                    break
            
            # Optimize voice settings
            self.tts.setProperty('rate', 170)  # Slightly slower for clarity
            self.tts.setProperty('volume', 1.0)  # Full volume
            
        except Exception as e:
            print(f"Voice setup error: {e}")
    
    def setup_improved_recognition(self):
        """Setup improved speech recognition"""
        try:
            # Calibrate microphone
            with self.microphone as source:
                print("Calibrating microphone for optimal recognition...")
                self.recognizer.adjust_for_ambient_noise(source, duration=3)
            
            # Optimized recognition settings
            self.recognizer.energy_threshold = 3000  # Lower threshold for better sensitivity
            self.recognizer.dynamic_energy_threshold = True
            self.recognizer.pause_threshold = 1.0  # Longer pause for complete phrases
            self.recognizer.phrase_threshold = 0.3
            self.recognizer.non_speaking_duration = 1.0
            
            print("✅ Voice recognition optimized!")
            
        except Exception as e:
            print(f"Recognition setup error: {e}")
    
    def setup_ai(self):
        """Setup AI integration"""
        try:
            api_key = self.config.get('api_keys', {}).get('openai_api_key')
            base_url = self.config.get('api_keys', {}).get('openrouter_base_url', 'https://openrouter.ai/api/v1')
            
            if api_key:
                self.openai_client = OpenAI(api_key=api_key, base_url=base_url)
                self.ai_enabled = True
                print("✅ AI integration enabled")
            else:
                self.ai_enabled = False
                print("⚠️ AI integration disabled - no API key")
                
        except Exception as e:
            self.ai_enabled = False
            print(f"AI setup error: {e}")
    
    def speak(self, text):
        """Improved text-to-speech"""
        print(f"BOB: {text}")
        
        def _speak():
            try:
                self.tts.say(text)
                self.tts.runAndWait()
            except Exception as e:
                print(f"Speech error: {e}")
        
        # Use threading to prevent blocking
        speech_thread = threading.Thread(target=_speak, daemon=True)
        speech_thread.start()
        speech_thread.join(timeout=10)  # Prevent hanging
    
    def listen_for_wake_word(self, timeout=3):
        """Improved wake word detection"""
        try:
            with self.microphone as source:
                # Listen with shorter timeout for responsiveness
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=4)
            
            # Recognize speech
            text = self.recognizer.recognize_google(audio, language='en-US').lower()
            print(f"Heard: '{text}'")
            
            # Check for wake word variations
            wake_words = ["hello bob", "hey bob", "hi bob", "bob"]
            for wake_word in wake_words:
                if wake_word in text:
                    print(f"✅ Wake word detected: '{wake_word}'")
                    return True
            
            return False
            
        except sr.WaitTimeoutError:
            return False
        except sr.UnknownValueError:
            return False
        except sr.RequestError as e:
            print(f"Recognition error: {e}")
            return False
        except Exception as e:
            print(f"Wake word error: {e}")
            return False
    
    def listen_for_command(self, timeout=8):
        """Improved command listening"""
        try:
            print("🎤 Listening for your command...")
            
            with self.microphone as source:
                # Listen with longer timeout for commands
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=12)
            
            print("🔄 Processing your command...")
            
            # Recognize speech with better error handling
            text = self.recognizer.recognize_google(audio, language='en-US')
            print(f"✅ Command received: '{text}'")
            
            return text
            
        except sr.WaitTimeoutError:
            self.speak("I didn't hear anything. Please try again.")
            return None
        except sr.UnknownValueError:
            self.speak("Sorry, I couldn't understand that. Could you repeat it more clearly?")
            return None
        except sr.RequestError as e:
            print(f"Recognition service error: {e}")
            self.speak("I'm having trouble with speech recognition. Please check your internet connection.")
            return None
        except Exception as e:
            print(f"Command listening error: {e}")
            self.speak("I encountered an error while listening. Let me try again.")
            return None
    
    def process_command(self, command):
        """Improved command processing with better matching"""
        if not command:
            return
        
        command_lower = command.lower().strip()
        print(f"Processing command: '{command_lower}'")
        
        # Time commands
        if any(word in command_lower for word in ["time", "clock", "what time"]):
            current_time = datetime.now().strftime("%I:%M %p")
            response = f"The current time is {current_time}"
            self.speak(response)
            return
        
        # Date commands
        if any(word in command_lower for word in ["date", "today", "what day"]):
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            response = f"Today is {current_date}"
            self.speak(response)
            return
        
        # Application commands
        if "calculator" in command_lower or "calc" in command_lower:
            try:
                subprocess.Popen("calc.exe")
                self.speak("Opening calculator")
            except Exception as e:
                self.speak(f"Sorry, I couldn't open calculator: {e}")
            return
        
        if "notepad" in command_lower:
            try:
                subprocess.Popen("notepad.exe")
                self.speak("Opening notepad")
            except Exception as e:
                self.speak(f"Sorry, I couldn't open notepad: {e}")
            return
        
        if any(word in command_lower for word in ["browser", "chrome", "internet", "web"]):
            try:
                webbrowser.open("https://www.google.com")
                self.speak("Opening web browser")
            except Exception as e:
                self.speak(f"Sorry, I couldn't open browser: {e}")
            return
        
        # Search commands
        if "search" in command_lower:
            try:
                # Extract search term
                if "for" in command_lower:
                    search_term = command_lower.split("for", 1)[1].strip()
                elif "search" in command_lower:
                    search_term = command_lower.replace("search", "").strip()
                else:
                    search_term = "hello world"
                
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
                self.speak(f"Searching for {search_term}")
            except Exception as e:
                self.speak(f"Sorry, I couldn't perform the search: {e}")
            return
        
        # System commands
        if any(word in command_lower for word in ["system info", "system status", "computer info"]):
            try:
                cpu = psutil.cpu_percent(interval=1)
                memory = psutil.virtual_memory()
                response = f"System status: CPU usage is {cpu}%, Memory usage is {memory.percent}%"
                self.speak(response)
            except Exception as e:
                self.speak(f"Sorry, I couldn't get system information: {e}")
            return
        
        # Volume commands
        if "volume up" in command_lower:
            try:
                import pyautogui
                for _ in range(3):
                    pyautogui.press('volumeup')
                self.speak("Volume increased")
            except Exception as e:
                self.speak(f"Sorry, I couldn't change volume: {e}")
            return
        
        if "volume down" in command_lower:
            try:
                import pyautogui
                for _ in range(3):
                    pyautogui.press('volumedown')
                self.speak("Volume decreased")
            except Exception as e:
                self.speak(f"Sorry, I couldn't change volume: {e}")
            return
        
        # Weather commands
        if "weather" in command_lower:
            weather_response = self.get_weather()
            self.speak(weather_response)
            return
        
        # News commands
        if "news" in command_lower:
            news_response = self.get_news()
            self.speak(news_response)
            return
        
        # AI conversation commands
        if any(word in command_lower for word in ["how are you", "hello", "hi", "hey", "what's up"]):
            if self.ai_enabled:
                ai_response = self.get_ai_response(command)
                self.speak(ai_response)
            else:
                responses = [
                    "Hello! I'm BOB, your voice assistant. How can I help you?",
                    "Hi there! I'm doing great and ready to assist you.",
                    "Hello! What can I do for you today?"
                ]
                import random
                self.speak(random.choice(responses))
            return
        
        # Help commands
        if any(word in command_lower for word in ["help", "what can you do", "commands"]):
            help_text = """I can help you with many things! Here are some examples:
            Say 'what time is it' for the current time.
            Say 'open calculator' to launch calculator.
            Say 'search for something' to search the web.
            Say 'system info' for computer status.
            Say 'weather' for weather information.
            Say 'news' for latest headlines.
            Just speak naturally and I'll try to help!"""
            self.speak(help_text)
            return
        
        # Exit commands
        if any(word in command_lower for word in ["exit", "quit", "goodbye", "stop", "bye"]):
            self.is_running = False
            self.speak("Goodbye! It was nice talking with you.")
            return
        
        # AI fallback for unrecognized commands
        if self.ai_enabled:
            try:
                ai_response = self.get_ai_response(command)
                self.speak(ai_response)
            except Exception as e:
                print(f"AI response error: {e}")
                self.speak("I understand you said something, but I'm not sure how to help with that specific request. Try asking me about time, weather, or to open applications.")
        else:
            self.speak("I understand you said something, but I'm not sure how to help with that. Try saying 'help' to see what I can do.")
    
    def get_weather(self):
        """Get weather information"""
        try:
            api_key = self.config.get('api_keys', {}).get('weather_api_key')
            if not api_key:
                return "Weather information requires API configuration. Please set up your weather API key."
            
            url = "http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': 'London',  # Default city
                'appid': api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            
            return f"Current weather in London: {temp} degrees Celsius, {desc}"
            
        except Exception as e:
            return f"Sorry, I couldn't get weather information: {e}"
    
    def get_news(self):
        """Get news headlines"""
        try:
            api_key = self.config.get('api_keys', {}).get('news_api_key')
            if not api_key:
                return "News requires API configuration. Please set up your news API key."
            
            url = "https://newsapi.org/v2/top-headlines"
            params = {
                'apiKey': api_key,
                'country': 'us',
                'pageSize': 2
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            if data['status'] == 'ok' and data.get('articles'):
                headlines = [article['title'] for article in data['articles'][:2]]
                return f"Latest news: {'. '.join(headlines)}"
            else:
                return "No news available at the moment"
                
        except Exception as e:
            return f"Sorry, I couldn't get news: {e}"
    
    def get_ai_response(self, user_input):
        """Get AI response"""
        try:
            response = self.openai_client.chat.completions.create(
                model="openai/gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are BOB, a helpful voice assistant. Keep responses concise and friendly."},
                    {"role": "user", "content": user_input}
                ],
                max_tokens=100,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"AI error: {e}")
            return "I'm having trouble with my AI capabilities right now, but I can still help with basic commands."
    
    def run_interactive_mode(self):
        """Run interactive voice mode"""
        user_name = self.config.get('user_preferences', {}).get('user_name', 'User')
        
        print(f"\n🤖 Fixed BOB is ready!")
        print("=" * 40)
        print("💡 Tips for better recognition:")
        print("1. Speak clearly and at normal pace")
        print("2. Say 'Hello BOB' or 'Hey BOB' to wake me up")
        print("3. Wait for my response before speaking again")
        print("4. Use simple, direct commands")
        print("=" * 40)
        
        self.speak(f"Hello {user_name}! Fixed BOB is ready with improved voice recognition. Say 'Hello BOB' to get my attention, or say 'help' to see what I can do.")
        
        consecutive_failures = 0
        
        while self.is_running:
            try:
                # Listen for wake word
                if self.listen_for_wake_word():
                    # Wake word detected
                    responses = [
                        "Yes, I'm listening. What can I do for you?",
                        "Hello! How can I help you?",
                        "I'm here! What do you need?"
                    ]
                    import random
                    self.speak(random.choice(responses))
                    
                    # Listen for command
                    command = self.listen_for_command()
                    if command:
                        self.process_command(command)
                        consecutive_failures = 0
                    else:
                        consecutive_failures += 1
                
                # Handle too many failures
                if consecutive_failures >= 3:
                    self.speak("I'm having trouble understanding. Please speak clearly and make sure your microphone is working.")
                    consecutive_failures = 0
                
                time.sleep(0.1)  # Small delay to prevent excessive CPU usage
                
            except KeyboardInterrupt:
                print("\nShutdown requested by user")
                break
            except Exception as e:
                print(f"Main loop error: {e}")
                time.sleep(1)
        
        self.speak("Fixed BOB is shutting down. Goodbye!")
        print("👋 Fixed BOB has stopped.")

if __name__ == "__main__":
    try:
        print("Starting Fixed BOB with improved voice recognition...")
        bob = FixedBOB()
        bob.run_interactive_mode()
    except Exception as e:
        print(f"Failed to start Fixed BOB: {e}")
        print("\nTroubleshooting:")
        print("1. Check microphone connection and permissions")
        print("2. Ensure internet connection for speech recognition")
        print("3. Try running as administrator")
        print("4. Make sure all packages are installed")