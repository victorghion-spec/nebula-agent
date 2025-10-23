import json
import datetime
import os

def load_commands():
    with open("static/automation/knowledge/commands.json", "r", encoding="utf-8") as f:
        return json.load(f)

def process_message(message):
    commands = load_commands()

    if "hora" in message.lower():
        return datetime.datetime.now().strftime("Agora são %H:%M:%S.")
    elif "abrir navegador" in message.lower():
        os.system("start chrome")
        return "Abrindo o navegador..."
    elif "oi" in message.lower() or "olá" in message.lower():
        return "Oi! Eu sou a Nebula 💫 — como posso te ajudar?"
    else:
        return "Ainda não aprendi isso, mas posso tentar pesquisar mais!"
