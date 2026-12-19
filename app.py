import os, pathlib, streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="AURA AI", page_icon="✦", layout="wide", initial_sidebar_state="expanded")

MODELS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-flash-lite-latest"]

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
:root{--bg:#09090f;--side:#0f101a;--card:rgba(255,255,255,.04);--bdr:rgba(255,255,255,.1);--txt:#f1f5f9;--mut:#94a3b8;--acc:linear-gradient(135deg,#7c3aed,#3b82f6)}
.stApp{background:radial-gradient(ellipse 80% 42% at 50% -10%,rgba(124,58,237,.18),rgba(59,130,246,.07) 50%,transparent 75%),var(--bg);color:var(--txt)}
.stApp,.stMarkdown p,.stMarkdown li,textarea,input{font-family:'Inter',system-ui,-apple-system,sans-serif}
header[data-testid="stHeader"]{background:transparent!important}
#MainMenu,footer,[data-testid="stAppDeployButton"]{display:none!important}
section[data-testid="stSidebar"]{background:var(--side);border-right:1px solid var(--bdr)}
section[data-testid="stSidebar"] [data-testid="stSidebarContent"]{padding:1rem .9rem 1.2rem}
section[data-testid="stSidebar"] .stButton>button{min-height:40px;width:100%;border-radius:10px;border:1px solid var(--bdr);background:rgba(255,255,255,.03);color:var(--txt);justify-content:flex-start;text-align:left;padding:.5rem .75rem;line-height:1.25;transition:border-color .15s,background .15s}
section[data-testid="stSidebar"] .stButton>button p{font-size:.86rem;margin:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
section[data-testid="stSidebar"] .stButton>button:hover{border-color:rgba(139,92,246,.55);background:rgba(139,92,246,.12)}
.st-key-new_chat .stButton>button{background:var(--acc)!important;border:none!important;color:#fff!important;justify-content:center!important;font-weight:600;box-shadow:0 4px 16px rgba(99,102,241,.3)}
.st-key-new_chat .stButton>button:hover{filter:brightness(1.08)}
.st-key-del_chat .stButton>button:hover{border-color:rgba(248,113,113,.55);background:rgba(239,68,68,.12);color:#fecaca}
.aura-brand{display:flex;align-items:center;gap:12px;padding:.2rem 0 1rem;margin-bottom:.35rem;border-bottom:1px solid var(--bdr)}
.aura-logo{width:38px;height:38px;border-radius:11px;background:var(--acc);display:flex;align-items:center;justify-content:center;flex-shrink:0;box-shadow:0 0 18px rgba(124,58,237,.38)}
.aura-name{font-size:1.12rem;font-weight:700;letter-spacing:-.02em;color:#fff;line-height:1.2}
.aura-tag{font-size:.66rem;color:var(--mut);letter-spacing:.06em;text-transform:uppercase;line-height:1.25;margin-top:2px}
.aura-sec{font-size:.68rem;font-weight:600;color:#64748b;letter-spacing:.08em;text-transform:uppercase;margin:1rem 0 .4rem;line-height:1.2}
.aura-badge{display:flex;align-items:center;justify-content:center;gap:8px;padding:.5rem .75rem;border-radius:999px;background:rgba(124,58,237,.1);border:1px solid rgba(139,92,246,.3);font-size:.75rem;color:#c4b5fd;margin-top:1rem;line-height:1.2}
.aura-dot{width:7px;height:7px;border-radius:50%;background:#34d399;flex-shrink:0;box-shadow:0 0 8px #34d399}
.block-container{max-width:860px;padding:2rem 1.25rem 7rem}
.aura-hero{text-align:center;margin:6vh auto 2rem;max-width:660px}
.aura-pill{display:inline-block;padding:.3rem .85rem;border-radius:999px;border:1px solid rgba(139,92,246,.35);background:rgba(124,58,237,.1);color:#c4b5fd;font-size:.78rem;font-weight:500;margin-bottom:1rem}
.aura-h1{font-size:clamp(1.8rem,4vw,2.8rem);font-weight:700;letter-spacing:-.03em;line-height:1.15;margin:0 0 .8rem;background:linear-gradient(135deg,#fff 18%,#c4b5fd 60%,#60a5fa 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.aura-sub{font-size:clamp(.92rem,1.7vw,1.04rem);color:var(--mut);line-height:1.55;margin:0}
.st-key-cards .stButton>button{min-height:94px;height:auto;width:100%;border-radius:14px;background:var(--card);border:1px solid var(--bdr);color:var(--txt);text-align:left;align-items:flex-start;justify-content:flex-start;padding:.95rem 1.1rem;white-space:pre-line;line-height:1.45;transition:border-color .15s,background .15s}
.st-key-cards .stButton>button p{font-size:.9rem;font-weight:500;margin:0;color:#e2e8f0;white-space:pre-line}
.st-key-cards .stButton>button:hover{border-color:rgba(139,92,246,.55);background:linear-gradient(135deg,rgba(124,58,237,.14),rgba(59,130,246,.08))}
[data-testid="stChatMessage"]{background:transparent;padding:.4rem 0;margin-bottom:.35rem;gap:.7rem;align-items:flex-start}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]){flex-direction:row-reverse}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"]{background:linear-gradient(135deg,rgba(124,58,237,.32),rgba(59,130,246,.24));border:1px solid rgba(139,92,246,.4);border-radius:16px 16px 4px 16px;padding:.75rem 1rem;max-width:80%;width:fit-content;margin-left:auto;overflow-wrap:anywhere}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"]{background:var(--card);border:1px solid var(--bdr);border-radius:16px 16px 16px 4px;padding:.85rem 1.05rem;max-width:90%;overflow-wrap:anywhere}
[data-testid="stChatMessageContent"] pre{overflow-x:auto;max-width:100%}
[data-testid="stChatMessageAvatarUser"],[data-testid="stChatMessageAvatarAssistant"]{width:32px;height:32px;flex-shrink:0;border-radius:10px}
[data-testid="stChatMessageAvatarUser"]{background:var(--acc)!important;color:#fff!important}
[data-testid="stChatMessageAvatarAssistant"]{background:#191b2e!important;border:1px solid rgba(139,92,246,.4)!important;color:#c4b5fd!important}
[data-testid="stPopover"]>button{border:1px solid var(--bdr);background:rgba(255,255,255,.03);color:var(--mut);border-radius:8px;font-size:.74rem;padding:.2rem .6rem;min-height:28px;margin-top:.35rem;line-height:1.2}
[data-testid="stPopover"]>button:hover{color:#fff;border-color:rgba(139,92,246,.5)}
[data-testid="stBottom"]{background:linear-gradient(to top,var(--bg) 72%,transparent)!important;padding:.6rem 0 .9rem}
[data-testid="stChatInput"]{border-radius:18px!important;background:#131420!important;border:1px solid rgba(255,255,255,.14)!important;box-shadow:0 8px 28px rgba(0,0,0,.4)}
[data-testid="stChatInput"]:focus-within{border-color:rgba(139,92,246,.65)!important;box-shadow:0 0 0 2px rgba(139,92,246,.22),0 8px 28px rgba(0,0,0,.45)!important}
@media(max-width:768px){.block-container{padding:1.2rem .8rem 6.5rem}.aura-hero{margin:2.5vh auto 1.4rem}.st-key-cards .stButton>button{min-height:78px;padding:.8rem .95rem}[data-testid="stChatMessageContent"]{max-width:94%!important}}
</style>"""
st.markdown(CSS, unsafe_allow_html=True)

def load_key():
    if os.environ.get("GEMINI_API_KEY"): return os.environ["GEMINI_API_KEY"].strip()
    try:
        if st.secrets.get("GEMINI_API_KEY"): return str(st.secrets["GEMINI_API_KEY"]).strip()
    except Exception: pass
    env = pathlib.Path(".env")
    if env.exists():
        for line in env.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.strip().startswith("GEMINI_API_KEY="): return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""

def friendly_error(err):
    s = str(err).lower()
    if "404" in s or "not_found" in s: return "Selected Gemini model is unavailable for this API key. Choose another model in Settings."
    if "401" in s or "403" in s or "api_key" in s or "permission_denied" in s: return "Invalid or unauthorized Gemini API key. Check your `GEMINI_API_KEY` configuration."
    if "429" in s or "quota" in s or "resource_exhausted" in s: return "Gemini API rate limit or quota reached. Please wait a moment and try again."
    if "503" in s or "unavailable" in s: return "Gemini is temporarily busy. Please try again in a few seconds."
    if "timeout" in s or "connection" in s or "network" in s: return "Network error while contacting Gemini. Please check your connection and retry."
    return "Could not complete the request. Please try again or switch models in Settings."

API_KEY = load_key()
for k, v in [("chats", {}), ("msgs", []), ("active", None), ("next_id", 1)]: st.session_state.setdefault(k, v)

def save_chat():
    if not st.session_state.msgs: return
    if st.session_state.active is None: st.session_state.active = st.session_state.next_id; st.session_state.next_id += 1
    st.session_state.chats[st.session_state.active] = {"title": st.session_state.msgs[0]["text"][:30].replace("\n", " "), "msgs": list(st.session_state.msgs)}

with st.sidebar:
    st.markdown('<div class="aura-brand"><div class="aura-logo"><svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 2L14.6 9.4L22 12L14.6 14.6L12 22L9.4 14.6L2 12L9.4 9.4L12 2Z" fill="white"/></svg></div><div><div class="aura-name">AURA AI</div><div class="aura-tag">Intelligent Assistant</div></div></div>', unsafe_allow_html=True)
    with st.container(key="new_chat"):
        if st.button("＋  New Chat", width="stretch"): save_chat(); st.session_state.msgs = []; st.session_state.active = None; st.rerun()
    if st.session_state.chats:
        st.markdown('<div class="aura-sec">Recent Chats</div>', unsafe_allow_html=True)
        for cid, c in list(reversed(st.session_state.chats.items()))[:8]:
            mark = "●" if cid == st.session_state.active else "💬"
            if st.button(f"{mark}  {c['title']}", key=f"h_{cid}", width="stretch"): save_chat(); st.session_state.msgs = list(c["msgs"]); st.session_state.active = cid; st.rerun()
    st.markdown('<div class="aura-sec">Controls</div>', unsafe_allow_html=True)
    with st.container(key="del_chat"):
        if st.button("🗑  Delete Chat", width="stretch"): st.session_state.chats.pop(st.session_state.active, None); st.session_state.msgs = []; st.session_state.active = None; st.rerun()
    with st.expander("⚙  Settings"):
        model = st.selectbox("Gemini Model", MODELS, index=0)
        temp = st.slider("Creativity", 0.0, 2.0, 0.7, 0.1)
    st.markdown('<div class="aura-badge"><span class="aura-dot"></span>Powered by Google Gemini</div>', unsafe_allow_html=True)

CARDS = [
    ("💡  Explain Anything\nBreak down quantum computing simply", "Explain quantum computing in simple, everyday terms with a clear analogy."),
    ("✍️  Write & Create\nDraft a crisp product launch email", "Write a compelling, concise product launch email for a modern AI productivity app."),
    ("🚀  Generate Ideas\n5 smart SaaS ideas for students", "Generate 5 creative, low-cost SaaS ideas designed for college students."),
    ("💻  Coding Assistant\nBuild a clean Python REST API", "Show a minimal, clean Python example of calling a REST API with proper error handling."),
]

prompt = st.chat_input("Message AURA AI...") or st.session_state.pop("pending", None)
if not st.session_state.msgs and not prompt:
    st.markdown('<div class="aura-hero"><div class="aura-pill">✦ AURA AI · Gemini Flash</div><h1 class="aura-h1">Your Intelligence. Your Imagination. One AI.</h1><p class="aura-sub">Welcome to AURA AI. Ask anything and explore without limits.</p></div>', unsafe_allow_html=True)
    with st.container(key="cards"):
        cols = st.columns(2, gap="medium")
        for i, (label, text) in enumerate(CARDS):
            if cols[i % 2].button(label, key=f"c_{i}", width="stretch"): st.session_state.pending = text; st.rerun()
else:
    for m in st.session_state.msgs:
        with st.chat_message(m["role"]):
            st.error(m["text"]) if m.get("err") else st.markdown(m["text"])
            if m["role"] == "assistant" and not m.get("err"):
                with st.popover("📋  Copy"): st.code(m["text"], language=None)

if prompt:
    st.session_state.msgs.append({"role": "user", "text": prompt}); save_chat()
    with st.chat_message("user"): st.markdown(prompt)
    with st.chat_message("assistant"):
        err = False
        if not API_KEY:
            reply, err = "API key missing. Set `GEMINI_API_KEY` in Render environment variables or `.streamlit/secrets.toml`.", True
            st.error(reply)
        else:
            try:
                client = genai.Client(api_key=API_KEY, http_options=types.HttpOptions(timeout=30000))
                contents = [types.Content(role="user" if m["role"] == "user" else "model", parts=[types.Part.from_text(text=m["text"])]) for m in st.session_state.msgs if not m.get("err")]
                cfg = types.GenerateContentConfig(temperature=temp, system_instruction="You are AURA AI, a helpful, concise, and intelligent AI assistant.")
                with st.spinner("AURA is thinking..."):
                    stream = client.models.generate_content_stream(model=model, contents=contents, config=cfg)
                    reply = str(st.write_stream(c.text for c in stream if c.text) or "")
            except Exception as e:
                reply, err = friendly_error(e), True
                st.error(reply)
        st.session_state.msgs.append({"role": "assistant", "text": reply, "err": err}); save_chat()
    st.rerun()
