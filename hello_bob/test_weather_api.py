"""
Test Weather API - Quick test of OpenWeatherMap integration
"""

import json
import requests

def test_weather_api():
    """Test weather API with the provided key"""
    try:
        # Load config
        with open('bob_config.json', 'r') as f:
            config = json.load(f)
        
        api_key = config['api_keys']['weather_api_key']
        
        if not api_key:
            print("❌ No weather API key configured")
            return False
        
        print("🌤️ Testing Weather API")
        print("=" * 40)
        print(f"API Key: {api_key[:8]}...{api_key[-4:]}")
        
        # Test different cities
        cities = ["London", "New York", "Tokyo", "Paris", "Sydney"]
        
        for city in cities:
            print(f"\n🌍 Testing weather for {city}...")
            
            url = "http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                temp = data['main']['temp']
                feels_like = data['main']['feels_like']
                desc = data['weather'][0]['description']
                humidity = data['main']['humidity']
                
                print(f"   ✅ {city}: {temp}°C (feels like {feels_like}°C)")
                print(f"      Condition: {desc.title()}")
                print(f"      Humidity: {humidity}%")
            else:
                print(f"   ❌ {city}: Error {response.status_code} - {response.text}")
                return False
        
        print("\n" + "=" * 40)
        print("✅ Weather API Test Complete!")
        print("🎉 OpenWeatherMap integration is working perfectly!")
        
        return True
        
    except Exception as e:
        print(f"❌ Weather API Test Failed: {e}")
        return False

if __name__ == "__main__":
    test_weather_api()