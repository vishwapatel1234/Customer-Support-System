document.addEventListener('DOMContentLoaded', () => {
    const chatDisplay = document.getElementById('chat-display');
    const messageInput = document.getElementById('message-input');
    const sendBtn = document.getElementById('send-btn');
    const typingIndicator = document.getElementById('typing-indicator');

    // Constants
    const API_URL = 'http://localhost:8000/chat';

    // Focus input on load
    messageInput.focus();

    // Event Listeners
    sendBtn.addEventListener('click', sendMessage);
    messageInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    async function sendMessage() {
        const text = messageInput.value.trim();
        if (!text) return;

        // Clear input
        messageInput.value = '';

        // Add User Message
        addMessage(text, 'user');

        // Show typing indicator
        showTyping(true);

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: text }),
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const data = await response.json();

            // Artificial delay for realism if response is too fast (optional, can be removed)
            // await new Promise(resolve => setTimeout(resolve, 500)); 

            // Add Bot Message
            addMessage(data.reply, 'bot', false, data.source);

        } catch (error) {
            console.error('Error:', error);
            addMessage("Sorry, I'm having trouble connecting to the server. Please try again later.", 'bot', true);
        } finally {
            showTyping(false);
        }
    }

    function addMessage(text, sender, isError = false, source = null) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', `${sender}-message`);

        const avatarDiv = document.createElement('div');
        avatarDiv.classList.add('avatar');

        const icon = document.createElement('i');
        icon.classList.add('fa-solid', sender === 'user' ? 'fa-user' : 'fa-robot');
        avatarDiv.appendChild(icon);

        const contentDiv = document.createElement('div');
        contentDiv.classList.add('message-content');

        // Source Badge (Bot only)
        if (sender === 'bot' && source) {
            const badge = document.createElement('span');
            badge.textContent = source.toUpperCase();
            badge.style.fontSize = '0.75em';
            badge.style.fontWeight = 'bold';
            badge.style.padding = '2px 6px';
            badge.style.borderRadius = '4px';
            badge.style.marginRight = '8px';
            badge.style.color = '#fff';
            badge.style.display = 'inline-block';
            badge.style.marginBottom = '4px';

            // Color coding
            if (source.includes('rule')) badge.style.backgroundColor = '#3b82f6'; // Blue
            else if (source.includes('rag')) badge.style.backgroundColor = '#8b5cf6'; // Purple
            else if (source.includes('llm')) badge.style.backgroundColor = '#10b981'; // Green
            else if (source.includes('cache')) badge.style.backgroundColor = '#f59e0b'; // Orange
            else badge.style.backgroundColor = '#6b7280'; // Gray

            contentDiv.appendChild(badge);
        }

        const p = document.createElement('p');
        p.textContent = text;
        if (isError) p.style.color = '#ef4444';

        const timestamp = document.createElement('span');
        timestamp.classList.add('timestamp');
        const now = new Date();
        timestamp.textContent = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

        contentDiv.appendChild(p);
        contentDiv.appendChild(timestamp);

        if (sender === 'user') {
            messageDiv.appendChild(contentDiv);
            messageDiv.appendChild(avatarDiv);
        } else {
            messageDiv.appendChild(avatarDiv);
            messageDiv.appendChild(contentDiv);
        }

        chatDisplay.appendChild(messageDiv);
        scrollToBottom();
    }

    function showTyping(show) {
        if (show) {
            typingIndicator.classList.remove('hidden');
        } else {
            typingIndicator.classList.add('hidden');
        }
        scrollToBottom();
    }

    function scrollToBottom() {
        chatDisplay.scrollTop = chatDisplay.scrollHeight;
    }
});
