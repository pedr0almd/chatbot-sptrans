from flask import Flask, request, jsonify, render_template
from chatbot.data_loader import carregar_dados
from chatbot.engine import Chatbot
from chatbot.preprocess import preprocessamento

app = Flask(__name__)

dados = carregar_dados()
bot = Chatbot(dados, preprocessamento)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    body = request.get_json()
    pergunta = body.get("pergunta", "").strip()

    if not pergunta:
        return jsonify({"resposta": "Por favor, envie uma pergunta válida."}), 400
    
    resposta = bot.responder(pergunta)
    return jsonify({"resposta": resposta})

if __name__ == "__main__":
    app.run(debug=True)