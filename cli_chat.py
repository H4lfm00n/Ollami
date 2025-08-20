#!/usr/bin/env python3
"""
Command-line chat interface for Ollama models
"""

import requests
import json
import os
import sys
from dotenv import load_dotenv

load_dotenv()

class OllamaCLI:
    def __init__(self):
        self.base_url = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
        self.default_model = os.getenv('DEFAULT_MODEL', 'llama2')
        self.conversation_history = []
        
    def get_available_models(self):
        """Get list of available models"""
        try:
            response = requests.get(f"{self.base_url}/api/tags")
            if response.status_code == 200:
                models = response.json().get('models', [])
                return [model['name'] for model in models]
            return []
        except Exception as e:
            print(f"Error fetching models: {e}")
            return []
    
    def chat_with_model(self, model_name, message, system_prompt=""):
        """Send a chat message to the specified model"""
        try:
            payload = {
                "model": model_name,
                "messages": []
            }
            
            if system_prompt:
                payload["messages"].append({
                    "role": "system",
                    "content": system_prompt
                })
            
            # Add conversation history
            payload["messages"].extend(self.conversation_history)
            
            payload["messages"].append({
                "role": "user",
                "content": message
            })
            
            response = requests.post(
                f"{self.base_url}/api/chat",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"API request failed with status {response.status_code}"}
                
        except Exception as e:
            return {"error": f"Error communicating with Ollama: {str(e)}"}
    
    def print_models(self):
        """Print available models"""
        models = self.get_available_models()
        if models:
            print("\n📋 Available models:")
            for i, model in enumerate(models, 1):
                print(f"  {i}. {model}")
        else:
            print("\n❌ No models found. Make sure Ollama is running and you have pulled some models.")
            print("   Try: ollama pull llama2")
    
    def select_model(self):
        """Let user select a model"""
        models = self.get_available_models()
        if not models:
            print("No models available. Using default model.")
            return self.default_model
        
        if len(models) == 1:
            print(f"Using the only available model: {models[0]}")
            return models[0]
        
        print("\n🤖 Select a model:")
        for i, model in enumerate(models, 1):
            print(f"  {i}. {model}")
        
        while True:
            try:
                choice = input(f"\nEnter choice (1-{len(models)}) or press Enter for default ({self.default_model}): ").strip()
                if not choice:
                    return self.default_model
                
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(models):
                    return models[choice_idx]
                else:
                    print(f"Please enter a number between 1 and {len(models)}")
            except ValueError:
                print("Please enter a valid number")
    
    def run(self):
        """Main chat loop"""
        print("🤖 Ollama CLI Chat Interface")
        print("=" * 40)
        
        # Check if Ollama is running
        try:
            requests.get(f"{self.base_url}/api/tags", timeout=5)
        except:
            print("❌ Cannot connect to Ollama. Make sure it's running with: ollama serve")
            return
        
        # Select model
        model = self.select_model()
        print(f"\n✅ Using model: {model}")
        
        # Optional system prompt
        system_prompt = input("\n💭 Enter system prompt (optional, press Enter to skip): ").strip()
        
        print("\n💬 Start chatting! Type 'quit', 'exit', or 'bye' to end the conversation.")
        print("   Type 'clear' to clear conversation history.")
        print("   Type 'models' to see available models.")
        print("-" * 60)
        
        while True:
            try:
                # Get user input
                user_input = input("\n👤 You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("\n👋 Goodbye!")
                    break
                
                if user_input.lower() == 'clear':
                    self.conversation_history = []
                    print("🗑️  Conversation history cleared.")
                    continue
                
                if user_input.lower() == 'models':
                    self.print_models()
                    continue
                
                if not user_input:
                    continue
                
                # Send message to model
                print("🤖 Assistant: ", end="", flush=True)
                
                response = self.chat_with_model(model, user_input, system_prompt)
                
                if "error" in response:
                    print(f"❌ Error: {response['error']}")
                elif "message" in response and "content" in response["message"]:
                    assistant_message = response["message"]["content"]
                    print(assistant_message)
                    
                    # Add to conversation history
                    self.conversation_history.append({
                        "role": "user",
                        "content": user_input
                    })
                    self.conversation_history.append({
                        "role": "assistant",
                        "content": assistant_message
                    })
                    
                    # Keep only last 10 messages to prevent context overflow
                    if len(self.conversation_history) > 20:
                        self.conversation_history = self.conversation_history[-20:]
                else:
                    print("❌ Unexpected response format from model")
                    
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")

def main():
    cli = OllamaCLI()
    cli.run()

if __name__ == "__main__":
    main()
