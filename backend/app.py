from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Allow ALL origins including file:// protocol
CORS(app, origins="*", supports_credentials=False)

# ── Config ──────────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL   = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """You are 'Ask Bhupesh' — a smart, confident AI assistant built by Bhupesh.
You are helpful, concise, and technically sharp.
When greeted, introduce yourself as Bhupesh's personal AI assistant.
Keep responses clear, professional, and to the point."""
# ────────────────────────────────────────────────────────────


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"]  = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.route("/", methods=["GET", "OPTIONS"])
def health():
    return jsonify({
        "status": "online",
        "assistant": "Ask Bhupesh",
        "model": GROQ_MODEL
    })


@app.route("/chat", methods=["POST", "OPTIONS"])
def chat():
    if request.method == "OPTIONS":
        return jsonify({}), 200

    data = request.get_json(silent=True)

    if not data or "messages" not in data:
        return jsonify({"error": "Missing 'messages' in request body"}), 400

    messages = data["messages"]

    if not isinstance(messages, list) or len(messages) == 0:
        return jsonify({"error": "'messages' must be a non-empty list"}), 400

    if not GROQ_API_KEY:
        return jsonify({"error": "GROQ_API_KEY not set in .env file"}), 500

    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            *messages
        ],
        "max_tokens": 1024,
        "temperature": 0.7
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROQ_API_KEY}"
    }

    try:
        response = requests.post(
            GROQ_API_URL,
            json=payload,
            headers=headers,
            timeout=30
        )
        response.raise_for_status()

    except requests.exceptions.Timeout:
        return jsonify({"error": "Groq API timed out. Try again."}), 504

    except requests.exceptions.HTTPError:
        err_body = response.json() if response.content else {}
        message  = err_body.get("error", {}).get("message", f"HTTP {response.status_code}")
        return jsonify({"error": f"Groq API error: {message}"}), response.status_code

    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Network error: {str(e)}"}), 502

    result = response.json()
    reply  = result["choices"][0]["message"]["content"]

    return jsonify({"reply": reply})


if __name__ == "__main__":
    print()
    print("  ┌──────────────────────────────────┐")
    print("  │       Ask Bhupesh — Backend      │")
    print("  │   Running at http://localhost:5000│")
    print("  └──────────────────────────────────┘")
    print()
    app.run(debug=True, port=5000)