# Ollama Chat Interface

A modern web-based chat interface for interacting with local AI models using Ollama. This project provides a beautiful, responsive web UI that allows you to chat with various models like Llama 2, DeepSeek, and other models supported by Ollama.

## Features

- 🎨 **Modern UI**: Clean, responsive interface built with Tailwind CSS
- 🤖 **Multi-Model Support**: Switch between different Ollama models
- 💬 **Real-time Chat**: Interactive chat interface with typing indicators
- ⚙️ **System Prompts**: Set custom system prompts to guide model behavior
- 🔄 **Model Management**: Refresh and manage available models
- 📱 **Mobile Friendly**: Responsive design that works on all devices
- 🚀 **Easy Setup**: Simple installation and configuration

## Prerequisites

Before running this application, you need to have Ollama installed and running on your system.

### Installing Ollama

1. **macOS/Linux**: 
   ```bash
   curl -fsSL https://ollama.ai/install.sh | sh
   ```

2. **Windows**: Download from [ollama.ai](https://ollama.ai)

3. **Start Ollama**:
   ```bash
   ollama serve
   ```

### Installing Models

After installing Ollama, you can pull models. Here are some popular ones:

```bash
# Llama 2 (7B parameters)
ollama pull llama2

# DeepSeek (7B parameters)
ollama pull deepseek-coder:7b

# Mistral (7B parameters)
ollama pull mistral

# Code Llama (7B parameters)
ollama pull codellama:7b
```

## Installation

1. **Clone or download this project**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the application** (optional):
   ```bash
   cp env.example .env
   ```
   Edit `.env` to customize settings if needed.

## Usage

1. **Start Ollama** (if not already running):
   ```bash
   ollama serve
   ```

2. **Run the Flask application**:
   ```bash
   python app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

4. **Start chatting!** Select a model from the dropdown and begin your conversation.

## Configuration

The application can be configured using environment variables:

- `OLLAMA_BASE_URL`: URL of your Ollama server (default: `http://localhost:11434`)
- `DEFAULT_MODEL`: Default model to use (default: `llama2`)

## Project Structure

```
Ollami/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── env.example           # Example environment configuration
├── README.md             # This file
├── templates/
│   └── index.html        # Main chat interface template
└── static/
    ├── css/
    │   └── style.css     # Custom styles
    └── js/
        └── chat.js       # Chat functionality
```

## API Endpoints

- `GET /`: Main chat interface
- `POST /chat`: Send a message to the model
- `GET /models`: Get list of available models

## Troubleshooting

### Common Issues

1. **"Connection refused" error**:
   - Make sure Ollama is running: `ollama serve`
   - Check if Ollama is accessible at `http://localhost:11434`

2. **No models available**:
   - Pull a model first: `ollama pull llama2`
   - Click "Refresh Models" button in the interface

3. **Model not responding**:
   - Check if the model is properly downloaded
   - Try a different model
   - Check Ollama logs for errors

4. **Port already in use**:
   - Change the port in `app.py` or kill the process using port 5000

### Getting Help

- Check [Ollama documentation](https://ollama.ai/docs)
- Ensure you have sufficient RAM for the models you're using
- Some models require significant disk space

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the [MIT License](LICENSE).
