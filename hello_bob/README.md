# Hello BOB - Personal AI Assistant 🤖

A powerful voice-controlled AI assistant that can control your PC, provide information, and help with daily tasks.

## 🚀 Quick Start

### Option 1: Smart Launcher (Recommended)
```bash
# Double-click Start_BOB.bat or run:
python launch_bob.py
```
The smart launcher will detect your configuration and recommend the best version.

### Option 2: Direct Launch
```bash
# Choose your preferred version:
python gui_bob.py          # Visual interface (recommended for daily use)
python production_bob.py   # Full-featured (requires API setup)
python improved_bob.py     # Advanced system control
python app.py             # Basic version
```

### Option 3: Automated Setup
```bash
python setup_bob.py       # Install dependencies and create shortcuts
python api_setup.py       # Configure API keys for advanced features
```

## 🎯 Available Versions

| Version | Features | Best For | Requirements |
|---------|----------|----------|--------------|
| **app.py** | Basic voice commands, simple responses | Getting started, testing | Basic packages |
| **gui_bob.py** | Visual interface, real-time status | Daily use, user-friendly | Basic packages |
| **improved_bob.py** | Advanced system control, better recognition | Power users | All packages |
| **enhanced_bob.py** | OpenAI integration, smart conversations | AI-powered responses | OpenAI API key |
| **production_bob.py** | Full-featured, all capabilities, logging | Production use | All APIs |

### 🛠️ Utility Scripts
- **launch_bob.py** - Smart launcher that recommends the best version
- **setup_bob.py** - Automated installation and configuration
- **api_setup.py** - Interactive API key configuration
- **test_bob.py** - Component testing and diagnostics

## ✨ Current Features

### 🎤 Voice Control
- ✅ Wake word detection ("Hello BOB")
- ✅ Natural speech recognition
- ✅ Text-to-speech responses
- ✅ Continuous listening mode

### 💻 System Control
- ✅ Open applications (Notepad, Calculator, Browser)
- ✅ Window management (minimize, maximize, close)
- ✅ Volume control (up, down, mute)
- ✅ Screenshots and system info
- ✅ File operations and searches

### 🌐 Information & Web
- ✅ Time and date queries
- ✅ Web searches
- ✅ System monitoring
- ✅ Real-time data (with API setup)

### 🎨 User Interface
- ✅ Command-line interface
- ✅ Modern GUI with real-time updates
- ✅ Smart launcher with auto-detection
- ✅ Conversation history and logging
- ✅ Quick action buttons
- ✅ System status monitoring
- ✅ Interactive API setup wizard

### 🔧 Advanced Features
- ✅ Plugin architecture (extensible)
- ✅ Comprehensive error handling
- ✅ Automatic conversation saving
- ✅ Multi-threaded processing
- ✅ Configuration management
- ✅ Diagnostic tools

## 🔧 Configuration

### Basic Setup
The assistant works out of the box with default settings.

### Advanced Configuration
Edit `bob_config.json` or `config.py`:

```json
{
  "user_preferences": {
    "user_name": "Your Name",
    "wake_word": "hello bob",
    "voice_rate": 180,
    "voice_volume": 0.9
  },
  "api_keys": {
    "openai_api_key": "your-key-here",
    "weather_api_key": "your-weather-key",
    "news_api_key": "your-news-key"
  }
}
```

### API Keys (Optional)
- **OpenAI**: Get from [platform.openai.com](https://platform.openai.com/api-keys)
- **Weather**: Get from [openweathermap.org](https://openweathermap.org/api)
- **News**: Get from [newsapi.org](https://newsapi.org/)

## 🎮 Usage Examples

### Voice Commands
```
"Hello BOB"                    # Wake up BOB
"What time is it?"            # Get current time
"Open calculator"             # Launch calculator
"Take a screenshot"           # Capture screen
"Volume up"                   # Increase volume
"System info"                 # Show system status
"Search for Python tutorials" # Web search
"Minimize window"             # Window control
"Lock computer"               # Security
"Goodbye"                     # Exit BOB
```

### GUI Interface
- Click "Start Listening" for continuous voice mode
- Use quick action buttons for common tasks
- Type commands in the text input
- View conversation history in real-time

## 🛠️ Development Roadmap

### ✅ Phase 1: Core Foundation (Complete)
- Basic voice recognition and TTS
- Simple command processing
- Application launching
- GUI interface

### 🔄 Phase 2: Enhanced Control (In Progress)
- Advanced system operations
- File management
- Window automation
- Volume and media control

### 📋 Phase 3: AI Integration (Next)
- OpenAI GPT integration
- Context-aware conversations
- Learning user preferences
- Smart command interpretation

### 🌐 Phase 4: Data Services (Planned)
- Weather information
- News updates
- Calendar integration
- Email management

### 🔮 Phase 5: Advanced Features (Future)
- Offline AI capabilities
- Custom voice commands
- Plugin system
- Multi-language support

## Troubleshooting

**Microphone Issues:**
- Check microphone permissions
- Ensure microphone is set as default
- Try running as administrator

**Voice Recognition Problems:**
- Speak clearly and at normal pace
- Reduce background noise
- Check internet connection (Google Speech API)

**Installation Issues:**
- Install Visual Studio Build Tools for PyAudio
- Use `pip install --upgrade pip` first
- Try `pip install pyaudio --force-reinstall`

## Contributing

This is a learning project. Feel free to:
- Add new voice commands
- Improve recognition accuracy
- Add new integrations
- Enhance the AI responses