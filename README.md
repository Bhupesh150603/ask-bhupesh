# Ask Bhupesh — AI Chat Assistant

A personal AI chatbot built by **Bhupesh**, powered by [xAI's Grok](https://x.ai) and a Python Flask backend.

## Tech Stack

| Layer    | Technology         |
|----------|--------------------|
| Frontend | HTML, CSS, JS      |
| Backend  | Python, Flask      |
| AI Model | Grok-3 (xAI API)  |

## Project Structure

```
ask-bhupesh/
├── backend/
│   ├── app.py              # Flask API server
│   ├── requirements.txt    # Python dependencies
│   ├── .env.example        # Environment variable template
│   └── .env                # Your secret key (DO NOT push)
├── frontend/
│   └── index.html          # Full UI (HTML + CSS + JS)
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/your-username/ask-bhupesh.git
cd ask-bhupesh
```

### 2. Set up the backend

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure your API key

```bash
# Copy the example file
cp .env.example .env

# Open .env and add your real Grok API key
# Get it from: https://console.x.ai
GROK_API_KEY=your_real_key_here
```

### 4. Run the backend

```bash
python app.py
# Running at http://localhost:5000
```

### 5. Open the frontend

Double-click `frontend/index.html` in your browser. That's it!

## API Endpoints

| Method | Endpoint | Description          |
|--------|----------|----------------------|
| GET    | `/`      | Health check         |
| POST   | `/chat`  | Send a chat message  |

### POST `/chat` — Example

**Request:**
```json
{
  "messages": [
    { "role": "user", "content": "Hello!" }
  ]
}
```

**Response:**
```json
{
  "reply": "Hi! I'm Ask Bhupesh, your AI assistant. How can I help?"
}
```

## Security

- API key is stored in `.env` — never committed to GitHub
- `.gitignore` blocks `.env` automatically
- All AI calls happen server-side through Flask — key is never exposed to the browser

---

Built with by **Bhupesh**