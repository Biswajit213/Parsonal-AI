# Configuration file for Hello BOB
# Add your API keys here

# OpenAI Configuration (OpenRouter)
OPENAI_API_KEY = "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"  # OpenRouter API key
OPENAI_BASE_URL = "https://openrouter.ai/api/v1"  # OpenRouter endpoint
OPENAI_MODEL = "openai/gpt-3.5-turbo"  # Model through OpenRouter
MAX_TOKENS = 150

# Weather API (OpenWeatherMap)
WEATHER_API_KEY = "f738ef0a123a2b8c91a4a28f2c641dca"  # OpenWeatherMap API key
DEFAULT_CITY = "London"

# News API
NEWS_API_KEY = "26d6a3489fa64eb7be84e4e237705211"  # Working key

# Stock API (Alpha Vantage)
STOCK_API_KEY = ""  # Get from https://www.alphavantage.co/support/#api-key

# Voice Settings
VOICE_RATE = 180  # Speech rate (words per minute)
VOICE_VOLUME = 0.9  # Volume level (0.0 to 1.0)

# Recognition Settings
LISTEN_TIMEOUT = 5  # Seconds to wait for speech
PHRASE_TIME_LIMIT = 8  # Max seconds for a single phrase
WAKE_WORD = "hello bob"  # Wake word to activate BOB

# System Settings
ENABLE_SYSTEM_CONTROL = True  # Allow PC control commands
REQUIRE_CONFIRMATION = True  # Require confirmation for dangerous commands