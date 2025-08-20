from flask import Flask, render_template, request, jsonify
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Ollama API configuration
OLLAMA_BASE_URL = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
DEFAULT_MODEL = os.getenv('DEFAULT_MODEL', 'llama2')

def get_available_models():
    """Get list of available models from Ollama"""
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags")
        if response.status_code == 200:
            models = response.json().get('models', [])
            return [model['name'] for model in models]
        return []
    except Exception as e:
        print(f"Error fetching models: {e}")
        return []

def chat_with_model(model_name, message, system_prompt=""):
    """Send a chat message to the specified Ollama model"""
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
        
        payload["messages"].append({
            "role": "user",
            "content": message
        })
        
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API request failed with status {response.status_code}"}
            
    except Exception as e:
        return {"error": f"Error communicating with Ollama: {str(e)}"}

@app.route('/')
def index():
    """Main page with chat interface"""
    models = get_available_models()
    return render_template('index.html', models=models, default_model=DEFAULT_MODEL)

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests"""
    data = request.get_json()
    model_name = data.get('model', DEFAULT_MODEL)
    message = data.get('message', '')
    system_prompt = data.get('system_prompt', '')
    
    if not message:
        return jsonify({"error": "Message is required"}), 400
    
    response = chat_with_model(model_name, message, system_prompt)
    return jsonify(response)

@app.route('/models')
def models():
    """Get available models"""
    models_list = get_available_models()
    return jsonify({"models": models_list})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
