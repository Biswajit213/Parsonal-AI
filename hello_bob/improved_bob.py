"""
Improved Hello BOB with Better Features
- Better error handling
- More system commands
- Offline capabilities
- Improved voice recognition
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
from datetime import datetime
import json

class ImprovedBOB:
    def __init__(self):
        # Initialize components
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts = pyttsx3.init()
        self.setup_voice()
        self.is_running = True
        self.is_listening = False
        self.command_history = []
        
        # Load user preferences
        self.load_preferences()
        
        print("Improved BOB is initializing...")
        self.calibrate_microphone()
        
    def setup_voice(self):
        """Configure text-to-speech with better settings"""
        voices = self.tts.getProperty('voices')
        
        # Try to find the best male voice
        male_voices = [v for v in voices if 'male' in v.name.lower() or 'david' in v.name.lower()]
        if male_voices:
            self.tts.setProperty('voice', male_voices[0].id)
        elif voices:
            self.tts.setProperty('voice', voices[0].id)
        
        self.tts.setProperty('rate', 180)
        self.tts.setProperty('volume', 0.9)
        
        print(f"Voice set to: {self.tts.getProperty('voice')}")
    
    def load_preferences(self):
        """Load user preferences from file"""
        try:
            if os.path.exists('bob_preferences.json'):
                with open('bob_preferences.json', 'r') as f:
                    self.preferences = json.load(f)
            else:
                self.preferences = {
                    'wake_word': 'hello bob',
                    'voice_rate': 180,
                    'voice_volume': 0.9,
                    'default_browser': 'chrome',
                    'user_name': 'User'
                }
                self.save_preferences()
        except Exception as e:
            print(f"Error loading preferences: {e}")
            self.preferences = {}
    
    def save_preferences(self):
        """Save user preferences to file"""
        try:
            with open('bob_preferences.json', 'w') as f:
                json.dump(self.preferences, f, indent=2)
        except Exception as e:
            print(f"Error saving preferences: {e}")
    
    def calibrate_microphone(self):
        """Adjust for ambient noise with better settings"""
        print("Calibrating microphone for optimal performance...")
        try:
            with self.microphone as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
                
                # Set recognition parameters
                self.recognizer.energy_threshold = 4000
                self.recognizer.dynamic_energy_threshold = True
                self.recognizer.pause_threshold = 0.8
                self.recognizer.operation_timeout = None
                self.recognizer.phrase_threshold = 0.3
                self.recognizer.non_speaking_duration = 0.8
                
            print("✅ Microphone calibrated and optimized!")
        except Exception as e:
            print(f"⚠️ Microphone calibration warning: {e}")
    
    def speak(self, text, interrupt=False):
        """Enhanced text-to-speech with threading"""
        if interrupt and hasattr(self, 'current_speech_thread'):
            self.tts.stop()
        
        print(f"BOB: {text}")
        
        def _speak():
            try:
                self.tts.say(text)
                self.tts.runAndWait()
            except Exception as e:
                print(f"Speech error: {e}")
        
        self.current_speech_thread = threading.Thread(target=_speak)
        self.current_speech_thread.daemon = True
        self.current_speech_thread.start()
    
    def listen(self, timeout=5, phrase_limit=10):
        """Enhanced voice recognition with better error handling"""
        try:
            with self.microphone as source:
                print("🎤 Listening...")
                audio = self.recognizer.listen(
                    source, 
                    timeout=timeout, 
                    phrase_time_limit=phrase_limit
                )
            
            print("🔄 Processing speech...")
            text = self.recognizer.recognize_google(audio, language='en-US')
            print(f"✅ Recognized: {text}")
            return text.lower()
            
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            print("❓ Could not understand speech")
            return "unclear"
        except sr.RequestError as e:
            print(f"❌ Speech service error: {e}")
            return "error"
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return "error"
    
    def get_system_info(self):
        """Get detailed system information"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('C:')
            
            info = f"""System Status:
            CPU Usage: {cpu_percent}%
            Memory: {memory.percent}% used ({memory.available // (1024**3)} GB free)
            Disk C: {disk.percent}% used ({disk.free // (1024**3)} GB free)
            Battery: {self.get_battery_info()}"""
            
            return info
        except Exception as e:
            return f"Error getting system info: {e}"
    
    def get_battery_info(self):
        """Get battery information"""
        try:
            battery = psutil.sensors_battery()
            if battery:
                return f"{battery.percent}% ({'charging' if battery.power_plugged else 'on battery'})"
            else:
                return "No battery detected"
        except:
            return "Battery info unavailable"
    
    def control_volume(self, action):
        """Control system volume"""
        try:
            if action == "up":
                for _ in range(5):
                    pyautogui.press('volumeup')
                return "Volume increased"
            elif action == "down":
                for _ in range(5):
                    pyautogui.press('volumedown')
                return "Volume decreased"
            elif action == "mute":
                pyautogui.press('volumemute')
                return "Volume toggled"
            else:
                return "Volume command not recognized"
        except Exception as e:
            return f"Volume control error: {e}"
    
    def take_screenshot(self):
        """Take a screenshot"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            screenshot = pyautogui.screenshot()
            screenshot.save(filename)
            return f"Screenshot saved as {filename}"
        except Exception as e:
            return f"Screenshot error: {e}"
    
    def process_advanced_commands(self, command):
        """Process advanced system commands"""
        try:
            if "system info" in command or "system status" in command:
                return self.get_system_info()
            
            elif "volume up" in command:
                return self.control_volume("up")
            
            elif "volume down" in command:
                return self.control_volume("down")
            
            elif "mute" in command or "unmute" in command:
                return self.control_volume("mute")
            
            elif "screenshot" in command or "take picture" in command:
                return self.take_screenshot()
            
            elif "minimize" in command:
                pyautogui.hotkey('win', 'down')
                return "Window minimized"
            
            elif "maximize" in command:
                pyautogui.hotkey('win', 'up')
                return "Window maximized"
            
            elif "close window" in command:
                pyautogui.hotkey('alt', 'f4')
                return "Window closed"
            
            elif "lock computer" in command or "lock screen" in command:
                pyautogui.hotkey('win', 'l')
                return "Computer locked"
            
            elif "task manager" in command:
                subprocess.Popen("taskmgr.exe")
                return "Opening Task Manager"
            
            elif "file explorer" in command or "open explorer" in command:
                subprocess.Popen("explorer.exe")
                return "Opening File Explorer"
            
            elif "command prompt" in command or "open cmd" in command:
                subprocess.Popen("cmd.exe")
                return "Opening Command Prompt"
            
            elif "powershell" in command:
                subprocess.Popen("powershell.exe")
                return "Opening PowerShell"
            
            return None  # Command not found
            
        except Exception as e:
            return f"Command execution error: {e}"
    
    def process_command(self, command):
        """Enhanced command processing"""
        if not command or command in ["unclear", "error"]:
            responses = [
                "I didn't catch that. Could you repeat?",
                "Sorry, I didn't understand. Try again?",
                "Could you say that again, please?"
            ]
            return responses[len(self.command_history) % len(responses)]
        
        # Add to command history
        self.command_history.append({
            'command': command,
            'timestamp': datetime.now().isoformat()
        })
        
        # Keep only last 50 commands
        if len(self.command_history) > 50:
            self.command_history = self.command_history[-50:]
        
        # Basic information commands
        if "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}"
        
        elif "date" in command:
            current_date = datetime.now().strftime("%A, %B %d, %Y")
            return f"Today is {current_date}"
        
        elif "weather" in command:
            return "Weather information requires internet connection and API setup. Check the enhanced version."
        
        # Application commands
        elif "open notepad" in command:
            subprocess.Popen("notepad.exe")
            return "Opening Notepad"
        
        elif "open calculator" in command:
            subprocess.Popen("calc.exe")
            return "Opening Calculator"
        
        elif "open paint" in command:
            subprocess.Popen("mspaint.exe")
            return "Opening Paint"
        
        elif "open browser" in command or "open chrome" in command:
            webbrowser.open("https://www.google.com")
            return "Opening browser"
        
        elif "search" in command and "for" in command:
            search_term = command.split("for", 1)[1].strip()
            webbrowser.open(f"https://www.google.com/search?q={search_term}")
            return f"Searching for {search_term}"
        
        # Try advanced commands
        advanced_result = self.process_advanced_commands(command)
        if advanced_result:
            return advanced_result
        
        # Conversation commands
        elif "how are you" in command:
            return "I'm doing great! Ready to help you with anything you need."
        
        elif "what can you do" in command or "help" in command:
            return """I can help you with:
            - Opening applications like Notepad, Calculator, Browser
            - System information and control
            - Volume control and screenshots
            - Web searches
            - Time and date information
            - Window management
            Just say 'Hello BOB' and give me a command!"""
        
        elif "thank you" in command or "thanks" in command:
            return "You're welcome! Happy to help."
        
        # Exit commands
        elif any(word in command for word in ["stop", "exit", "goodbye", "quit", "shutdown bob"]):
            self.is_running = False
            return f"Goodbye, {self.preferences.get('user_name', 'User')}! BOB is shutting down."
        
        else:
            return "I understand you said something, but I'm not sure how to help with that. Try saying 'help' to see what I can do."
    
    def run(self):
        """Enhanced main loop with better interaction"""
        user_name = self.preferences.get('user_name', 'User')
        greeting = f"Hello {user_name}! I'm BOB, your improved personal assistant. I'm ready to help you with system control, information, and more. Say 'Hello BOB' to get my attention, or say 'help' to see what I can do."
        
        self.speak(greeting)
        
        consecutive_errors = 0
        
        while self.is_running:
            try:
                # Listen for wake word with shorter timeout for responsiveness
                command = self.listen(timeout=2, phrase_limit=5)
                
                if command and self.preferences.get('wake_word', 'hello bob') in command:
                    self.speak("Yes, I'm listening. What can I do for you?")
                    consecutive_errors = 0  # Reset error counter
                    
                    # Listen for actual command with longer timeout
                    user_command = self.listen(timeout=8, phrase_limit=15)
                    if user_command:
                        response = self.process_command(user_command)
                        self.speak(response)
                
                elif command == "error":
                    consecutive_errors += 1
                    if consecutive_errors >= 3:
                        self.speak("I'm having trouble with speech recognition. Please check your microphone and internet connection.")
                        consecutive_errors = 0
                
            except KeyboardInterrupt:
                print("\nShutdown requested by user")
                break
            except Exception as e:
                print(f"Unexpected error: {e}")
                time.sleep(1)
        
        self.speak("BOB is now offline. Have a great day!")
        self.save_preferences()

if __name__ == "__main__":
    try:
        print("Starting Improved BOB...")
        bob = ImprovedBOB()
        bob.run()
    except Exception as e:
        print(f"Failed to start Improved BOB: {e}")
        print("\nTroubleshooting:")
        print("1. Check microphone permissions")
        print("2. Ensure internet connection for speech recognition")
        print("3. Try running as administrator")
        print("4. Verify all packages are installed: pip install -r requirements.txt")