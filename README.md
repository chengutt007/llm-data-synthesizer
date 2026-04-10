# LLM Data Synthesizer

A full-stack application that converts unstructured text into structured JSON using LLMs (powered by Cerebras AI), and lets you query your stored data with natural language.

## Features
- **Extract Mode**: Paste any unstructured text → AI extracts key entities and saves them as structured JSON.
- **Query Mode**: Ask natural language questions about your stored data — the AI answers based on your saved JSON knowledge base.

## Tech Stack
- **Backend**: Django (Python), Cerebras AI API (free tier)
- **Frontend**: React + Vite

## Setup

### 1. Backend
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate / Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the `backend/` folder:
```
CEREBRAS_API_KEY=your_key_here
```

Get your free key at: https://cloud.cerebras.ai/

```bash
python manage.py migrate
python manage.py runserver
```

### 2. Frontend
```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000` in your browser.
