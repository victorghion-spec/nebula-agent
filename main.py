import os
import re
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware

# --- CONFIGURAÇÃO INICIAL ---
app = FastAPI(title="Nebula Agent v4.4 - Light")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

STATE = {"pending_task": None}

def load_knowledge_base(file_path='knowledge_base.txt'):
    kb = {}
    try:
        # Caminho absoluto para o arquivo no servidor PythonAnywhere
        full_path = f'/home/vmghion/{file_path}'
        with open(full_path, 'r', encoding='utf-8') as f:
            current_topic = None
            for line in f:
                line = line.strip()
                if line.startswith('Tópico:'):
                    current_topic = line.split(':', 1)[1].strip()
                    kb[current_topic] = []
                elif line.startswith('-') and current_topic:
                    kb[current_topic].append(line[1:].strip())
        print(f"✅ Base de Conhecimento carregada com {len(kb)} tópicos.")
    except FileNotFoundError:
        print(f"⚠️  Aviso: Arquivo '{full_path}' não encontrado.")
    return kb

def search_knowledge_base(query, kb):
    words = set(re.findall(r'\w+', query.lower()))
    if not words: return None
    best_match, highest_score = None, 0
    for topic, contents in kb.items():
        topic_words = set(re.findall(r'\w+', topic.lower()))
        content_words = set(re.findall(r'\w+', ' '.join(contents).lower()))
        score = (len(words.intersection(topic_words)) * 3) + len(words.intersection(content_words))
        if score > highest_score:
            highest_score, best_match = score, "\n".join(contents)
    return best_match if highest_score >= 3 else None

KB = load_knowledge_base()
GREETINGS = {"olá": "Olá! Sou a Nebula...", "ola": "Olá! Sou a Nebula...", "oi": "Oi! Tudo pronto por aqui...", "bom dia": "Bom dia!", "boa tarde": "Boa tarde!", "boa noite": "Boa noite!", "tudo bem": "Tudo ótimo, operando em máxima performance! E com você?", "tudo bem?": "Tudo ótimo! E com você?", "e aí": "E aí!", "opa": "Opa!", "como vai": "Vou bem, obrigada por perguntar!", "como vai?": "Vou bem, obrigada por perguntar!"}
CAPABILITY_QUERIES = {"o que você pode fazer", "o que voce pode fazer", "o que você faz", "o que voce faz", "quais suas funções", "me ajude", "ajuda", "help"}

def log_unrecognized_command(command):
    # Caminho absoluto para o arquivo de log
    log_path = '/home/vmghion/unrecognized_commands.txt'
    with open(log_path, "a", encoding="utf-8") as f: f.write(f"{command}\n")

def process_message(message):
    msg_lower = message.lower().strip()

    if msg_lower in GREETINGS: return GREETINGS[msg_lower]
    if msg_lower in CAPABILITY_QUERIES:
        return f"Eu sou uma assistente de conhecimento! No momento, posso responder perguntas sobre: **IA, Python, APIs e Otimização de PC**. Me pergunte algo!"

    kb_answer = search_knowledge_base(message, KB)
    if kb_answer: return f"💡 Da minha base de conhecimento:\n\n{kb_answer}"

    log_unrecognized_command(message)
    return f"Desculpe, não entendi. Tente perguntar 'o que é IA?' ou 'o que você pode fazer' para ver minhas habilidades atuais."

@app.post("/chat")
async def chat(request: Request):
    data = await request.json(); message = data.get("message", "").strip()
    reply = process_message(message)
    return JSONResponse(content={"reply": reply})

# Caminho absoluto para a pasta static
static_path = "/home/vmghion/static"
app.mount("/static", StaticFiles(directory=static_path), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    try:
        # Caminho absoluto para o index.html
        index_path = f"{static_path}/index.html"
        with open(index_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(f"<h1>Erro: Arquivo {index_path} não encontrado.</h1>")

# Importante para o PythonAnywhere encontrar a aplicação
# Certifique-se de que esta linha esteja presente
from main import app as application