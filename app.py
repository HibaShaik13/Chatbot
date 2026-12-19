import logging, os, streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
GEMINI_API_KEY = (os.getenv("GEMINI_API_KEY") or "").strip()
MODEL = "gemini-3.1-flash-lite"

st.set_page_config(page_title="AURA AI", page_icon="✦", layout="centered", initial_sidebar_state="collapsed")

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
:root{--bg:#0a0b12;--card:rgba(255,255,255,.045);--bdr:rgba(255,255,255,.1);--txt:#f1f5f9;--mut:#94a3b8;--acc:linear-gradient(135deg,#7c3aed,#3b82f6)}
.stApp{background:radial-gradient(ellipse 80% 42% at 50% -10%,rgba(124,58,237,.18),rgba(59,130,246,.07) 52%,transparent 75%),var(--bg);color:var(--txt)}
.stApp,.stMarkdown p,.stMarkdown li,textarea,input{font-family:'Inter',system-ui,-apple-system,sans-serif}
header[data-testid="stHeader"],section[data-testid="stSidebar"],[data-testid="collapsedControl"],#MainMenu,footer,[data-testid="stAppDeployButton"]{display:none!important}
.block-container{max-width:780px;padding:1.25rem 1.1rem 6.8rem}
.aura-brand{display:flex;align-items:center;gap:11px;min-height:42px}
.aura-logo{width:36px;height:36px;border-radius:10px;background:var(--acc);display:flex;align-items:center;justify-content:center;flex-shrink:0;box-shadow:0 0 18px rgba(124,58,237,.35)}
.aura-name{font-size:1.1rem;font-weight:700;letter-spacing:-.02em;color:#fff;line-height:1.15}
.aura-pill{display:inline-flex;align-items:center;gap:6px;font-size:.7rem;color:#c4b5fd;line-height:1.2;margin-top:2px}
.aura-dot{width:6px;height:6px;border-radius:50%;background:#34d399;box-shadow:0 0 7px #34d399;flex-shrink:0}
.st-key-new_chat .stButton>button{background:var(--acc)!important;border:none!important;color:#fff!important;border-radius:10px;font-weight:600;padding:.45rem 1rem;min-height:38px;white-space:nowrap;box-shadow:0 4px 14px rgba(99,102,241,.28)}
.st-key-new_chat .stButton>button:hover{filter:brightness(1.08)}
.aura-sep{border:none;border-top:1px solid var(--bdr);margin:.75rem 0 1rem}
.aura-hero{text-align:center;margin:13vh auto 2rem;max-width:600px}
.aura-h1{font-size:clamp(1.75rem,4vw,2.65rem);font-weight:700;letter-spacing:-.03em;line-height:1.16;margin:0 0 .75rem;background:linear-gradient(135deg,#fff 18%,#c4b5fd 60%,#60a5fa 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.aura-sub{font-size:clamp(.93rem,1.7vw,1.03rem);color:var(--mut);line-height:1.55;margin:0}
[data-testid="stChatMessage"]{background:transparent;padding:.35rem 0;margin-bottom:.4rem;gap:.65rem;align-items:flex-start}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]){flex-direction:row-reverse}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"]{background:linear-gradient(135deg,rgba(124,58,237,.32),rgba(59,130,246,.25));border:1px solid rgba(139,92,246,.4);border-radius:16px 16px 4px 16px;padding:.7rem 1rem;max-width:80%;width:fit-content;margin-left:auto;overflow-wrap:anywhere}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"]{background:var(--card);border:1px solid var(--bdr);border-radius:16px 16px 16px 4px;padding:.8rem 1rem;max-width:90%;overflow-wrap:anywhere}
[data-testid="stChatMessageContent"] pre{overflow-x:auto;max-width:100%;border-radius:10px}
[data-testid="stChatMessageAvatarUser"],[data-testid="stChatMessageAvatarAssistant"]{width:32px;height:32px;flex-shrink:0;border-radius:10px}
[data-testid="stChatMessageAvatarUser"]{background:var(--acc)!important;color:#fff!important}
[data-testid="stChatMessageAvatarAssistant"]{background:#191b2e!important;border:1px solid rgba(139,92,246,.4)!important;color:#c4b5fd!important}
[data-testid="stBottom"]{background:linear-gradient(to top,var(--bg) 72%,transparent)!important;padding:.55rem 0 .85rem}
[data-testid="stChatInput"]{border-radius:18px!important;background:#131420!important;border:1px solid rgba(255,255,255,.14)!important;box-shadow:0 8px 26px rgba(0,0,0,.38)}
[data-testid="stChatInput"]:focus-within{border-color:rgba(139,92,246,.65)!important;box-shadow:0 0 0 2px rgba(139,92,246,.22),0 8px 26px rgba(0,0,0,.45)!important}
@media(max-width:640px){.block-container{padding:.9rem .75rem 6rem}.aura-hero{margin:8vh auto 1.4rem}[data-testid="stChatMessageContent"]{max-width:94%!important}}
</style>"""
st.markdown(CSS, unsafe_allow_html=True)

def friendly_error(err):
    logging.warning("Gemini API request failed (%s)", type(err).__name__)
    s = str(err).lower()
    if "404" in s or "not_found" in s: return "The configured Gemini model is currently unavailable."
    if "401" in s or "403" in s or "api_key" in s or "api key" in s or "permission_denied" in s: return "Invalid or unauthorized Gemini API key. Please check your configuration."
    if "429" in s or "quota" in s or "resource_exhausted" in s: return "Rate limit or quota reached. Please wait a moment and try again."
    if "503" in s or "unavailable" in s: return "Gemini is temporarily busy. Please try again in a moment."
    if "timeout" in s or "connection" in s or "network" in s: return "Network error while contacting Gemini. Please try again."
    return "Sorry, I couldn't generate a response right now. Please try again."

st.session_state.setdefault("msgs", [])

left, right = st.columns([4, 1], vertical_alignment="center")
with left:
    st.markdown('<div class="aura-brand"><div class="aura-logo"><svg width="19" height="19" viewBox="0 0 24 24" fill="none"><path d="M12 2L14.6 9.4L22 12L14.6 14.6L12 22L9.4 14.6L2 12L9.4 9.4L12 2Z" fill="white"/></svg></div><div><div class="aura-name">AURA AI</div><div class="aura-pill"><span class="aura-dot"></span>Powered by Gemini</div></div></div>', unsafe_allow_html=True)
with right:
    with st.container(key="new_chat"):
        if st.button("＋ New Chat", width="stretch"):
            st.session_state.msgs = []
            st.rerun()
st.markdown('<hr class="aura-sep">', unsafe_allow_html=True)

if not st.session_state.msgs:
    st.markdown('<div class="aura-hero"><h1 class="aura-h1">Your Intelligence. Your Imagination. One AI.</h1><p class="aura-sub">Welcome to AURA AI. Ask anything and explore without limits.</p></div>', unsafe_allow_html=True)
else:
    for m in st.session_state.msgs:
        with st.chat_message(m["role"]):
            if m.get("err"):
                st.error(m["text"])
            else:
                st.markdown(m["text"])

prompt = st.chat_input("Message AURA AI...")
if prompt:
    st.session_state.msgs.append({"role": "user", "text": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        if not GEMINI_API_KEY:
            reply, err = "Gemini API key is missing. Add `GEMINI_API_KEY` to your `.env` file or Render environment variables.", True
            st.error(reply)
        else:
            try:
                client = genai.Client(api_key=GEMINI_API_KEY, http_options=types.HttpOptions(timeout=20000))
                history = [m for m in st.session_state.msgs if not m.get("err")][-20:]
                contents = [types.Content(role="user" if m["role"] == "user" else "model", parts=[types.Part.from_text(text=m["text"])]) for m in history]
                cfg = types.GenerateContentConfig(temperature=0.7, system_instruction="You are AURA AI, a friendly, fast, and helpful AI assistant. Respond clearly using clean Markdown.")
                with st.spinner("Thinking..."):
                    stream = client.models.generate_content_stream(model=MODEL, contents=contents, config=cfg)
                    raw = st.write_stream(chunk.text for chunk in stream if chunk.text)
                reply = raw if isinstance(raw, str) else "".join(str(x) for x in raw or [])
                err = False
                if not reply.strip():
                    reply, err = "I didn't receive a response. Please try again.", True
                    st.error(reply)
            except Exception as exc:
                reply, err = friendly_error(exc), True
                st.error(reply)
        st.session_state.msgs.append({"role": "assistant", "text": reply, "err": err})
    st.rerun()
