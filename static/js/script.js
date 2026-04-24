document.addEventListener('DOMContentLoaded', () => {
    // --- Existing Chatbot Logic ---
    const userInput = document.getElementById('userInput');
    const sendButton = document.getElementById('sendButton');
    const chatBox = document.getElementById('chat-box');
    const loadingIndicator = document.getElementById('loading-indicator');

    const sendMessage = async () => {
        if (!userInput || !chatBox) return; // Only run if chat elements exist
        const messageText = userInput.value.trim();
        if (messageText === '') return;

        const userMessageElem = document.createElement('div');
        userMessageElem.className = 'message user-message';
        userMessageElem.innerHTML = `<p>${messageText}</p>`;
        chatBox.appendChild(userMessageElem);

        userInput.value = '';
        if(loadingIndicator) loadingIndicator.classList.remove('hidden');
        chatBox.scrollTop = chatBox.scrollHeight;

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: messageText }),
            });
            const data = await response.json();
            const aiMessageElem = document.createElement('div');
            aiMessageElem.className = 'message ai-message';
            aiMessageElem.innerHTML = `<p>${data.response}</p>`;
            chatBox.appendChild(aiMessageElem);
        } catch (error) {
            console.error('Error fetching chat response:', error);
        } finally {
            if(loadingIndicator) loadingIndicator.classList.add('hidden');
            chatBox.scrollTop = chatBox.scrollHeight;
        }
    };

    if (sendButton) sendButton.addEventListener('click', sendMessage);
    if (userInput) userInput.addEventListener('keypress', (e) => e.key === 'Enter' && sendMessage());

    // --- NEW: Grammar Checker Logic ---
    const grammarButton = document.getElementById('grammarButton');
    if (grammarButton) {
        grammarButton.addEventListener('click', async () => {
            const text = document.getElementById('grammarInput').value;
            const resultDiv = document.getElementById('grammarResult');
            if (!text) return;
            resultDiv.innerHTML = '<div class="dot-flashing"></div>';
            const response = await fetch('/check_grammar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text: text })
            });
            const data = await response.json();
            // Using pre to preserve whitespace and formatting from the AI
            resultDiv.innerHTML = `<pre>${data.correction}</pre>`;
        });
    }

    // --- NEW: Translator Logic ---
    const translateButton = document.getElementById('translateButton');
    if (translateButton) {
        translateButton.addEventListener('click', async () => {
            const text = document.getElementById('translatorInput').value;
            const targetLang = document.getElementById('targetLang').value;
            const resultDiv = document.getElementById('translationResult');
            if (!text) return;
            resultDiv.innerHTML = '<div class="dot-flashing"></div>';
            const response = await fetch('/translate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text, target_lang: targetLang })
            });
            const data = await response.json();
            resultDiv.innerText = data.translation;
        });
    }
    
    // --- NEW: Idiom Explainer Logic ---
    const idiomButton = document.getElementById('idiomButton');
    if (idiomButton) {
        idiomButton.addEventListener('click', async () => {
            const phrase = document.getElementById('idiomInput').value;
            const resultDiv = document.getElementById('idiomResult');
            if (!phrase) return;
            resultDiv.innerHTML = '<div class="dot-flashing"></div>';
            const response = await fetch('/explain_idiom', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ phrase })
            });
            const data = await response.json();
            resultDiv.innerHTML = `<pre>${data.explanation}</pre>`;
        });
    }
});