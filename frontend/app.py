import streamlit as st
import requests
from datetime import datetime
import os

# Backend URL configuration
try:
    BACKEND_URL = st.secrets["BACKEND_URL"]
except (FileNotFoundError, KeyError, Exception):
    BACKEND_URL = os.getenv("BACKEND_URL", "https://weaviate-rag-backend-production.up.railway.app")

# Page configuration
st.set_page_config(
    page_title="Pakistan Law AI",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background-color: #f8fafc;
        font-family: 'Outfit', sans-serif;
    }
    
    /* Header Styles */
    .header-container {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        padding: 3rem 2rem;
        border-radius: 24px;
        margin-bottom: 2rem;
        box-shadow: 0 20px 40px -10px rgba(15, 23, 42, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    .header-bg-circle {
        position: absolute;
        width: 300px;
        height: 300px;
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        opacity: 0.1;
        border-radius: 50%;
        filter: blur(60px);
        top: -150px;
        right: -50px;
    }
    
    .header-title {
        font-size: 3rem;
        font-weight: 700;
        color: white;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    
    .header-subtitle {
        color: #94a3b8;
        font-size: 1.1rem;
        font-weight: 400;
    }
    
    /* Chat Container Styles */
    .chat-container {
        max-width: 900px;
        margin: 0 auto;
        padding-bottom: 100px;
    }
    
    /* Message Styles */
    .message-container {
        display: flex;
        margin-bottom: 1.5rem;
        animation: fadeIn 0.4s ease-out forwards;
        opacity: 0;
        transform: translateY(10px);
    }
    
    @keyframes fadeIn {
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .user-message-container {
        justify-content: flex-end;
    }
    
    .assistant-message-container {
        justify-content: flex-start;
    }
    
    .message-bubble {
        max-width: 80%;
        padding: 1.25rem 1.5rem;
        border-radius: 20px;
        position: relative;
        font-size: 1rem;
        line-height: 1.6;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    
    .user-bubble {
        background: linear-gradient(135deg, #2563eb 0%, #4f46e5 100%);
        color: white;
        border-bottom-right-radius: 4px;
    }
    
    .assistant-bubble {
        background: white;
        color: #1e293b;
        border: 1px solid #e2e8f0;
        border-bottom-left-radius: 4px;
    }
    
    .message-avatar {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 1rem;
        font-size: 1.25rem;
        flex-shrink: 0;
    }
    
    .user-avatar {
        background: #e0e7ff;
        color: #4f46e5;
    }
    
    .assistant-avatar {
        background: #1e293b;
        color: white;
        box-shadow: 0 4px 10px rgba(30, 41, 59, 0.3);
    }
    
    /* Input Area Styles */
    .stTextInput > div > div {
        border-radius: 100px !important;
        padding: 0.5rem 1rem !important;
        border: 2px solid #e2e8f0 !important;
        background: white !important;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.05) !important;
    }
    
    .stTextInput > div > div:focus-within {
        border-color: #4f46e5 !important;
        box-shadow: 0 0 0 4px rgba(79, 70, 229, 0.1) !important;
    }
    
    /* Button Styles */
    .stButton > button {
        border-radius: 100px !important;
        height: 50px !important;
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%) !important;
        color: white !important;
        border: none !important;
        font-weight: 600 !important;
        transition: transform 0.2s, box-shadow 0.2s !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 20px -5px rgba(15, 23, 42, 0.3) !important;
    }
    
    /* Sidebar Styles */
    section[data-testid="stSidebar"] {
        background-color: white;
        border-right: 1px solid #f1f5f9;
    }
    
    .sidebar-card {
        background: #f8fafc;
        padding: 1.5rem;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        margin-bottom: 1rem;
    }
    
    /* Markdown Styles in Chat */
    .message-bubble h1, .message-bubble h2, .message-bubble h3 {
        margin-top: 0.5rem;
        margin-bottom: 0.5rem;
        color: inherit;
    }
    
    .message-bubble ul, .message-bubble ol {
        margin-left: 1.5rem;
        margin-bottom: 0.5rem;
    }
    
    .message-bubble code {
        background: rgba(0,0,0,0.1);
        padding: 0.2rem 0.4rem;
        border-radius: 4px;
        font-size: 0.9em;
    }
    
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.markdown("### ⚖️ Pakistan Law AI")
    
    st.markdown("""
    <div class="sidebar-card">
        <h3 style="margin:0; font-size:1rem; color:#64748b;">System Status</h3>
        <div style="display:flex; align-items:center; margin-top:0.5rem; gap:0.5rem;">
            <div style="width:8px; height:8px; background:#22c55e; border-radius:50%;"></div>
            <span style="font-weight:600; font-size:0.9rem;">Online</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📊 Analytics")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Questions", len(st.session_state.messages) // 2)
    with col2:
        st.metric("Latency", "1.2s")
        
    st.markdown("---")
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Header
st.markdown("""
<div class="header-container">
    <div class="header-bg-circle"></div>
    <div class="header-title">Pakistan Law AI</div>
    <div class="header-subtitle">Your intelligent legal companion. Ask complex questions about Pakistan's Constitution and Laws.</div>
</div>
""", unsafe_allow_html=True)

# Main Chat Interface
chat_container = st.container()

with chat_container:
    # Welcome Message
    if not st.session_state.messages:
        st.markdown("""
        <div class="message-container assistant-message-container">
            <div class="message-avatar assistant-avatar">⚖️</div>
            <div class="message-bubble assistant-bubble">
                <strong>Welcome! 👋</strong><br><br>
                I am your specialized Pakistan Law Assistant. I have access to comprehensive legal documents and can help you with:<br><br>
                • Constitutional rights and provisions<br>
                • Penal code inquiries<br>
                • Family law matters<br>
                • Corporate regulations<br><br>
                <em>Try asking: "What are the fundamental rights regarding freedom of speech?"</em>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Chat History
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="message-container user-message-container">
                <div class="message-bubble user-bubble">
                    {message["content"]}
                </div>
                <div class="message-avatar user-avatar">👤</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="message-container assistant-message-container">
                <div class="message-avatar assistant-avatar">⚖️</div>
                <div class="message-bubble assistant-bubble">
                    {message["content"]}
                </div>
            </div>
            """, unsafe_allow_html=True)

# Floating Input Area
st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

with st.form(key="chat_form", clear_on_submit=True):
    col1, col2 = st.columns([6, 1])
    
    with col1:
        user_input = st.text_input(
            "Ask a legal question...",
            placeholder="Type your question here...",
            label_visibility="collapsed"
        )
    
    with col2:
        send_button = st.form_submit_button("Send", use_container_width=True)

# Handle send
if send_button and user_input.strip():
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Placeholder for assistant response
    try:
        with st.spinner("Analyzing legal documents..."):
            response = requests.post(
                f"{BACKEND_URL}/rag/ask",
                json={"question": user_input},
                timeout=45
            )
            
            if response.status_code == 200:
                answer = response.json().get("answer", "No answer found.")
            else:
                answer = f"⚠️ Server Error: {response.status_code}"
                
    except Exception as e:
        answer = f"⚠️ Connection Error: {str(e)}\nPlease check if the backend is running."
    
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()
