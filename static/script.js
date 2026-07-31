
const micBtn = document.getElementById('micBtn');
const sendBtn = document.getElementById('sendBtn');
const textInput = document.getElementById('textInput');
const chatBox = document.getElementById('chatBox');
const typingIndicator = document.getElementById('typing-indicator');
const botStatus = document.getElementById('bot-status');

function scrollToBottom() {
    chatBox.scrollTop = chatBox.scrollHeight;
}

function addUserMessage(message) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message user-message';
    messageDiv.innerHTML = `<div class="message-content">${message}</div>`;
    chatBox.appendChild(messageDiv);
    scrollToBottom();
}

function addBotMessage(message) {
    hideTypingIndicator();
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';
    messageDiv.innerHTML = `<div class="message-content">${message}</div>`;
    chatBox.appendChild(messageDiv);
    scrollToBottom();

    // Browser Text-to-Speech
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
        const utterance = new SpeechSynthesisUtterance(message);
        utterance.lang = 'hi-IN';
        window.speechSynthesis.speak(utterance);
    }
}

function showTypingIndicator() {
    typingIndicator.style.display = 'flex';
    scrollToBottom();
}

function hideTypingIndicator() {
    typingIndicator.style.display = 'none';
}

function toggleMicUI(isListening) {
    if (isListening) {
        micBtn.classList.add('listening');
        micBtn.innerText = '🔴';
        botStatus.innerText = 'Listening... (Boliye)';
        botStatus.style.color = '#d32f2f';
    } else {
        micBtn.classList.remove('listening');
        micBtn.innerText = '🎤';
        botStatus.innerText = 'Online';
        botStatus.style.color = '#00e676';
    }
}

// --- Backend Request Handler ---
function handleUserQuery(query) {
    if (!query || !query.trim()) return;
    
    addUserMessage(query);
    showTypingIndicator();

    fetch('/api/ask', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: query })
    })
    .then(response => response.json())
    .then(data => {
        addBotMessage(data.response);
    })
    .catch((error) => {
        console.error('Error:', error);
        addBotMessage("Server se connect karne mein dikkat ho rahi hai.");
    });
}

// --- Text Input Listeners ---
sendBtn.addEventListener('click', () => {
    const query = textInput.value;
    if (query.trim()) {
        textInput.value = '';
        handleUserQuery(query);
    }
});

textInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        const query = textInput.value;
        if (query.trim()) {
            textInput.value = '';
            handleUserQuery(query);
        }
    }
});

// --- Advanced Speech Recognition Setup ---
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

if (SpeechRecognition) {
    const recognition = new SpeechRecognition();
    recognition.continuous = false;      // false rakha hai taaki sentence khatam hote hi process ho jaye
    recognition.lang = 'hi-IN';          // Hindi/Hinglish ke liye best support
    recognition.interimResults = false;

    let manualStop = false;

    micBtn.addEventListener('click', () => {
        try {
            if (micBtn.classList.contains('listening')) {
                manualStop = true;
                recognition.stop();
            } else {
                manualStop = false;
                recognition.start();
            }
        } catch (err) {
            console.log("Mic toggle error: ", err);
        }
    });

    recognition.onstart = () => {
        toggleMicUI(true);
    };

    recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        manualStop = true; // Message milne par rok dein taaki dubara auto-start na ho
        recognition.stop();
        toggleMicUI(false);
        handleUserQuery(transcript);
    };

    recognition.onerror = (event) => {
        console.error("Speech error: ", event.error);
        if (event.error !== 'aborted') {
            toggleMicUI(false);
        }
    };

    recognition.onend = () => {
        if (!manualStop) {
            // Agar user ne khud band nahi kiya aur chup rehne ki wajah se band hua, toh dobara start karne ki koshish karein
            try {
                recognition.start();
                return;
            } catch (e) {
                console.log("Restart error:", e);
            }
        }
        toggleMicUI(false);
    };

} else {
    micBtn.style.display = 'none';
    alert("Brave/Chrome mein Speech Recognition supported nahi hai.");
}