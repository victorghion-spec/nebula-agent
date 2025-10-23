// ===============================
// Nebula Chat Frontend Script
// ===============================

document.addEventListener("DOMContentLoaded", () => {
    const chatBox = document.getElementById("chat-box");
    const userInput = document.getElementById("userInput");
    const sendBtn = document.getElementById("sendBtn");

    // Função para adicionar mensagens no chat
    function addMessage(sender, text) {
        const msgDiv = document.createElement("div");
        msgDiv.classList.add("msg", sender === "user" ? "user-msg" : "bot-msg");

        const bubble = document.createElement("div");
        bubble.classList.add("bubble");
        bubble.textContent = text;

        msgDiv.appendChild(bubble);
        chatBox.appendChild(msgDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    // Enviar mensagem
    async function sendMessage() {
        const message = userInput.value.trim();
        if (!message) return;

        // Adiciona mensagem do usuário
        addMessage("user", message);
        userInput.value = "";

        try {
            const response = await fetch("/chat", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ message }),
            });

            const data = await response.json();

            // Exibe resposta da IA
            addMessage("bot", data.response || "Sem resposta no momento.");
        } catch (error) {
            addMessage("bot", "⚠️ Erro de conexão com o servidor.");
            console.error("Erro:", error);
        }
    }

    // Eventos
    sendBtn.addEventListener("click", sendMessage);
    userInput.addEventListener("keypress", (e) => {
        if (e.key === "Enter") sendMessage();
    });

    // Mensagem inicial da Nebula
    addMessage("bot", "🌌 Olá! Eu sou a Nebula, sua assistente de automação. Como posso ajudar hoje?");
});
