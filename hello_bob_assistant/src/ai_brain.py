"""
AI Brain - Handles OpenAI integration and command processing
"""

import openai
import json
import os
from datetime import datetime
from config.settings import Settings

class AIBrain:
    def __init__(self):
        self.settings = Settings()
        self.setup_openai()
        self.conversation_history = []
        self.system_prompt = self.load_system_prompt()
    
    def setup_openai(self):
        """Initialize OpenAI client"""
        try:
            openai.api_key = self.settings.OPENAI_API_KEY
            self.client = openai.OpenAI(api_key=self.settings.OPENAI_API_KEY)
        except Exception as e:
            print(f"OpenAI setup error: {e}")
            raise
    
    def load_system_prompt(self):
        """Load the system prompt for BOB's personality"""
        return """You are BOB, a helpful personal AI assistant. You have the following characteristics:
        
        - You are friendly, professional, and efficient
        - You can control the user's PC and perform various tasks
        - You provide real-time information when requested
        - You keep responses concise but informative
        - You confirm before performing potentially destructive actions
        - You can work both online and offline (mention when offline features are limited)
        
        Current capabilities:
        - File and folder operations
        - Application control
        - Web searches and information retrieval
        - System monitoring
        - Calendar and reminder management
        - Real-time data (weather, news, etc.)
        
        Always be helpful and ask for clarification if commands are ambiguous."""
    
    def process_command(self, user_input):
        """Process user command through OpenAI"""
        try:
            # Add user input to conversation history
            self.conversation_history.append({
                "role": "user",
                "content": user_input,
                "timestamp": datetime.now().isoformat()
            })
            
            # Prepare messages for OpenAI
            messages = [
                {"role": "system", "content": self.system_prompt}
            ]
            
            # Add recent conversation history (last 10 exchanges)
            recent_history = self.conversation_history[-20:]  # Last 10 user-assistant pairs
            for entry in recent_history:
                messages.append({
                    "role": entry["role"],
                    "content": entry["content"]
                })
            
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model=self.settings.OPENAI_MODEL,
                messages=messages,
                max_tokens=self.settings.MAX_TOKENS,
                temperature=0.7
            )
            
            ai_response = response.choices[0].message.content
            
            # Add AI response to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": ai_response,
                "timestamp": datetime.now().isoformat()
            })
            
            return ai_response
            
        except Exception as e:
            print(f"AI processing error: {e}")
            return "I'm sorry, I'm having trouble processing your request right now."
    
    def analyze_command_intent(self, command):
        """Analyze command to determine intent and extract parameters"""
        try:
            analysis_prompt = f"""
            Analyze this command and return a JSON response with:
            - intent: the main action (e.g., "open_file", "search_web", "system_info", "control_app")
            - parameters: relevant parameters extracted from the command
            - confidence: confidence level (0-1)
            - requires_confirmation: boolean if action needs user confirmation
            
            Command: "{command}"
            
            Return only valid JSON.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": analysis_prompt}],
                max_tokens=200,
                temperature=0.3
            )
            
            return json.loads(response.choices[0].message.content)
            
        except Exception as e:
            print(f"Command analysis error: {e}")
            return {
                "intent": "general_query",
                "parameters": {},
                "confidence": 0.5,
                "requires_confirmation": False
            }
    
    def get_offline_response(self, command):
        """Provide basic responses when offline"""
        offline_responses = {
            "time": f"The current time is {datetime.now().strftime('%I:%M %p')}",
            "date": f"Today is {datetime.now().strftime('%A, %B %d, %Y')}",
            "help": "I'm currently offline. I can still help with basic PC control, file operations, and system information.",
            "status": "I'm running in offline mode. Some features like web search and real-time data are unavailable."
        }
        
        command_lower = command.lower()
        for key, response in offline_responses.items():
            if key in command_lower:
                return response
        
        return "I'm currently offline and cannot process complex requests. Please check your internet connection."
    
    def clear_conversation_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        return "Conversation history cleared."