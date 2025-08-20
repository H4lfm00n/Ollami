@echo off
REM Ollama Chat Interface Startup Script for Windows

echo 🤖 Starting Ollama Chat Interface...
echo ==================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH. Please install Python first.
    pause
    exit /b 1
)

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ pip is not installed. Please install pip first.
    pause
    exit /b 1
)

REM Install dependencies if requirements.txt exists
if exist requirements.txt (
    echo 📦 Installing Python dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install dependencies. Please check your Python environment.
        pause
        exit /b 1
    )
)

REM Check if Ollama is running
echo 🔍 Checking if Ollama is running...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Ollama doesn't seem to be running.
    echo    Please start Ollama with: ollama serve
    echo    Then run this script again.
    echo.
    echo    To install Ollama, visit: https://ollama.ai
    pause
    exit /b 1
) else (
    echo ✅ Ollama is running!
)

echo.
echo 🚀 Starting the web interface...
echo    The application will be available at: http://localhost:5000
echo    Press Ctrl+C to stop the server
echo.

REM Start the Flask application
python app.py

pause
