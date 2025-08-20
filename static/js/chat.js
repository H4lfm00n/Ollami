// Chat functionality for Ollama interface

class ChatInterface {
    constructor() {
        this.messagesContainer = document.getElementById('messages');
        this.messageInput = document.getElementById('message-input');
        this.sendButton = document.getElementById('send-button');
        this.modelSelect = document.getElementById('model-select');
        this.systemPrompt = document.getElementById('system-prompt');
        this.refreshButton = document.getElementById('refresh-models');
        this.clearButton = document.getElementById('clear-chat');
        this.statusDiv = document.getElementById('status');
        
        this.setupEventListeners();
        this.clearInitialMessage();
    }
    
    setupEventListeners() {
        this.sendButton.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.key === 'Enter') {
                this.sendMessage();
            }
        });
        this.refreshButton.addEventListener('click', () => this.refreshModels());
        this.clearButton.addEventListener('click', () => this.clearChat());
    }
    
    clearInitialMessage() {
        // Remove the initial placeholder message
        const initialMessage = this.messagesContainer.querySelector('.text-center');
        if (initialMessage) {
            initialMessage.remove();
        }
    }
    
    async sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message) return;
        
        const model = this.modelSelect.value;
        const systemPrompt = this.systemPrompt.value.trim();
        
        // Add user message to chat
        this.addMessage(message, 'user');
        this.messageInput.value = '';
        
        // Show typing indicator
        const typingIndicator = this.showTypingIndicator();
        
        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    model: model,
                    message: message,
                    system_prompt: systemPrompt
                })
            });
            
            const data = await response.json();
            
            // Remove typing indicator
            typingIndicator.remove();
            
            if (data.error) {
                this.addMessage(`Error: ${data.error}`, 'error');
            } else if (data.message && data.message.content) {
                this.addMessage(data.message.content, 'assistant');
            } else {
                this.addMessage('No response received from the model.', 'error');
            }
            
        } catch (error) {
            typingIndicator.remove();
            this.addMessage(`Network error: ${error.message}`, 'error');
        }
    }
    
    addMessage(content, type) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type} p-4 max-w-xs lg:max-w-md`;
        messageDiv.textContent = content;
        
        this.messagesContainer.appendChild(messageDiv);
        this.scrollToBottom();
    }
    
    showTypingIndicator() {
        const indicator = document.createElement('div');
        indicator.className = 'typing-indicator';
        indicator.innerHTML = `
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
        `;
        
        this.messagesContainer.appendChild(indicator);
        this.scrollToBottom();
        return indicator;
    }
    
    scrollToBottom() {
        this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
    }
    
    async refreshModels() {
        this.statusDiv.textContent = 'Refreshing models...';
        
        try {
            const response = await fetch('/models');
            const data = await response.json();
            
            // Clear current options
            this.modelSelect.innerHTML = '';
            
            // Add new options
            data.models.forEach(model => {
                const option = document.createElement('option');
                option.value = model;
                option.textContent = model;
                this.modelSelect.appendChild(option);
            });
            
            this.statusDiv.textContent = `Found ${data.models.length} models`;
            setTimeout(() => {
                this.statusDiv.textContent = '';
            }, 3000);
            
        } catch (error) {
            this.statusDiv.textContent = `Error refreshing models: ${error.message}`;
            setTimeout(() => {
                this.statusDiv.textContent = '';
            }, 5000);
        }
    }
    
    clearChat() {
        this.messagesContainer.innerHTML = '';
        this.statusDiv.textContent = 'Chat cleared';
        setTimeout(() => {
            this.statusDiv.textContent = '';
        }, 2000);
    }
}

// Initialize the chat interface when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new ChatInterface();
});
