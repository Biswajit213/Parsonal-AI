"""
API Setup Helper for Hello BOB
Helps users configure API keys and test connections
"""

import json
import requests
import os
from pathlib import Path

class APISetup:
    def __init__(self):
        self.config_file = "bob_config.json"
        self.load_config()
    
    def load_config(self):
        """Load existing configuration"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "user_preferences": {
                    "user_name": "User",
                    "wake_word": "hello bob",
                    "voice_rate": 180,
                    "voice_volume": 0.9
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
                    "phrase_time_limit": 10
                },
                "features": {
                    "enable_ai": True,
                    "enable_weather": True,
                    "enable_news": True,
                    "enable_stocks": True
                }
            }
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
        print(f"✅ Configuration saved to {self.config_file}")
    
    def setup_openai(self):
        """Setup OpenAI API key via OpenRouter"""
        print("\n🤖 OpenAI API Setup (via OpenRouter)")
        print("=" * 40)
        print("OpenRouter provides access to OpenAI models with competitive pricing.")
        print("1. Go to: https://openrouter.ai/")
        print("2. Create an account or sign in")
        print("3. Go to Keys section")
        print("4. Create a new API key")
        print("5. Copy the API key (starts with 'sk-or-v1-')")
        print()
        
        api_key = input("Enter your OpenRouter API key (or press Enter to skip): ").strip()
        
        if api_key:
            # Test the API key
            if self.test_openai_key(api_key):
                self.config['api_keys']['openai_api_key'] = api_key
                self.config['api_keys']['openrouter_base_url'] = "https://openrouter.ai/api/v1"
                self.config['features']['enable_ai'] = True
                print("✅ OpenRouter API key configured successfully!")
            else:
                print("❌ Invalid API key. Please check and try again.")
        else:
            print("⏭️ Skipping OpenAI setup")
    
    def test_openai_key(self, api_key):
        """Test OpenAI API key via OpenRouter"""
        try:
            from openai import OpenAI
            
            # Test with OpenRouter endpoint
            client = OpenAI(
                api_key=api_key,
                base_url="https://openrouter.ai/api/v1"
            )
            
            response = client.chat.completions.create(
                model="openai/gpt-3.5-turbo",
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=10
            )
            return True
        except Exception as e:
            print(f"OpenRouter API test failed: {e}")
            return False
    
    def setup_weather(self):
        """Setup Weather API key"""
        print("\n🌤️ Weather API Setup")
        print("=" * 30)
        print("1. Go to: https://openweathermap.org/api")
        print("2. Sign up for a free account")
        print("3. Go to API keys section")
        print("4. Copy your API key")
        print()
        
        api_key = input("Enter your Weather API key (or press Enter to skip): ").strip()
        
        if api_key:
            if self.test_weather_key(api_key):
                self.config['api_keys']['weather_api_key'] = api_key
                self.config['features']['enable_weather'] = True
                print("✅ Weather API key configured successfully!")
            else:
                print("❌ Invalid API key. Please check and try again.")
        else:
            print("⏭️ Skipping Weather setup")
    
    def test_weather_key(self, api_key):
        """Test Weather API key"""
        try:
            url = "http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': 'London',
                'appid': api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"Weather API test failed: {e}")
            return False
    
    def setup_news(self):
        """Setup News API key"""
        print("\n📰 News API Setup")
        print("=" * 30)
        print("1. Go to: https://newsapi.org/")
        print("2. Sign up for a free account")
        print("3. Go to your account dashboard")
        print("4. Copy your API key")
        print()
        
        api_key = input("Enter your News API key (or press Enter to skip): ").strip()
        
        if api_key:
            if self.test_news_key(api_key):
                self.config['api_keys']['news_api_key'] = api_key
                self.config['features']['enable_news'] = True
                print("✅ News API key configured successfully!")
            else:
                print("❌ Invalid API key. Please check and try again.")
        else:
            print("⏭️ Skipping News setup")
    
    def test_news_key(self, api_key):
        """Test News API key"""
        try:
            url = "https://newsapi.org/v2/top-headlines"
            params = {
                'apiKey': api_key,
                'country': 'us',
                'pageSize': 1
            }
            
            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"News API test failed: {e}")
            return False
    
    def setup_user_preferences(self):
        """Setup user preferences"""
        print("\n👤 User Preferences")
        print("=" * 30)
        
        name = input(f"Enter your name (current: {self.config['user_preferences']['user_name']}): ").strip()
        if name:
            self.config['user_preferences']['user_name'] = name
        
        wake_word = input(f"Enter wake word (current: {self.config['user_preferences']['wake_word']}): ").strip()
        if wake_word:
            self.config['user_preferences']['wake_word'] = wake_word.lower()
        
        print("✅ User preferences updated!")
    
    def show_status(self):
        """Show current configuration status"""
        print("\n📊 Current Configuration Status")
        print("=" * 40)
        
        # User info
        print(f"👤 User: {self.config['user_preferences']['user_name']}")
        print(f"🗣️ Wake Word: {self.config['user_preferences']['wake_word']}")
        
        # API status
        apis = [
            ("🤖 OpenAI", self.config['api_keys']['openai_api_key']),
            ("🌤️ Weather", self.config['api_keys']['weather_api_key']),
            ("📰 News", self.config['api_keys']['news_api_key']),
            ("📈 Stocks", self.config['api_keys']['stock_api_key'])
        ]
        
        print("\nAPI Keys:")
        for name, key in apis:
            status = "✅ Configured" if key else "❌ Not configured"
            print(f"  {name}: {status}")
        
        # Features
        print("\nFeatures:")
        features = [
            ("🧠 AI Responses", self.config['features']['enable_ai']),
            ("🌤️ Weather Info", self.config['features']['enable_weather']),
            ("📰 News Updates", self.config['features']['enable_news']),
            ("📈 Stock Prices", self.config['features']['enable_stocks'])
        ]
        
        for name, enabled in features:
            status = "✅ Enabled" if enabled else "❌ Disabled"
            print(f"  {name}: {status}")
    
    def run_setup(self):
        """Run the complete setup process"""
        print("🤖 Hello BOB - API Configuration Setup")
        print("=" * 50)
        print("This will help you configure API keys for advanced features.")
        print()
        
        while True:
            print("\nSetup Options:")
            print("1. 🤖 Setup OpenAI (AI responses)")
            print("2. 🌤️ Setup Weather API")
            print("3. 📰 Setup News API")
            print("4. 👤 Configure User Preferences")
            print("5. 📊 Show Current Status")
            print("6. 💾 Save & Exit")
            print("7. ❌ Exit without saving")
            
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '1':
                self.setup_openai()
            elif choice == '2':
                self.setup_weather()
            elif choice == '3':
                self.setup_news()
            elif choice == '4':
                self.setup_user_preferences()
            elif choice == '5':
                self.show_status()
            elif choice == '6':
                self.save_config()
                print("\n🎉 Setup complete! You can now run Production BOB with full features.")
                print("Run: python production_bob.py")
                break
            elif choice == '7':
                print("Exiting without saving changes.")
                break
            else:
                print("Invalid choice. Please try again.")

def main():
    """Main setup function"""
    try:
        setup = APISetup()
        setup.run_setup()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user.")
    except Exception as e:
        print(f"\nSetup error: {e}")

if __name__ == "__main__":
    main()