from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import requests, os

load_dotenv()
app = Flask(__name__)
CORS(app)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

@app.route("/")
def health():
    return jsonify({"status": "ok"})

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    messages = data.get("messages", [])

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "openai/gpt-oss-20b",
        "messages": messages,
        "max_tokens": 1024
    }

    res = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers=headers,
        json=payload
    )

    if not res.ok:
        return jsonify({"error": res.text}), res.status_code

    reply = res.json()["choices"][0]["message"]["content"]
    return jsonify({"reply": reply})

@app.route("/models")
def list_models():
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
    res = requests.get("https://api.groq.com/openai/v1/models", headers=headers)
    return res.json()

if __name__ == "__main__":
    app.run(debug=True, port=5000)