"""
Test BOB - Quick test to verify all components work
"""

import speech_recognition as sr
import pyttsx3
import time

def test_tts():
    """Test text-to-speech"""
    print("Testing text-to-speech...")
    tts = pyttsx3.init()
    
    # Configure voice
    voices = tts.getProperty('voices')
    print(f"Available voices: {len(voices)}")
    for i, voice in enumerate(voices):
        print(f"  {i}: {voice.name}")
    
    # Set voice properties
    tts.setProperty('rate', 180)
    tts.setProperty('volume', 0.9)
    
    # Test speech
    tts.say("Hello! This is BOB testing text to speech.")
    tts.runAndWait()
    print("✅ Text-to-speech working!")

def test_microphone():
    """Test microphone and speech recognition"""
    print("\nTesting microphone...")
    recognizer = sr.Recognizer()
    
    # List available microphones
    mic_list = sr.Microphone.list_microphone_names()
    print(f"Available microphones: {len(mic_list)}")
    for i, name in enumerate(mic_list):
        print(f"  {i}: {name}")
    
    # Test microphone
    try:
        with sr.Microphone() as source:
            print("Adjusting for ambient noise... Please wait.")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            print("✅ Microphone setup complete!")
            
            print("\nSay something (you have 5 seconds):")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
            
            print("Processing speech...")
            text = recognizer.recognize_google(audio)
            print(f"You said: '{text}'")
            print("✅ Speech recognition working!")
            
    except sr.WaitTimeoutError:
        print("⚠️ No speech detected - but microphone is working")
    except sr.UnknownValueError:
        print("⚠️ Could not understand speech - but recognition is working")
    except sr.RequestError as e:
        print(f"❌ Speech recognition error: {e}")
    except Exception as e:
        print(f"❌ Microphone error: {e}")

def test_basic_commands():
    """Test basic system commands"""
    print("\nTesting basic commands...")
    import subprocess
    import webbrowser
    from datetime import datetime
    
    try:
        # Test time
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"Current time: {current_time}")
        
        # Test opening calculator (safe test)
        print("Testing calculator launch...")
        subprocess.Popen("calc.exe")
        time.sleep(2)
        print("✅ System commands working!")
        
    except Exception as e:
        print(f"❌ System command error: {e}")

def main():
    print("=== BOB Component Test ===")
    print("This will test all major components before running the full assistant.\n")
    
    # Test each component
    test_tts()
    test_microphone()
    test_basic_commands()
    
    print("\n=== Test Complete ===")
    print("If all tests passed, you can run:")
    print("  python app.py (basic version)")
    print("  python enhanced_bob.py (AI version)")

if __name__ == "__main__":
    main()