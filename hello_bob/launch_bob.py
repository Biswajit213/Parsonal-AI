"""
Hello BOB Launcher
Smart launcher that detects configuration and launches the best version
"""

import os
import sys
import json
import subprocess
from pathlib import Path

class BOBLauncher:
    def __init__(self):
        self.versions = {
            'basic': {
                'file': 'app.py',
                'name': 'Basic BOB',
                'description': 'Simple voice commands, no API required',
                'requirements': []
            },
            'gui': {
                'file': 'gui_bob.py',
                'name': 'GUI BOB',
                'description': 'Visual interface with real-time status',
                'requirements': ['tkinter']
            },
            'improved': {
                'file': 'improved_bob.py',
                'name': 'Improved BOB',
                'description': 'Advanced system control and recognition',
                'requirements': ['pyautogui', 'psutil']
            },
            'demo': {
                'file': 'demo_bob.py',
                'name': 'Demo BOB',
                'description': 'Full feature showcase with working examples',
                'requirements': ['tkinter', 'psutil']
            },
            'enhanced': {
                'file': 'enhanced_bob.py',
                'name': 'Enhanced BOB',
                'description': 'AI-powered with OpenAI integration',
                'requirements': ['openai']
            },
            'production': {
                'file': 'production_bob.py',
                'name': 'Production BOB',
                'description': 'Full-featured with all capabilities',
                'requirements': ['openai', 'requests', 'tkinter']
            },
            'advanced': {
                'file': 'advanced_bob.py',
                'name': 'Advanced BOB',
                'description': 'Next-gen with learning, memory & custom commands',
                'requirements': ['openai', 'requests', 'tkinter', 'schedule']
            }
        }
        
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration if available"""
        try:
            if os.path.exists('bob_config.json'):
                with open('bob_config.json', 'r') as f:
                    return json.load(f)
        except:
            pass
        return None
    
    def check_requirements(self, requirements):
        """Check if requirements are available"""
        for req in requirements:
            try:
                __import__(req)
            except ImportError:
                return False
        return True
    
    def get_recommended_version(self):
        """Get recommended version based on configuration"""
        if not self.config:
            return 'demo'  # Show demo if no config
        
        # Check API keys
        api_keys = self.config.get('api_keys', {})
        has_openai = bool(api_keys.get('openai_api_key'))
        has_weather = bool(api_keys.get('weather_api_key'))
        has_news = bool(api_keys.get('news_api_key'))
        
        # Recommend based on available features
        if has_openai and has_weather and has_news:
            return 'advanced'  # All APIs working - recommend advanced
        elif has_openai and (has_weather or has_news):
            return 'production'
        elif has_openai:
            return 'enhanced'
        elif has_news or has_weather:
            return 'demo'  # Show demo with working APIs
        else:
            return 'gui'
    
    def show_version_info(self, version_key):
        """Show information about a version"""
        version = self.versions[version_key]
        print(f"\n📋 {version['name']}")
        print(f"   {version['description']}")
        
        # Check requirements
        if version['requirements']:
            missing = [req for req in version['requirements'] if not self.check_requirements([req])]
            if missing:
                print(f"   ❌ Missing: {', '.join(missing)}")
            else:
                print(f"   ✅ All requirements available")
        else:
            print(f"   ✅ No special requirements")
        
        # Check file exists
        if os.path.exists(version['file']):
            print(f"   ✅ File available")
        else:
            print(f"   ❌ File missing: {version['file']}")
    
    def launch_version(self, version_key):
        """Launch a specific version"""
        version = self.versions[version_key]
        
        if not os.path.exists(version['file']):
            print(f"❌ Error: {version['file']} not found")
            return False
        
        # Check requirements
        if version['requirements']:
            missing = [req for req in version['requirements'] if not self.check_requirements([req])]
            if missing:
                print(f"❌ Error: Missing requirements: {', '.join(missing)}")
                print("Run: pip install -r requirements.txt")
                return False
        
        print(f"🚀 Launching {version['name']}...")
        try:
            subprocess.run([sys.executable, version['file']])
            return True
        except Exception as e:
            print(f"❌ Launch error: {e}")
            return False
    
    def show_menu(self):
        """Show interactive menu"""
        print("🤖 Hello BOB - Smart Launcher")
        print("=" * 40)
        
        # Show configuration status
        if self.config:
            user_name = self.config.get('user_preferences', {}).get('user_name', 'User')
            print(f"👤 User: {user_name}")
            
            # Show API status
            api_keys = self.config.get('api_keys', {})
            api_count = sum(1 for key in api_keys.values() if key)
            print(f"🔑 API Keys: {api_count}/4 configured")
        else:
            print("⚠️ No configuration found - using defaults")
        
        print()
        
        # Show recommended version
        recommended = self.get_recommended_version()
        print(f"💡 Recommended: {self.versions[recommended]['name']}")
        print()
        
        # Show all versions
        print("Available Versions:")
        for i, (key, version) in enumerate(self.versions.items(), 1):
            status = "✅" if os.path.exists(version['file']) else "❌"
            recommended_mark = " (Recommended)" if key == recommended else ""
            print(f"{i}. {status} {version['name']}{recommended_mark}")
        
        print()
        print("Other Options:")
        print("8. 🔧 Setup API Keys")
        print("9. 📊 Show System Status")
        print("10. ❌ Exit")
    
    def show_system_status(self):
        """Show system status and diagnostics"""
        print("\n🔍 System Status & Diagnostics")
        print("=" * 40)
        
        # Python version
        print(f"🐍 Python: {sys.version.split()[0]}")
        
        # Check core packages
        packages = ['speechrecognition', 'pyttsx3', 'pyaudio', 'requests', 'pyautogui', 'psutil']
        print("\n📦 Package Status:")
        for package in packages:
            try:
                __import__(package)
                print(f"   ✅ {package}")
            except ImportError:
                print(f"   ❌ {package} - Not installed")
        
        # Check optional packages
        optional_packages = ['openai', 'tkinter']
        print("\n📦 Optional Packages:")
        for package in optional_packages:
            try:
                __import__(package)
                print(f"   ✅ {package}")
            except ImportError:
                print(f"   ⚠️ {package} - Not available (optional)")
        
        # Check files
        print("\n📁 BOB Files:")
        for key, version in self.versions.items():
            if os.path.exists(version['file']):
                print(f"   ✅ {version['file']}")
            else:
                print(f"   ❌ {version['file']} - Missing")
        
        # Check microphone
        print("\n🎤 Audio System:")
        try:
            import speech_recognition as sr
            mics = sr.Microphone.list_microphone_names()
            print(f"   ✅ {len(mics)} microphone(s) detected")
        except:
            print(f"   ❌ Microphone detection failed")
        
        try:
            import pyttsx3
            tts = pyttsx3.init()
            voices = tts.getProperty('voices')
            print(f"   ✅ {len(voices)} voice(s) available")
        except:
            print(f"   ❌ Text-to-speech not available")
    
    def run_api_setup(self):
        """Run API setup"""
        try:
            subprocess.run([sys.executable, 'api_setup.py'])
        except Exception as e:
            print(f"❌ Error running API setup: {e}")
    
    def run(self):
        """Run the launcher"""
        while True:
            self.show_menu()
            
            try:
                choice = input("\nEnter your choice (1-8): ").strip()
                
                if choice in ['1', '2', '3', '4', '5', '6', '7']:
                    version_keys = list(self.versions.keys())
                    version_key = version_keys[int(choice) - 1]
                    
                    print(f"\nSelected: {self.versions[version_key]['name']}")
                    confirm = input("Launch this version? (y/n): ").strip().lower()
                    
                    if confirm in ['y', 'yes']:
                        if self.launch_version(version_key):
                            break  # Exit launcher after successful launch
                
                elif choice == '8':
                    self.run_api_setup()
                    # Reload config after setup
                    self.config = self.load_config()
                
                elif choice == '9':
                    self.show_system_status()
                    input("\nPress Enter to continue...")
                
                elif choice == '10':
                    print("Goodbye!")
                    break
                
                else:
                    print("Invalid choice. Please try again.")
                    
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except ValueError:
                print("Please enter a valid number.")
            except Exception as e:
                print(f"Error: {e}")

def main():
    """Main launcher function"""
    try:
        launcher = BOBLauncher()
        launcher.run()
    except Exception as e:
        print(f"Launcher error: {e}")

if __name__ == "__main__":
    main()