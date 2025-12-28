"""
Test Voice Commands - Quick test of common voice commands
"""

import speech_recognition as sr
import pyttsx3
import subprocess
import webbrowser
from datetime import datetime
import time

class VoiceCommandTester:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts = pyttsx3.init()
        self.setup_voice()
        self.calibrate_microphone()
    
    def setup_voice(self):
        """Setup TTS"""
        voices = self.tts.getProperty('voices')
        for voice in voices:
            if 'david' in voice.name.lower():
                self.tts.setProperty('voice', voice.id)
                break
        self.tts.setProperty('rate', 170)
        self.tts.setProperty('volume', 1.0)
    
    def calibrate_microphone(self):
        """Calibrate microphone"""
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        self.recognizer.energy_threshold = 3000
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 1.0
    
    def speak(self, text):
        """Speak text"""
        print(f"BOB: {text}")
        self.tts.say(text)
        self.tts.runAndWait()
    
    def listen(self, timeout=5):
        """Listen for speech"""
        try:
            with self.microphone as source:
                print("🎤 Listening...")
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
            
            text = self.recognizer.recognize_google(audio)
            print(f"You said: '{text}'")
            return text.lower()
        except sr.WaitTimeoutError:
            print("⏰ Timeout")
            return None
        except sr.UnknownValueError:
            print("❓ Could not understand")
            return None
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def test_commands(self):
        """Test common voice commands"""
        print("🎯 Voice Command Tester")
        print("=" * 40)
        
        test_commands = [
            {
                'prompt': "Say 'what time is it'",
                'expected': ['time', 'clock'],
                'action': lambda: f"Current time: {datetime.now().strftime('%I:%M %p')}"
            },
            {
                'prompt': "Say 'open calculator'",
                'expected': ['calculator', 'calc'],
                'action': lambda: self.open_calculator()
            },
            {
                'prompt': "Say 'hello' or 'how are you'",
                'expected': ['hello', 'how are you', 'hi'],
                'action': lambda: "Hello! I'm doing great!"
            },
            {
                'prompt': "Say 'system info'",
                'expected': ['system', 'info', 'status'],
                'action': lambda: self.get_system_info()
            }
        ]
        
        for i, test in enumerate(test_commands, 1):
            print(f"\nTest {i}/4: {test['prompt']}")
            self.speak(test['prompt'])
            
            command = self.listen(timeout=8)
            if command:
                # Check if command matches expected
                if any(expected in command for expected in test['expected']):
                    print("✅ Command recognized correctly!")
                    try:
                        result = test['action']()
                        if result:
                            self.speak(result)
                    except Exception as e:
                        print(f"❌ Command execution failed: {e}")
                else:
                    print(f"⚠️ Command not recognized as expected")
                    print(f"Expected keywords: {test['expected']}")
            else:
                print("❌ No command received")
            
            time.sleep(2)
        
        print("\n" + "=" * 40)
        print("🎯 Test Complete!")
        
        # Final test - wake word
        print("\nFinal Test: Wake Word Detection")
        print("Say 'Hello BOB' or 'Hey BOB'")
        self.speak("Say Hello BOB or Hey BOB")
        
        command = self.listen(timeout=10)
        if command and any(wake in command for wake in ['hello bob', 'hey bob', 'hi bob']):
            print("✅ Wake word detected!")
            self.speak("Wake word detected successfully!")
        else:
            print("⚠️ Wake word not detected")
            if command:
                print(f"Heard: '{command}'")
    
    def open_calculator(self):
        """Open calculator"""
        try:
            subprocess.Popen("calc.exe")
            return "Opening calculator"
        except Exception as e:
            return f"Could not open calculator: {e}"
    
    def get_system_info(self):
        """Get system info"""
        try:
            import psutil
            cpu = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            return f"CPU: {cpu}%, Memory: {memory.percent}%"
        except Exception as e:
            return f"Could not get system info: {e}"

if __name__ == "__main__":
    try:
        tester = VoiceCommandTester()
        tester.test_commands()
    except Exception as e:
        print(f"Test failed: {e}")
        print("Make sure microphone is working and internet is connected")