const chatBox = document.getElementById("chat-box");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const clearBtn = document.getElementById("clear-btn");
const welcome = document.getElementById("welcome");
const suggestions = document.querySelectorAll(".suggestion");

let isSending = false;

// Display a message
function addMessage(message, sender) {
    welcome.style.display = "none";

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message", sender);
    messageDiv.textContent = message;

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    return messageDiv;
}

// Send message to Python backend
async function sendMessage(message) {
    if (!message.trim() || isSending) return;

    isSending = true;
    sendBtn.disabled = true;
    clearBtn.disabled = true;

    addMessage(message, "user");

    userInput.value = "";

    const loading = addMessage("TSP AI is thinking...", "bot");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Request failed");
        }

        loading.textContent = data.response;

    } catch (error) {
        loading.textContent =
            "Something went wrong. Please try again.";
        console.error(error);

    } finally {
        isSending = false;
        sendBtn.disabled = false;
        clearBtn.disabled = false;
        userInput.focus();

        chatBox.scrollTop = chatBox.scrollHeight;
    }
}

// Handle message submission
chatForm.addEventListener("submit", function(event) {
    event.preventDefault();

    sendMessage(userInput.value.trim());
});

// Suggested questions
suggestions.forEach(button => {
    button.addEventListener("click", function() {
        sendMessage(button.textContent.trim());
    });
});

// Load saved conversations
async function loadHistory() {
    isSending = true;
    sendBtn.disabled = true;
    clearBtn.disabled = true;

    try {
        const response = await fetch("/history");

        if (!response.ok) {
            throw new Error("Unable to load history");
        }

        const history = await response.json();

        history.forEach(chat => {
            addMessage(chat.message, "user");
            addMessage(chat.response, "bot");
        });

    } catch (error) {
        console.error("Unable to load history:", error);

    } finally {
        isSending = false;
        sendBtn.disabled = false;
        clearBtn.disabled = false;
    }
}

// Clear conversation history
clearBtn.addEventListener("click", async function() {
    if (isSending) return;

    if (!confirm("Clear your conversation history?")) {
        return;
    }

    isSending = true;
    sendBtn.disabled = true;
    clearBtn.disabled = true;

    try {
        const response = await fetch("/clear", {
            method: "POST"
        });

        if (!response.ok) {
            throw new Error("Unable to clear history");
        }

        document.querySelectorAll(".message").forEach(message => {
            message.remove();
        });

        welcome.style.display = "block";
        userInput.value = "";

    } catch (error) {
        alert("Unable to clear conversation history.");

    } finally {
        isSending = false;
        sendBtn.disabled = false;
        clearBtn.disabled = false;
    }
});

// Initialise application
loadHistory();