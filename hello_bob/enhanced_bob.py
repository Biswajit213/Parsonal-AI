"""
Enhanced Hello BOB with OpenAI Integration
Run this version after setting up your OpenAI API key in config.py
"""

import speech_recognition as sr
import pyttsx3
import openai
import threading
import time
import os
import subprocess
import webbrowser
import requests
from datetime import datetime
import config

class EnhancedBOB:
    def __init__(self):
        # Initialize components
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts = pyttsx3.init()
        self.setup_voice()
        self.setup_openai()
        self.is_running = True
        self.conversation_history = []
        
        print("Enhanced BOB is initializing...")
        self.calibrate_microphone()
        
    def setup_voice(self):
        """Configure text-to-speech"""
        voices = self.tts.getProperty('voices')
        for voice in voices:
            if 'male' in voice.name.lower():
                self.tts.setProperty('voice', voice.id)
                break
        
        self.tts.setProperty('rate', config.VOICE_RATE)
        self.tts.setProperty('volume', config.VOICE_VOLUME)
    
    def setup_openai(self):
        """Initialize OpenAI via OpenRouter"""
        if config.OPENAI_API_KEY:
            try:
                from openai import OpenAI
                self.openai_client = OpenAI(
                    api_key=config.OPENAI_API_KEY,
                    base_url=config.OPENAI_BASE_URL
                )
                self.ai_enabled = True
                print("OpenAI integration enabled via OpenRouter")
            except Exception as e:
                self.ai_enabled = False
                print(f"OpenAI setup error: {e}")
        else:
            self.ai_enabled = False
            print("OpenAI API key not found - running in basic mode")
    
    def calibrate_microphone(self):
        """Adjust for ambient noise"""
        print("Calibrating microphone...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Ready to listen!")
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"BOB: {text}")
        self.tts.say(text)
        self.tts.runAndWait()
    
    def listen(self, timeout=5):
        """Listen for voice input"""
        try:
            with self.microphone as source:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
            
            text = self.recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.lower()
            
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return "unclear"
        except sr.RequestError:
            return "error"
    
    def get_ai_response(self, user_input):
        """Get response from OpenAI"""
        if not self.ai_enabled:
            return self.get_basic_response(user_input)
        
        try:
            # Add context about BOB's capabilities
            system_prompt = """You are BOB, a helpful personal AI assistant. You can:
            - Control PC applications and system functions
            - Provide real-time information
            - Help with daily tasks
            - Answer questions conversationally
            
            Keep responses concise and friendly. If asked to perform system actions, 
            acknowledge the request and mention you're executing it."""
            
            # Prepare conversation history
            messages = [{"role": "system", "content": system_prompt}]
            
            # Add recent history (last 6 messages)
            for msg in self.conversation_history[-6:]:
                messages.append(msg)
            
            # Add current user input
            messages.append({"role": "user", "content": user_input})
            
            # Get AI response via OpenRouter
            response = self.openai_client.chat.completions.create(
                model=config.OPENAI_MODEL,  # openai/gpt-3.5-turbo
                messages=messages,
                max_tokens=config.MAX_TOKENS,
                temperature=0.7
            )
            
            ai_response = response.choices[0].message.content
            
            # Update conversation history
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "assistant", "content": ai_response})
            
            return ai_response
            
        except Exception as e:
            print(f"AI Error: {e}")
            return self.get_basic_response(user_input)
    
    def get_basic_response(self, command):
        """Fallback responses when AI is not available"""
        if "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}"
        
        elif "date" in command:
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            return f"Today is {current_date}"
        
        elif "weather" in command:
            return "Weather information requires API setup. Check config.py"
        
        elif "news" in command:
            return "News updates require API setup. Check config.py"
        
        else:
            return "I understand, but I need OpenAI integration for more complex responses."
    
    def execute_system_command(self, command):
        """Execute system-level commands"""
        try:
            if "open notepad" in command:
                subprocess.Popen("notepad.exe")
                return "Opening Notepad"
            
            elif "open calculator" in command:
                subprocess.Popen("calc.exe")
                return "Opening Calculator"
            
            elif "open browser" in command or "open chrome" in command:
                webbrowser.open("https://www.google.com")
                return "Opening browser"
            
            elif "search" in command and "for" in command:
                search_term = command.split("for", 1)[1].strip()
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
                return f"Searching for {search_term}"
            
            elif "volume up" in command:
                # This would require additional libraries for volume control
                return "Volume control feature coming soon"
            
            elif "take screenshot" in command:
                return "Screenshot feature coming soon"
            
            elif "shutdown" in command:
                if config.REQUIRE_CONFIRMATION:
                    return "Shutdown requires confirmation. Say 'confirm shutdown' to proceed."
                else:
                    os.system("shutdown /s /t 1")
                    return "Shutting down system"
            
            return None  # No system command found
            
        except Exception as e:
            return f"Error executing command: {str(e)}"
    
    def get_weather(self, city=None):
        """Get weather information"""
        if not config.WEATHER_API_KEY:
            return "Weather API key not configured"
        
        try:
            city = city or config.DEFAULT_CITY
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': config.WEATHER_API_KEY,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            
            return f"Weather in {city}: {temp}°C, {desc}"
            
        except Exception as e:
            return f"Weather service error: {str(e)}"
    
    def process_command(self, command):
        """Process voice commands with AI and system integration"""
        if not command or command in ["unclear", "error"]:
            return "I didn't catch that. Could you repeat?"
        
        # Check for system commands first
        system_response = self.execute_system_command(command)
        if system_response:
            return system_response
        
        # Check for weather request
        if "weather" in command:
            return self.get_weather()
        
        # Check for exit commands
        if any(word in command for word in ["stop", "exit", "goodbye", "quit"]):
            self.is_running = False
            return "Goodbye! BOB is shutting down."
        
        # Use AI for general responses
        return self.get_ai_response(command)
    
    def run(self):
        """Main loop"""
        greeting = "Hello! I'm BOB, your enhanced AI assistant. "
        if self.ai_enabled:
            greeting += "I'm powered by OpenAI and ready for complex conversations. "
        greeting += "Say 'Hello BOB' to get my attention."
        
        self.speak(greeting)
        
        while self.is_running:
            try:
                # Listen for wake word
                command = self.listen(timeout=2)
                
                if command and config.WAKE_WORD in command:
                    self.speak("Yes, how can I help you?")
                    
                    # Listen for actual command
                    user_command = self.listen(timeout=8)
                    if user_command:
                        response = self.process_command(user_command)
                        self.speak(response)
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(1)
        
        self.speak("Enhanced BOB is now offline. Goodbye!")

if __name__ == "__main__":
    try:
        bob = EnhancedBOB()
        bob.run()
    except Exception as e:
        print(f"Failed to start Enhanced BOB: {e}")
        print("Make sure you have:")
        print("1. Installed all requirements: pip install -r requirements.txt")
        print("2. Set up your OpenAI API key in config.py")
        print("3. Configured your microphone properly")