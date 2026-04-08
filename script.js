const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");

function addMessage(text, type) {
  const msgWrapper = document.createElement("div");
  msgWrapper.classList.add("message", type);

  const bubble = document.createElement("div");
  bubble.classList.add("msg-bubble");
  bubble.textContent = text;

  msgWrapper.appendChild(bubble);
  chatBox.appendChild(msgWrapper);

  chatBox.scrollTop = chatBox.scrollHeight;
}

function addTypingIndicator() {
  const typingWrapper = document.createElement("div");
  typingWrapper.classList.add("message", "ai-message");
  typingWrapper.id = "typingIndicator";

  const bubble = document.createElement("div");
  bubble.classList.add("msg-bubble");
  bubble.textContent = "Arohi is typing...";

  typingWrapper.appendChild(bubble);
  chatBox.appendChild(typingWrapper);
  chatBox.scrollTop = chatBox.scrollHeight;
}

function removeTypingIndicator() {
  const typing = document.getElementById("typingIndicator");
  if (typing) typing.remove();
}

async function sendMsg() {
  const message = userInput.value.trim();
  if (!message) return;

  addMessage(message, "user-message");
  userInput.value = "";
  sendBtn.disabled = true;

  addTypingIndicator();

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message })
    });

    const data = await response.json();

    removeTypingIndicator();

    if (data.reply) {
      addMessage(data.reply, "ai-message");
    } else {
      addMessage("Something went wrong. No reply received.", "ai-message");
    }
  } catch (error) {
    removeTypingIndicator();
    addMessage("Connection error. Please check your server or internet.", "ai-message");
  }

  sendBtn.disabled = false;
  userInput.focus();
}

userInput.addEventListener("keypress", function (e) {
  if (e.key === "Enter") {
    sendMsg();
  }
});