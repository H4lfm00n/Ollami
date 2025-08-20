#!/bin/bash

# Ollama Chat Interface Startup Script

echo "🤖 Starting Ollama Chat Interface..."
echo "=================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3 first."
    exit 1
fi

# Install dependencies if requirements.txt exists
if [ -f "requirements.txt" ]; then
    echo "📦 Installing Python dependencies..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install dependencies. Please check your Python environment."
        exit 1
    fi
fi

# Check if Ollama is running
echo "🔍 Checking if Ollama is running..."
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "✅ Ollama is running!"
else
    echo "⚠️  Ollama doesn't seem to be running."
    echo "   Please start Ollama with: ollama serve"
    echo "   Then run this script again."
    echo ""
    echo "   To install Ollama, visit: https://ollama.ai"
    exit 1
fi

# Check for available models
echo "📋 Checking available models..."
models=$(curl -s http://localhost:11434/api/tags | jq -r '.models[].name' 2>/dev/null)
if [ -z "$models" ]; then
    echo "⚠️  No models found. You may want to pull a model first:"
    echo "   ollama pull llama2"
    echo "   ollama pull deepseek-coder:7b"
    echo "   ollama pull mistral"
else
    echo "✅ Found models:"
    echo "$models" | while read -r model; do
        echo "   - $model"
    done
fi

echo ""
echo "🚀 Starting the web interface..."
echo "   The application will be available at: http://localhost:5000"
echo "   Press Ctrl+C to stop the server"
echo ""

# Start the Flask application
python3 app.py
