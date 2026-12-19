# AURA AI

A lightweight, premium-looking AI chatbot built with **Python**, **Streamlit**, and the official **Google Gemini SDK (`google-genai`)**.

> *Your Intelligence. Your Imagination. One AI.*

## Features

- **Default Gemini model:** `gemini-3.5-flash-lite` (with `gemini-3.1-flash-lite` and `gemini-flash-lite-latest` selectable in **Settings**).
- Dark-mode commercial UI with purple-to-blue gradient accents and responsive layout (desktop, tablet, mobile).
- Collapsible sidebar with **AURA AI** branding, **New Chat**, **Recent Chats** (session history), **Clear Chat**, **Settings** (model & creativity), and Gemini-powered indicator.
- Interactive welcome screen with 4 clickable suggestion cards.
- ChatGPT-style conversation bubbles (user right, AI left), Markdown & code block support, streaming responses, and a native **Copy** popover per response.
- Full session conversation memory for natural follow-up questions.
- Zero databases, zero extra frameworks, minimal RAM/CPU footprint.

## Project Structure

```text
app.py
requirements.txt
README.md
.streamlit/
    secrets.toml.example
.gitignore
```

## Setup & Installation

1. **Install dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```

2. **Configure your Gemini API key** (choose one method):
   - **Streamlit secrets (recommended for local dev):** Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and replace the placeholder with your key from [Google AI Studio](https://aistudio.google.com/apikey):
     ```toml
     GEMINI_API_KEY = "YOUR_API_KEY_HERE"
     ```
   - **Environment variable (recommended for Render / cloud hosting):**
     - Windows PowerShell: `$env:GEMINI_API_KEY="YOUR_API_KEY_HERE"`
     - macOS/Linux: `export GEMINI_API_KEY="YOUR_API_KEY_HERE"`

3. **Run the app:**
   ```bash
   streamlit run app.py
   ```
   *(If `streamlit.exe` is blocked by Windows policy, run `python -m streamlit run app.py`.)*

## Deploying on Render

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`
- **Health Check Path:** `/_stcore/health`
- **Environment Variable:** Set `GEMINI_API_KEY` in the Render dashboard (never commit real keys).
- **Recommended Python:** 3.11+ (tested on 3.14).
