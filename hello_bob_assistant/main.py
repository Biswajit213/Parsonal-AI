#!/usr/bin/env python3
"""
Hello BOB - Personal AI Assistant
Main entry point for the assistant
"""

import threading
import time
from src.voice_handler import VoiceHandler
from src.ai_brain import AIBrain
from src.system_controller import SystemController
from src.data_fetcher import DataFetcher
from config.settings import Settings

class HelloBOB:
    def __init__(self):
        self.settings = Settings()
        self.voice_handler = VoiceHandler()
        self.ai_brain = AIBrain()
        self.system_controller = SystemController()
        self.data_fetcher = DataFetcher()
        self.is_listening = False
        self.is_running = True
        
    def start(self):
        """Start the assistant"""
        print("Hello BOB is starting up...")
        self.voice_handler.speak("Hello! BOB is ready to assist you.")
        
        # Start listening in a separate thread
        listen_thread = threading.Thread(target=self.listen_loop)
        listen_thread.daemon = True
        listen_thread.start()
        
        try:
            while self.is_running:
                time.sleep(0.1)
        except KeyboardInterrupt:
            self.shutdown()
    
    def listen_loop(self):
        """Main listening loop"""
        while self.is_running:
            try:
                # Listen for wake word "Hello BOB"
                audio_input = self.voice_handler.listen_for_wake_word()
                
                if audio_input and "hello bob" in audio_input.lower():
                    self.voice_handler.speak("Yes, how can I help you?")
                    
                    # Listen for command
                    command = self.voice_handler.listen_for_command()
                    if command:
                        self.process_command(command)
                        
            except Exception as e:
                print(f"Error in listen loop: {e}")
                time.sleep(1)
    
    def process_command(self, command):
        """Process user command"""
        try:
            # Get AI response
            ai_response = self.ai_brain.process_command(command)
            
            # Check if it's a system command
            if self.system_controller.is_system_command(command):
                result = self.system_controller.execute_command(command)
                response = f"{ai_response} {result}"
            else:
                response = ai_response
            
            # Speak the response
            self.voice_handler.speak(response)
            
        except Exception as e:
            error_msg = "Sorry, I encountered an error processing your request."
            print(f"Command processing error: {e}")
            self.voice_handler.speak(error_msg)
    
    def shutdown(self):
        """Shutdown the assistant"""
        print("Shutting down Hello BOB...")
        self.voice_handler.speak("Goodbye!")
        self.is_running = False

if __name__ == "__main__":
    assistant = HelloBOB()
    assistant.start()