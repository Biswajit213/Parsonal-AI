"""
Voice Debug Tool - Diagnose and fix voice recognition issues
"""

import speech_recognition as sr
import pyttsx3
import time
import threading

class VoiceDebugger:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts = pyttsx3.init()
        self.setup_voice()
        self.calibrate_microphone()
    
    def setup_voice(self):
        """Setup and test TTS"""
        print("🔊 Setting up text-to-speech...")
        voices = self.tts.getProperty('voices')
        
        print(f"Available voices: {len(voices)}")
        for i, voice in enumerate(voices):
            print(f"  {i}: {voice.name} - {voice.id}")
        
        # Set male voice if available
        for voice in voices:
            if 'male' in voice.name.lower() or 'david' in voice.name.lower():
                self.tts.setProperty('voice', voice.id)
                print(f"Selected voice: {voice.name}")
                break
        
        self.tts.setProperty('rate', 180)
        self.tts.setProperty('volume', 0.9)
        
        # Test TTS
        print("Testing TTS...")
        self.tts.say("Voice system is working correctly")
        self.tts.runAndWait()
        print("✅ TTS working!")
    
    def calibrate_microphone(self):
        """Calibrate microphone with detailed feedback"""
        print("\n🎤 Calibrating microphone...")
        
        try:
            # List available microphones
            mic_list = sr.Microphone.list_microphone_names()
            print(f"Available microphones: {len(mic_list)}")
            for i, name in enumerate(mic_list[:5]):  # Show first 5
                print(f"  {i}: {name}")
            
            # Calibrate
            with self.microphone as source:
                print("Adjusting for ambient noise... (2 seconds)")
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
                
                # Set optimal parameters
                self.recognizer.energy_threshold = 4000
                self.recognizer.dynamic_energy_threshold = True
                self.recognizer.pause_threshold = 0.8
                self.recognizer.phrase_threshold = 0.3
                self.recognizer.non_speaking_duration = 0.8
                
                print(f"Energy threshold: {self.recognizer.energy_threshold}")
                print("✅ Microphone calibrated!")
                
        except Exception as e:
            print(f"❌ Microphone error: {e}")
    
    def test_voice_recognition(self):
        """Test voice recognition with detailed feedback"""
        print("\n🎧 Testing Voice Recognition")
        print("=" * 40)
        
        for i in range(3):
            print(f"\nTest {i+1}/3: Say something (you have 5 seconds)...")
            
            try:
                with self.microphone as source:
                    print("🎤 Listening...")
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=8)
                    print("📡 Audio captured, processing...")
                
                # Try recognition
                text = self.recognizer.recognize_google(audio)
                print(f"✅ Recognized: '{text}'")
                
                # Echo back
                self.tts.say(f"I heard you say: {text}")
                self.tts.runAndWait()
                
            except sr.WaitTimeoutError:
                print("⏰ Timeout - no speech detected")
            except sr.UnknownValueError:
                print("❓ Could not understand speech")
            except sr.RequestError as e:
                print(f"❌ Recognition service error: {e}")
            except Exception as e:
                print(f"❌ Unexpected error: {e}")
            
            time.sleep(1)
    
    def test_wake_word_detection(self):
        """Test wake word detection specifically"""
        print("\n🎯 Testing Wake Word Detection")
        print("=" * 40)
        print("Say 'Hello BOB' to test wake word detection...")
        print("(Will listen for 30 seconds)")
        
        start_time = time.time()
        wake_word_detected = False
        
        while time.time() - start_time < 30 and not wake_word_detected:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=5)
                
                text = self.recognizer.recognize_google(audio).lower()
                print(f"Heard: '{text}'")
                
                if "hello bob" in text:
                    print("🎉 Wake word detected!")
                    self.tts.say("Wake word detected! Hello there!")
                    self.tts.runAndWait()
                    wake_word_detected = True
                
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                print("(unclear speech)")
                continue
            except Exception as e:
                print(f"Error: {e}")
                continue
        
        if not wake_word_detected:
            print("⚠️ Wake word not detected in 30 seconds")
    
    def test_command_execution(self):
        """Test command execution"""
        print("\n⚡ Testing Command Execution")
        print("=" * 40)
        
        test_commands = [
            ("what time is it", self.handle_time_command),
            ("open calculator", self.handle_calculator_command),
            ("system info", self.handle_system_command),
            ("hello", self.handle_greeting_command)
        ]
        
        for command_text, handler in test_commands:
            print(f"\nTesting command: '{command_text}'")
            try:
                result = handler()
                print(f"✅ Command executed: {result}")
                self.tts.say(result)
                self.tts.runAndWait()
            except Exception as e:
                print(f"❌ Command failed: {e}")
            
            time.sleep(1)
    
    def handle_time_command(self):
        """Handle time command"""
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}"
    
    def handle_calculator_command(self):
        """Handle calculator command"""
        import subprocess
        subprocess.Popen("calc.exe")
        return "Opening calculator"
    
    def handle_system_command(self):
        """Handle system info command"""
        import psutil
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        return f"CPU usage is {cpu}%, Memory usage is {memory.percent}%"
    
    def handle_greeting_command(self):
        """Handle greeting command"""
        return "Hello! I'm BOB, your voice assistant. How can I help you?"
    
    def run_full_diagnosis(self):
        """Run complete voice system diagnosis"""
        print("🤖 Hello BOB - Voice System Diagnosis")
        print("=" * 50)
        
        # Test each component
        print("\n1. Testing Text-to-Speech...")
        # TTS already tested in setup
        
        print("\n2. Testing Voice Recognition...")
        self.test_voice_recognition()
        
        print("\n3. Testing Wake Word Detection...")
        self.test_wake_word_detection()
        
        print("\n4. Testing Command Execution...")
        self.test_command_execution()
        
        print("\n" + "=" * 50)
        print("🎯 DIAGNOSIS COMPLETE")
        print("=" * 50)
        
        print("\n💡 RECOMMENDATIONS:")
        print("1. Speak clearly and at normal pace")
        print("2. Reduce background noise")
        print("3. Ensure microphone is close (1-2 feet)")
        print("4. Say 'Hello BOB' clearly to wake up")
        print("5. Wait for response before next command")
        print("6. Use simple, direct commands")
        
        print("\n🎮 EXAMPLE COMMANDS:")
        print("- 'Hello BOB' (wake up)")
        print("- 'What time is it?'")
        print("- 'Open calculator'")
        print("- 'Tell me the weather'")
        print("- 'System information'")

if __name__ == "__main__":
    try:
        debugger = VoiceDebugger()
        debugger.run_full_diagnosis()
    except Exception as e:
        print(f"Diagnosis failed: {e}")
        print("Please check:")
        print("1. Microphone is connected and working")
        print("2. Internet connection for speech recognition")
        print("3. Audio drivers are installed")
        print("4. Microphone permissions are granted")