async function sendMessage() {
    const inputBox = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');
    const userText = inputBox.value.trim();

    if (userText === "") return;

    // Display user message
    const userMsgDiv = document.createElement('div');
    userMsgDiv.className = 'user-msg';
    userMsgDiv.textContent = userText;
    chatBox.appendChild(userMsgDiv);

    inputBox.value = "";

    // Send message to Flask backend
    const response = await fetch("/get", {
        method: "POST",
        headers: {"Content-Type": "application/x-www-form-urlencoded"},
        body: "msg=" + encodeURIComponent(userText)
    });

    const data = await response.json();

    // Display bot message
    const botMsgDiv = document.createElement('div');
    botMsgDiv.className = 'bot-msg';
    botMsgDiv.textContent = data.response;
    chatBox.appendChild(botMsgDiv);

    chatBox.scrollTop = chatBox.scrollHeight;
}
