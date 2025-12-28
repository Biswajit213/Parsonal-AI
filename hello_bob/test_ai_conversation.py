"""
Test AI Conversation - Quick demo of OpenRouter integration
"""

import json
from openai import OpenAI

def test_ai_conversation():
    """Test AI conversation via OpenRouter"""
    try:
        # Load config
        with open('bob_config.json', 'r') as f:
            config = json.load(f)
        
        api_key = config['api_keys']['openai_api_key']
        base_url = config['api_keys']['openrouter_base_url']
        
        # Initialize OpenAI client with OpenRouter
        client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        
        print("🤖 Testing AI Conversation via OpenRouter")
        print("=" * 50)
        
        # Test conversations
        test_messages = [
            "Hello! I'm BOB, your AI assistant. How are you today?",
            "What can you help me with?",
            "Tell me a fun fact about artificial intelligence.",
            "How would you describe yourself as an AI assistant?"
        ]
        
        for i, message in enumerate(test_messages, 1):
            print(f"\n💬 Test {i}: {message}")
            
            response = client.chat.completions.create(
                model="openai/gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are BOB, a helpful AI assistant. Be friendly and conversational."},
                    {"role": "user", "content": message}
                ],
                max_tokens=100,
                temperature=0.7
            )
            
            ai_response = response.choices[0].message.content
            print(f"🧠 BOB: {ai_response}")
        
        print("\n" + "=" * 50)
        print("✅ AI Conversation Test Complete!")
        print("🎉 OpenRouter integration is working perfectly!")
        
        return True
        
    except Exception as e:
        print(f"❌ AI Conversation Test Failed: {e}")
        return False

if __name__ == "__main__":
    test_ai_conversation()