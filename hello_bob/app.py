"""
Hello BOB - Simple Voice Assistant
A minimal implementation to get started quickly
"""

import speech_recognition as sr
import pyttsx3
import threading
import time
import os
import subprocess
import webbrowser
from datetime import datetime

class HelloBOB:
    def __init__(self):
        # Initialize components
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts = pyttsx3.init()
        self.setup_voice()
        self.is_running = True
        
        print("Hello BOB is initializing...")
        self.calibrate_microphone()
        
    def setup_voice(self):
        """Configure text-to-speech"""
        voices = self.tts.getProperty('voices')
        # Try to set a male voice
        for voice in voices:
            if 'male' in voice.name.lower():
                self.tts.setProperty('voice', voice.id)
                break
        
        self.tts.setProperty('rate', 180)
        self.tts.setProperty('volume', 0.9)
    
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
    
    def process_command(self, command):
        """Process voice commands"""
        if not command or command in ["unclear", "error"]:
            return "I didn't catch that. Could you repeat?"
        
        # Basic commands
        if "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}"
        
        elif "date" in command:
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            return f"Today is {current_date}"
        
        elif "open notepad" in command:
            subprocess.Popen("notepad.exe")
            return "Opening Notepad"
        
        elif "open calculator" in command:
            subprocess.Popen("calc.exe")
            return "Opening Calculator"
        
        elif "open browser" in command or "open chrome" in command:
            webbrowser.open("https://www.google.com")
            return "Opening browser"
        
        elif "search" in command and "for" in command:
            # Extract search term
            search_term = command.split("for", 1)[1].strip()
            webbrowser.open(f"https://www.google.com/search?q={search_term}")
            return f"Searching for {search_term}"
        
        elif "shutdown" in command:
            return "Shutdown command requires confirmation. Say 'confirm shutdown' to proceed."
        
        elif "stop" in command or "exit" in command or "goodbye" in command:
            self.is_running = False
            return "Goodbye! BOB is shutting down."
        
        else:
            return "I understand you said something, but I'm not sure how to help with that yet. I'm still learning!"
    
    def run(self):
        """Main loop"""
        self.speak("Hello! I'm BOB, your personal assistant. Say 'Hello BOB' to get my attention.")
        
        while self.is_running:
            try:
                # Listen for wake word
                command = self.listen(timeout=2)
                
                if command and "hello bob" in command:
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
        
        self.speak("BOB is now offline. Goodbye!")

if __name__ == "__main__":
    try:
        bob = HelloBOB()
        bob.run()
    except Exception as e:
        print(f"Failed to start BOB: {e}")
        print("Make sure you have installed: pip install speechrecognition pyttsx3 pyaudio")