"""
Voice Handler - Manages speech recognition and text-to-speech
"""

import speech_recognition as sr
import pyttsx3
import threading
import queue

class VoiceHandler:
    def __init__(self):
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Initialize text-to-speech
        self.tts_engine = pyttsx3.init()
        self.setup_tts()
        
        # Audio processing queue
        self.audio_queue = queue.Queue()
        
        # Calibrate microphone
        self.calibrate_microphone()
    
    def setup_tts(self):
        """Configure text-to-speech settings"""
        voices = self.tts_engine.getProperty('voices')
        
        # Set voice (try to use a male voice for BOB)
        for voice in voices:
            if 'male' in voice.name.lower() or 'david' in voice.name.lower():
                self.tts_engine.setProperty('voice', voice.id)
                break
        
        # Set speech rate and volume
        self.tts_engine.setProperty('rate', 180)  # Speed of speech
        self.tts_engine.setProperty('volume', 0.9)  # Volume level
    
    def calibrate_microphone(self):
        """Calibrate microphone for ambient noise"""
        print("Calibrating microphone for ambient noise...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("Microphone calibrated.")
    
    def listen_for_wake_word(self, timeout=1):
        """Listen for the wake word 'Hello BOB'"""
        try:
            with self.microphone as source:
                # Listen for audio with timeout
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=3)
                
            # Recognize speech
            text = self.recognizer.recognize_google(audio).lower()
            return text
            
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            return None
    
    def listen_for_command(self, timeout=5):
        """Listen for user command after wake word"""
        try:
            print("Listening for command...")
            with self.microphone as source:
                # Listen for longer command
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=10)
            
            # Recognize speech
            command = self.recognizer.recognize_google(audio)
            print(f"Command received: {command}")
            return command
            
        except sr.WaitTimeoutError:
            self.speak("I didn't hear anything. Please try again.")
            return None
        except sr.UnknownValueError:
            self.speak("Sorry, I didn't understand that. Could you repeat?")
            return None
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            self.speak("Sorry, I'm having trouble with speech recognition.")
            return None
    
    def speak(self, text):
        """Convert text to speech"""
        try:
            print(f"BOB: {text}")
            
            # Use threading to prevent blocking
            def _speak():
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            
            speak_thread = threading.Thread(target=_speak)
            speak_thread.daemon = True
            speak_thread.start()
            speak_thread.join(timeout=10)  # Prevent hanging
            
        except Exception as e:
            print(f"Text-to-speech error: {e}")
    
    def set_voice_properties(self, rate=None, volume=None, voice_id=None):
        """Customize voice properties"""
        if rate:
            self.tts_engine.setProperty('rate', rate)
        if volume:
            self.tts_engine.setProperty('volume', volume)
        if voice_id:
            self.tts_engine.setProperty('voice', voice_id)