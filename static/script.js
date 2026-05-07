const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");

function addMessage(text, type) {
    const msg = document.createElement("div");
    msg.className = "message " + type;
    msg.innerText = text;
    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    addMessage(text, "user");
    userInput.value = "";

    const loading = document.createElement("div");
    loading.className = "message bot";
    loading.innerText = "Thinking...";
    chatBox.appendChild(loading);

    const response = await fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: text})
    });

    const data = await response.json();

    loading.remove();
    addMessage(data.reply, "bot");
}

userInput.addEventListener("keypress", e => {
    if (e.key === "Enter") sendMessage();
});