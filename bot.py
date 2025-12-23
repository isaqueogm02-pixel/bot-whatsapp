from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/bot", methods=["POST"])
def bot():
    msg = request.values.get("Body", "").strip().lower()
    resp = MessagingResponse()

    
    um = ("1", "um", "Um", "ver produtos", "Ver produtos", "produtos", "Produtos")
    dois = ("2", "dois", "Dois", "horarios", "horários", "Horários", "Horarios")
    tres = ("3", "tres", "três", "Tres", "Três", "falar com atendente", "Falar com atendente", "atendente", "Atendente")

    if msg in ("oi", "olá", "ola"):
        resp.message(
            "Olá! Bem-vindo(a) ao atendimento ao cliente GAUDIUM\n\n"
            "O que procura?\n"
            "1. Ver produtos\n"
            "2. Horário\n"
            "3. Falar com atendente"
        )

    elif msg in um:
        resp.message("Temos roupas, acessórios e presentes!")

    elif msg in dois:
        resp.message("Atendimento humano: Seg a Sex, 9h às 18h")

    elif msg in tres:
        resp.message("Um atendente vai falar com você em breve!")

    else:
        resp.message("Não entendi. Digite *oi* para começar ou escolha um item")

    return str(resp)

if __name__ == "__main__":
    import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

