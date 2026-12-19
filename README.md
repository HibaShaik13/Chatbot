# AURA AI

A fast, lightweight AI chatbot built with **Python**, **Streamlit**, **python-dotenv**, and the official **Google Gemini SDK (`google-genai`)**.

> *Your Intelligence. Your Imagination. One AI.*

## Features

- Clean dark theme with purple and blue accents and responsive layout.
- Minimal interface: **AURA AI** branding, **Powered by Gemini** indicator, **New Chat** button, chat area, and rounded bottom message input.
- Fast streaming responses using **`gemini-3.1-flash-lite`**.
- Natural follow-up conversation context within the current session (no saved chat history or database).
- Clean Markdown and code block formatting with friendly error handling.

## Project Structure

```text
app.py
requirements.txt
README.md
.streamlit/
    secrets.toml.example
.gitignore
```

## Setup & Local Run

1. **Install dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```

2. **Configure your API key** in a local `.env` file (never commit `.env`):
   ```env
   GEMINI_API_KEY=YOUR_API_KEY_HERE
   ```

3. **Run the app:**
   ```bash
   python -m streamlit run app.py
   ```

## Deploying on Render

Local `.env` files are gitignored and **not** deployed automatically. Set `GEMINI_API_KEY` as an environment variable in your Render dashboard:

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`
- **Health Check Path:** `/_stcore/health`
- **Environment Variable:** `GEMINI_API_KEY`
