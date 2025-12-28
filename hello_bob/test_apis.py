"""
Test API Connections
Quick test to verify all API keys are working
"""

import json
import requests

def load_config():
    """Load configuration"""
    with open('bob_config.json', 'r') as f:
        return json.load(f)

def test_openai():
    """Test OpenAI API via OpenRouter"""
    try:
        config = load_config()
        api_key = config['api_keys']['openai_api_key']
        base_url = config['api_keys'].get('openrouter_base_url', 'https://openrouter.ai/api/v1')
        
        if not api_key:
            print("❌ OpenAI: No API key configured")
            return False
        
        from openai import OpenAI
        client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",  # OpenRouter format
            messages=[{"role": "user", "content": "Hello! I'm BOB, your AI assistant."}],
            max_tokens=20
        )
        
        print("✅ OpenAI (OpenRouter): Connection successful")
        print(f"   Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ OpenAI (OpenRouter): Connection failed - {e}")
        return False

def test_weather():
    """Test Weather API"""
    try:
        config = load_config()
        api_key = config['api_keys']['weather_api_key']
        
        if not api_key:
            print("❌ Weather: No API key configured")
            return False
        
        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {
            'q': 'London',
            'appid': api_key,
            'units': 'metric'
        }
        
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        
        data = response.json()
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        
        print("✅ Weather: Connection successful")
        print(f"   London: {temp}°C, {desc}")
        return True
        
    except Exception as e:
        print(f"❌ Weather: Connection failed - {e}")
        return False

def test_news():
    """Test News API"""
    try:
        config = load_config()
        api_key = config['api_keys']['news_api_key']
        
        if not api_key:
            print("❌ News: No API key configured")
            return False
        
        url = "https://newsapi.org/v2/top-headlines"
        params = {
            'apiKey': api_key,
            'country': 'us',
            'pageSize': 2
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if data['status'] == 'ok' and data.get('articles'):
            headline = data['articles'][0]['title']
            print("✅ News: Connection successful")
            print(f"   Latest: {headline[:60]}...")
            return True
        else:
            print(f"❌ News: API response issue - {data.get('message', 'No articles')}")
            return False
            
    except Exception as e:
        print(f"❌ News: Connection failed - {e}")
        return False

def main():
    """Test all APIs"""
    print("🔍 Testing API Connections")
    print("=" * 40)
    
    results = []
    results.append(test_openai())
    results.append(test_weather())
    results.append(test_news())
    
    print("\n" + "=" * 40)
    successful = sum(results)
    total = len(results)
    
    print(f"📊 Results: {successful}/{total} APIs working")
    
    if successful == total:
        print("🎉 All APIs are working! You can use Production BOB with full features.")
    elif successful > 0:
        print("⚠️ Some APIs are working. BOB will work with limited features.")
    else:
        print("❌ No APIs are working. BOB will work in basic mode only.")
    
    print("\nNext steps:")
    print("- Run: python production_bob.py (for full features)")
    print("- Run: python gui_bob.py (for basic features)")

if __name__ == "__main__":
    main()