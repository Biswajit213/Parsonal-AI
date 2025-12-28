"""
Data Fetcher - Handles real-time data retrieval from various APIs
"""

import requests
import json
from datetime import datetime
import feedparser
from config.settings import Settings

class DataFetcher:
    def __init__(self):
        self.settings = Settings()
        self.session = requests.Session()
        self.session.timeout = 10
    
    def get_weather(self, city="London"):
        """Get current weather information"""
        try:
            if not self.settings.WEATHER_API_KEY:
                return "Weather API key not configured."
            
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': self.settings.WEATHER_API_KEY,
                'units': 'metric'
            }
            
            response = self.session.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            weather_info = f"""Weather in {data['name']}:
            Temperature: {data['main']['temp']}°C
            Feels like: {data['main']['feels_like']}°C
            Condition: {data['weather'][0]['description'].title()}
            Humidity: {data['main']['humidity']}%
            Wind Speed: {data['wind']['speed']} m/s"""
            
            return weather_info
            
        except requests.RequestException as e:
            return f"Error fetching weather data: {str(e)}"
        except Exception as e:
            return f"Weather service error: {str(e)}"
    
    def get_news(self, category="general", count=5):
        """Get latest news headlines"""
        try:
            if not self.settings.NEWS_API_KEY:
                return "News API key not configured."
            
            url = "https://newsapi.org/v2/top-headlines"
            params = {
                'apiKey': self.settings.NEWS_API_KEY,
                'category': category,
                'country': 'us',
                'pageSize': count
            }
            
            response = self.session.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if data['status'] != 'ok':
                return "Error fetching news."
            
            news_items = []
            for article in data['articles']:
                news_items.append(f"• {article['title']}")
            
            return f"Latest {category} news:\n" + "\n".join(news_items)
            
        except requests.RequestException as e:
            return f"Error fetching news: {str(e)}"
        except Exception as e:
            return f"News service error: {str(e)}"
    
    def search_web(self, query):
        """Perform web search using DuckDuckGo API"""
        try:
            url = "https://api.duckduckgo.com/"
            params = {
                'q': query,
                'format': 'json',
                'no_html': '1',
                'skip_disambig': '1'
            }
            
            response = self.session.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('AbstractText'):
                return f"Search result for '{query}':\n{data['AbstractText']}"
            elif data.get('RelatedTopics'):
                results = []
                for topic in data['RelatedTopics'][:3]:
                    if isinstance(topic, dict) and 'Text' in topic:
                        results.append(f"• {topic['Text']}")
                
                if results:
                    return f"Search results for '{query}':\n" + "\n".join(results)
            
            return f"No detailed results found for '{query}'. You might want to search manually."
            
        except requests.RequestException as e:
            return f"Error performing web search: {str(e)}"
        except Exception as e:
            return f"Search service error: {str(e)}"
    
    def get_time_info(self, timezone="UTC"):
        """Get current time information"""
        try:
            url = f"http://worldtimeapi.org/api/timezone/{timezone}"
            response = self.session.get(url)
            response.raise_for_status()
            
            data = response.json()
            datetime_str = data['datetime']
            dt = datetime.fromisoformat(datetime_str.replace('Z', '+00:00'))
            
            return f"Current time in {timezone}: {dt.strftime('%Y-%m-%d %H:%M:%S')}"
            
        except requests.RequestException:
            # Fallback to local time
            return f"Current local time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        except Exception as e:
            return f"Time service error: {str(e)}"
    
    def get_stock_price(self, symbol):
        """Get stock price information"""
        try:
            # Using Alpha Vantage API (free tier)
            if not self.settings.STOCK_API_KEY:
                return "Stock API key not configured."
            
            url = "https://www.alphavantage.co/query"
            params = {
                'function': 'GLOBAL_QUOTE',
                'symbol': symbol,
                'apikey': self.settings.STOCK_API_KEY
            }
            
            response = self.session.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if 'Global Quote' in data:
                quote = data['Global Quote']
                price = quote['05. price']
                change = quote['09. change']
                change_percent = quote['10. change percent']
                
                return f"{symbol} Stock Price: ${price} (Change: {change} / {change_percent})"
            else:
                return f"Could not fetch stock data for {symbol}"
                
        except requests.RequestException as e:
            return f"Error fetching stock data: {str(e)}"
        except Exception as e:
            return f"Stock service error: {str(e)}"
    
    def get_crypto_price(self, crypto="bitcoin"):
        """Get cryptocurrency price"""
        try:
            url = f"https://api.coingecko.com/api/v3/simple/price"
            params = {
                'ids': crypto,
                'vs_currencies': 'usd',
                'include_24hr_change': 'true'
            }
            
            response = self.session.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if crypto in data:
                price = data[crypto]['usd']
                change = data[crypto].get('usd_24h_change', 0)
                
                return f"{crypto.title()} Price: ${price:,.2f} (24h change: {change:.2f}%)"
            else:
                return f"Could not fetch price for {crypto}"
                
        except requests.RequestException as e:
            return f"Error fetching crypto data: {str(e)}"
        except Exception as e:
            return f"Crypto service error: {str(e)}"
    
    def check_internet_connection(self):
        """Check if internet connection is available"""
        try:
            response = self.session.get("https://www.google.com", timeout=5)
            return response.status_code == 200
        except:
            return False