import os, streamlit as st
from google import genai
from google.genai import types
st.set_page_config(page_title="AURA AI", page_icon="✦", layout="wide", initial_sidebar_state="expanded")
CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
:root{--bg:#07070d;--side:#0c0c16;--card:rgba(255,255,255,.035);--bdr:rgba(255,255,255,.085);--txt:#f1f5f9;--mut:#94a3b8;--acc:linear-gradient(135deg,#8b5cf6,#3b82f6)}
html,body,[class*="st-"],.stApp{font-family:'Inter',system-ui,sans-serif;color:var(--txt)}.stApp{background:radial-gradient(ellipse 80% 45% at 50% -12%,rgba(124,58,237,.22),rgba(59,130,246,.08) 48%,transparent 75%),var(--bg)}
header[data-testid="stHeader"]{background:transparent!important}#MainMenu,footer,[data-testid="stAppDeployButton"]{visibility:hidden;display:none}
section[data-testid="stSidebar"]{background:var(--side);border-right:1px solid var(--bdr)}
section[data-testid="stSidebar"] .stButton>button{border-radius:12px;border:1px solid var(--bdr);background:rgba(255,255,255,.03);color:var(--txt);text-align:left;justify-content:flex-start;padding:.55rem .8rem;transition:.2s;font-size:.86rem}
section[data-testid="stSidebar"] .stButton>button:hover{border-color:rgba(139,92,246,.55);background:rgba(139,92,246,.12)}
.st-key-new_chat .stButton>button{background:var(--acc)!important;border:none!important;color:#fff!important;font-weight:600;justify-content:center!important;box-shadow:0 4px 18px rgba(99,102,241,.35)}.st-key-new_chat .stButton>button:hover{filter:brightness(1.1);transform:translateY(-1px)}
.aura-brand{display:flex;align-items:center;gap:11px;padding:2px 0 14px;margin-bottom:4px}.aura-logo{width:38px;height:38px;border-radius:12px;background:var(--acc);display:flex;align-items:center;justify-content:center;box-shadow:0 0 22px rgba(139,92,246,.42);flex-shrink:0}
.aura-name{font-size:1.18rem;font-weight:700;letter-spacing:-.02em;background:linear-gradient(135deg,#fff,#c4b5fd,#60a5fa);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1.15}.aura-tag{font-size:.7rem;color:var(--mut);letter-spacing:.04em;text-transform:uppercase}.aura-sec{font-size:.7rem;font-weight:600;color:#64748b;letter-spacing:.08em;text-transform:uppercase;margin:14px 0 6px}
.aura-badge{display:inline-flex;align-items:center;gap:8px;padding:7px 12px;border-radius:999px;background:rgba(139,92,246,.1);border:1px solid rgba(139,92,246,.28);font-size:.76rem;color:#c4b5fd;width:100%;justify-content:center;margin-top:10px}.aura-dot{width:7px;height:7px;border-radius:50%;background:#34d399;box-shadow:0 0 8px #34d399;animation:pulse 2.2s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.45}}@keyframes fadeIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
.block-container{max-width:860px;padding-top:2.2rem;padding-bottom:6.5rem}.aura-hero{text-align:center;margin:8vh auto 2.2rem;max-width:680px;animation:fadeIn .55s ease}.aura-pill{display:inline-block;padding:5px 14px;border-radius:999px;border:1px solid rgba(139,92,246,.35);background:rgba(139,92,246,.1);color:#c4b5fd;font-size:.78rem;font-weight:500;margin-bottom:1.1rem}
.aura-h1{font-size:clamp(1.9rem,4.3vw,3rem);font-weight:700;letter-spacing:-.035em;line-height:1.12;margin:0 0 .9rem;background:linear-gradient(135deg,#fff 15%,#c4b5fd 58%,#60a5fa 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent}.aura-sub{font-size:clamp(.95rem,1.8vw,1.08rem);color:var(--mut);line-height:1.6;margin:0 auto}
.st-key-cards .stButton>button{height:108px;border-radius:16px;background:var(--card);border:1px solid var(--bdr);color:var(--txt);text-align:left;align-items:flex-start;justify-content:flex-start;padding:1.05rem 1.2rem;box-shadow:0 6px 24px rgba(0,0,0,.22);transition:.22s;white-space:pre-line;line-height:1.45;animation:fadeIn .6s ease}
.st-key-cards .stButton>button:hover{border-color:rgba(139,92,246,.55);background:linear-gradient(135deg,rgba(139,92,246,.12),rgba(59,130,246,.08));transform:translateY(-2px);box-shadow:0 10px 28px rgba(99,102,241,.2)}.st-key-cards .stButton>button p{font-size:.92rem;font-weight:500;margin:0;color:#e2e8f0}
[data-testid="stChatMessage"]{background:transparent;padding:.35rem 0;animation:fadeIn .28s ease}[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]){flex-direction:row-reverse}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"]{background:linear-gradient(135deg,rgba(124,58,237,.30),rgba(59,130,246,.24));border:1px solid rgba(139,92,246,.38);border-radius:18px 18px 4px 18px;padding:.75rem 1.05rem;max-width:82%;margin-left:auto;box-shadow:0 4px 16px rgba(0,0,0,.2)}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"]{background:var(--card);border:1px solid var(--bdr);border-radius:18px 18px 18px 4px;padding:.85rem 1.15rem;max-width:92%;box-shadow:0 4px 18px rgba(0,0,0,.22)}
[data-testid="stChatMessageAvatarUser"]{background:var(--acc)!important;color:#fff!important}[data-testid="stChatMessageAvatarAssistant"]{background:#161626!important;border:1px solid rgba(139,92,246,.4)!important;color:#c4b5fd!important}
[data-testid="stPopover"]>button{border:1px solid var(--bdr);background:rgba(255,255,255,.025);color:var(--mut);border-radius:8px;font-size:.73rem;padding:.15rem .55rem;min-height:0;height:26px;margin-top:4px}[data-testid="stPopover"]>button:hover{color:#e2e8f0;border-color:rgba(139,92,246,.45)}
[data-testid="stBottom"]{background:linear-gradient(to top,var(--bg) 68%,transparent)!important;padding-bottom:.9rem}[data-testid="stChatInput"]{border-radius:20px!important;background:#11111c!important;border:1px solid rgba(255,255,255,.12)!important;box-shadow:0 10px 34px rgba(0,0,0,.45)!important;transition:.2s}
[data-testid="stChatInput"]:focus-within{border-color:rgba(139,92,246,.65)!important;box-shadow:0 0 0 3px rgba(139,92,246,.18),0 10px 34px rgba(0,0,0,.5)!important}[data-testid="stChatInputSubmitButton"]{background:var(--acc)!important;color:#fff!important;border-radius:12px!important}
@media(max-width:768px){.block-container{padding:1.2rem .85rem 5.5rem}.aura-hero{margin:3vh auto 1.4rem}.st-key-cards .stButton>button{height:auto;min-height:82px;padding:.85rem 1rem}[data-testid="stChatMessageContent"]{max-width:96%!important}}
</style>"""
st.markdown(CSS, unsafe_allow_html=True)
try: API_KEY = os.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY", "")
except Exception: API_KEY = os.environ.get("GEMINI_API_KEY", "")
for k, v in [("chats", {}), ("msgs", []), ("active", None), ("next_id", 1)]: st.session_state.setdefault(k, v)
def save_chat():
    if not st.session_state.msgs: return
    if st.session_state.active is None: st.session_state.active = st.session_state.next_id; st.session_state.next_id += 1
    st.session_state.chats[st.session_state.active] = {"title": st.session_state.msgs[0]["text"][:32].replace("\n", " "), "msgs": list(st.session_state.msgs)}
with st.sidebar:
    st.markdown('<div class="aura-brand"><div class="aura-logo"><svg width="21" height="21" viewBox="0 0 24 24" fill="none"><path d="M12 2L14.6 9.4L22 12L14.6 14.6L12 22L9.4 14.6L2 12L9.4 9.4L12 2Z" fill="white"/></svg></div><div><div class="aura-name">AURA AI</div><div class="aura-tag">Intelligent Assistant</div></div></div>', unsafe_allow_html=True)
    with st.container(key="new_chat"):
        if st.button("New Chat", icon=":material/add:", width="stretch"): save_chat(); st.session_state.msgs = []; st.session_state.active = None; st.rerun()
    if st.session_state.chats:
        st.markdown('<div class="aura-sec">Recent Chats</div>', unsafe_allow_html=True)
        for cid, c in list(reversed(st.session_state.chats.items()))[:8]:
            if st.button(c["title"], key=f"h_{cid}", icon=":material/chat_bubble_outline:", width="stretch"): save_chat(); st.session_state.msgs = list(c["msgs"]); st.session_state.active = cid; st.rerun()
    st.markdown('<div class="aura-sec">Controls</div>', unsafe_allow_html=True)
    if st.button("Clear Chat", icon=":material/delete_outline:", width="stretch"): st.session_state.chats.pop(st.session_state.active, None); st.session_state.msgs = []; st.session_state.active = None; st.rerun()
    with st.expander("Settings", icon=":material/tune:"):
        model = st.selectbox("Gemini Model", ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-flash-latest"])
        temp = st.slider("Creativity", 0.0, 2.0, 0.7, 0.1)
    st.markdown('<div class="aura-badge"><span class="aura-dot"></span>Powered by Google Gemini Flash</div>', unsafe_allow_html=True)
CARDS = [
    ("💡  Explain Anything\nBreak down quantum computing simply", "Explain quantum computing in simple, everyday terms with a clear analogy."),
    ("✍️  Write & Create\nDraft a crisp product launch email", "Write a compelling, concise product launch email for a modern AI productivity app."),
    ("🚀  Generate Ideas\n5 smart SaaS ideas for students", "Generate 5 creative, low-cost SaaS ideas designed for college students."),
    ("💻  Coding Assistant\nBuild a clean Python REST API", "Show a minimal, clean Python example of calling a REST API with proper error handling."),
]
pending = st.session_state.pop("pending", None)
prompt = st.chat_input("Message AURA AI...") or pending
if not st.session_state.msgs and not prompt:
    st.markdown('<div class="aura-hero"><div class="aura-pill">✦ AURA AI · Gemini Flash</div><h1 class="aura-h1">Your Intelligence. Your Imagination. One AI.</h1><p class="aura-sub">Welcome to AURA AI. Ask anything and explore without limits.</p></div>', unsafe_allow_html=True)
    with st.container(key="cards"):
        cols = st.columns(2, gap="medium")
        for i, (label, text) in enumerate(CARDS):
            if cols[i % 2].button(label, key=f"c_{i}", width="stretch"): st.session_state.pending = text; st.rerun()
else:
    for m in st.session_state.msgs:
        with st.chat_message(m["role"]):
            st.markdown(m["text"])
            if m["role"] == "assistant":
                with st.popover("Copy", icon=":material/content_copy:"): st.code(m["text"], language=None)
if prompt:
    st.session_state.msgs.append({"role": "user", "text": prompt}); save_chat()
    with st.chat_message("user"): st.markdown(prompt)
    with st.chat_message("assistant"):
        if not API_KEY:
            reply = "⚠️ **API Key Missing.** Set `GEMINI_API_KEY` in `.streamlit/secrets.toml` or as an environment variable to start chatting."
            st.error(reply)
        else:
            try:
                client = genai.Client(api_key=API_KEY)
                contents = [types.Content(role="user" if m["role"] == "user" else "model", parts=[types.Part.from_text(text=m["text"])]) for m in st.session_state.msgs]
                cfg = types.GenerateContentConfig(temperature=temp, system_instruction="You are AURA AI, a sharp, helpful, and concise AI assistant.")
                with st.spinner("AURA is thinking..."):
                    stream = client.models.generate_content_stream(model=model, contents=contents, config=cfg)
                    reply = st.write_stream(c.text for c in stream if c.text) or ""
            except Exception as e:
                reply = f"⚠️ **Gemini API Error:** {e}"; st.error(reply)
        st.session_state.msgs.append({"role": "assistant", "text": str(reply)}); save_chat()
    st.rerun()
