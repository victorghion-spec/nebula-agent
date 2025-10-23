from static.automation.knowledge.controller import process_message

def execute_user_message(message):
    try:
        response = process_message(message)
        return response
    except Exception as e:
        return f"Erro ao processar mensagem: {str(e)}"
