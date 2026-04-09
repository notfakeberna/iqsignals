from flask import Flask, render_template, jsonify, request
from datetime import datetime
import random

app = Flask(__name__)

# Sinais simulados (futuramente virão do bot local)
signals = []

pairs = ["EURUSD-OTC", "GBPJPY-OTC"]
strategies = {
    "EURUSD-OTC": "Suporte/Resistência",
    "GBPJPY-OTC": "Suporte/Resistência",
}

@app.route("/")
def index():
    return render_template("index.html", strategies=strategies)

@app.route("/api/signals", methods=["GET"])
def get_signals():
    return jsonify(signals[-20:])  # últimos 20 sinais

@app.route("/api/signal", methods=["POST"])
def receive_signal():
    data = request.json
    signal = {
        "pair": data.get("pair"),
        "action": data.get("action"),
        "stake": data.get("stake", 10),
        "strategy": data.get("strategy"),
        "time": datetime.now().strftime("%H:%M:%S"),
        "status": "Aguardando execução"
    }
    signals.append(signal)
    return jsonify({"status": "ok", "signal": signal})

if __name__ == "__main__":
    app.run(debug=True)
