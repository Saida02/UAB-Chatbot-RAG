function sendMessage() {
    const input = document.getElementById('user-input');
    const message = input.value.trim();

    if (message === '') return; // Ignore empty input

    // Add user message to the chat
    addMessage('user', message);
    input.value = ''; // Clear the input field

    // Generate bot response after a short delay
    setTimeout(() => {
        generateBotResponse(message);
    }, 1000);
}

function addMessage(sender, message) {
    const chatBox = document.getElementById('chat-box');
    const messageElement = document.createElement('div');
    messageElement.className = `message ${sender}`;
    messageElement.textContent = message;
    chatBox.appendChild(messageElement);
    chatBox.scrollTop = chatBox.scrollHeight; // Scroll to the latest message
}

function generateBotResponse(userMessage) {
    let response;

    // Basic keyword-based response logic
    if (userMessage.toLowerCase().includes('hello')) {
        response = 'Hello! How can I assist you today?';
    } else if (userMessage.toLowerCase().includes('how are you')) {
        response = "I'm just a bot, but I'm here to help!";
    } else if (userMessage.toLowerCase().includes('uab')) {
        response = 'UAB is a great university!';
    } else {
        response = "I'm not sure how to respond to that.";
    }

    // Add bot response to the chat
    addMessage('bot', response);
}
