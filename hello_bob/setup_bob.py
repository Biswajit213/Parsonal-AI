"""
Hello BOB Setup Script
Automated setup and configuration for the AI assistant
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def install_packages():
    """Install required packages"""
    packages = [
        'speechrecognition',
        'pyttsx3', 
        'pyaudio',
        'requests',
        'pyautogui',
        'psutil'
    ]
    
    print("📦 Installing required packages...")
    
    for package in packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {package}: {e}")
            if package == 'pyaudio':
                print("💡 PyAudio installation tips:")
                print("   - Windows: Install Visual Studio Build Tools")
                print("   - Or try: pip install pipwin && pipwin install pyaudio")
            return False
    
    return True

def create_config_file():
    """Create configuration file"""
    config = {
        "user_preferences": {
            "user_name": "User",
            "wake_word": "hello bob",
            "voice_rate": 180,
            "voice_volume": 0.9,
            "default_browser": "chrome"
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
            "phrase_time_limit": 8
        }
    }
    
    config_file = "bob_config.json"
    
    if not os.path.exists(config_file):
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"✅ Configuration file created: {config_file}")
    else:
        print(f"⚠️ Configuration file already exists: {config_file}")
    
    return config_file

def test_microphone():
    """Test microphone functionality"""
    try:
        import speech_recognition as sr
        
        recognizer = sr.Recognizer()
        microphones = sr.Microphone.list_microphone_names()
        
        print(f"🎤 Found {len(microphones)} microphone(s):")
        for i, name in enumerate(microphones[:5]):  # Show first 5
            print(f"   {i}: {name}")
        
        # Test default microphone
        with sr.Microphone() as source:
            print("🔧 Testing microphone (adjusting for noise)...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("✅ Microphone test completed")
        
        return True
        
    except Exception as e:
        print(f"❌ Microphone test failed: {e}")
        return False

def test_text_to_speech():
    """Test text-to-speech functionality"""
    try:
        import pyttsx3
        
        tts = pyttsx3.init()
        voices = tts.getProperty('voices')
        
        print(f"🔊 Found {len(voices)} voice(s):")
        for i, voice in enumerate(voices):
            print(f"   {i}: {voice.name}")
        
        print("🔊 Testing text-to-speech...")
        tts.say("Hello! This is a test of the text to speech system.")
        tts.runAndWait()
        print("✅ Text-to-speech test completed")
        
        return True
        
    except Exception as e:
        print(f"❌ Text-to-speech test failed: {e}")
        return False

def create_shortcuts():
    """Create desktop shortcuts"""
    try:
        desktop = Path.home() / "Desktop"
        
        # Create batch files for easy launching
        scripts = {
            "BOB_Basic.bat": "python app.py",
            "BOB_Improved.bat": "python improved_bob.py", 
            "BOB_GUI.bat": "python gui_bob.py"
        }
        
        for filename, command in scripts.items():
            batch_content = f"""@echo off
cd /d "{os.getcwd()}"
{command}
pause"""
            
            with open(filename, 'w') as f:
                f.write(batch_content)
            
            print(f"✅ Created launcher: {filename}")
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to create shortcuts: {e}")
        return False

def main():
    """Main setup function"""
    print("🤖 Hello BOB - AI Assistant Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        input("Press Enter to exit...")
        return
    
    # Install packages
    if not install_packages():
        print("❌ Package installation failed")
        input("Press Enter to exit...")
        return
    
    # Create config file
    config_file = create_config_file()
    
    # Test components
    print("\n🧪 Testing Components...")
    mic_ok = test_microphone()
    tts_ok = test_text_to_speech()
    
    # Create shortcuts
    create_shortcuts()
    
    # Final status
    print("\n" + "=" * 40)
    print("🎉 Setup Complete!")
    print("\nNext Steps:")
    print("1. ✅ Run BOB_Basic.bat for simple version")
    print("2. ✅ Run BOB_GUI.bat for visual interface")
    print("3. 🔧 Edit bob_config.json to customize settings")
    print("4. 🔑 Add API keys to config for advanced features")
    
    if not (mic_ok and tts_ok):
        print("\n⚠️ Some components had issues:")
        if not mic_ok:
            print("   - Microphone: Check permissions and drivers")
        if not tts_ok:
            print("   - Text-to-Speech: May need system restart")
    
    print("\n📚 Available versions:")
    print("   - app.py: Basic voice assistant")
    print("   - improved_bob.py: Enhanced with more features")
    print("   - gui_bob.py: Visual interface version")
    print("   - enhanced_bob.py: AI-powered (requires OpenAI key)")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()