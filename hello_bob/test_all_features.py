"""
Test All Features - Comprehensive test of Hello BOB capabilities
"""

import json
import requests
from openai import OpenAI

def test_all_features():
    """Test all major features"""
    print("🤖 Hello BOB - Complete Feature Test")
    print("=" * 50)
    
    # Load config
    with open('bob_config.json', 'r') as f:
        config = json.load(f)
    
    results = []
    
    # Test 1: AI Conversation
    print("\n🧠 Testing AI Conversation...")
    try:
        client = OpenAI(
            api_key=config['api_keys']['openai_api_key'],
            base_url=config['api_keys']['openrouter_base_url']
        )
        
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are BOB, a helpful AI assistant."},
                {"role": "user", "content": "Hello BOB! Tell me what you can do in one sentence."}
            ],
            max_tokens=50
        )
        
        ai_response = response.choices[0].message.content
        print(f"   ✅ AI Response: {ai_response}")
        results.append(("AI Conversation", True))
        
    except Exception as e:
        print(f"   ❌ AI Error: {e}")
        results.append(("AI Conversation", False))
    
    # Test 2: Weather Information
    print("\n🌤️ Testing Weather Information...")
    try:
        api_key = config['api_keys']['weather_api_key']
        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {
            'q': 'London',
            'appid': api_key,
            'units': 'metric'
        }
        
        response = requests.get(url, params=params, timeout=5)
        data = response.json()
        
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        print(f"   ✅ Weather: London is {temp}°C, {desc}")
        results.append(("Weather Information", True))
        
    except Exception as e:
        print(f"   ❌ Weather Error: {e}")
        results.append(("Weather Information", False))
    
    # Test 3: News Headlines
    print("\n📰 Testing News Headlines...")
    try:
        api_key = config['api_keys']['news_api_key']
        url = "https://newsapi.org/v2/top-headlines"
        params = {
            'apiKey': api_key,
            'country': 'us',
            'pageSize': 2
        }
        
        response = requests.get(url, params=params, timeout=5)
        data = response.json()
        
        if data['status'] == 'ok' and data.get('articles'):
            headline = data['articles'][0]['title']
            print(f"   ✅ News: {headline[:50]}...")
            results.append(("News Headlines", True))
        else:
            print(f"   ❌ News: No articles available")
            results.append(("News Headlines", False))
        
    except Exception as e:
        print(f"   ❌ News Error: {e}")
        results.append(("News Headlines", False))
    
    # Test 4: System Information
    print("\n💻 Testing System Information...")
    try:
        import psutil
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        print(f"   ✅ System: CPU {cpu}%, Memory {memory.percent}%")
        results.append(("System Information", True))
        
    except Exception as e:
        print(f"   ❌ System Error: {e}")
        results.append(("System Information", False))
    
    # Test 5: Voice Components
    print("\n🎤 Testing Voice Components...")
    try:
        import speech_recognition as sr
        import pyttsx3
        
        # Test speech recognition
        recognizer = sr.Recognizer()
        mics = sr.Microphone.list_microphone_names()
        
        # Test text-to-speech
        tts = pyttsx3.init()
        voices = tts.getProperty('voices')
        
        print(f"   ✅ Voice: {len(mics)} microphones, {len(voices)} voices available")
        results.append(("Voice Components", True))
        
    except Exception as e:
        print(f"   ❌ Voice Error: {e}")
        results.append(("Voice Components", False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 FEATURE TEST RESULTS")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for feature, status in results:
        status_icon = "✅" if status else "❌"
        print(f"{status_icon} {feature}")
        if status:
            passed += 1
    
    print(f"\n🎯 Overall Score: {passed}/{total} features working ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("🎉 PERFECT! All features are working flawlessly!")
        print("🚀 Your Hello BOB is ready for production use!")
    elif passed >= total * 0.8:
        print("🌟 EXCELLENT! Most features are working great!")
        print("🔧 Minor tweaks needed for full functionality.")
    else:
        print("⚠️ Some features need attention.")
        print("🛠️ Check API keys and system configuration.")
    
    # Feature showcase
    print(f"\n🎯 HELLO BOB CAPABILITIES:")
    print("🧠 Real AI conversations via OpenRouter")
    print("🌤️ Live weather data from OpenWeatherMap") 
    print("📰 Real-time news from NewsAPI")
    print("💻 Complete system control and monitoring")
    print("🎤 Voice recognition and text-to-speech")
    print("🎨 Professional GUI interface")
    print("⚙️ Smart configuration management")
    print("📊 Comprehensive logging and diagnostics")
    
    return passed == total

if __name__ == "__main__":
    test_all_features()