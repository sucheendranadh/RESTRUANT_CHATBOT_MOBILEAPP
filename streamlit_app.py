import streamlit as st
import requests

# ---------------------- UI THEME ----------------------
st.set_page_config(page_title="Restaurant Chatbot", layout="centered")

# ORANGE + DARK THEME CSS
st.markdown("""
<style>
body {
    background-color: #000000;
}
.chat-bubble-user {
    background-color: #ff7b00;
    padding: 12px;
    border-radius: 12px;
    max-width: 70%;
    margin-bottom: 10px;
    color: white;
}
.chat-bubble-bot {
    background-color: #222222;
    padding: 12px;
    border-radius: 12px;
    max-width: 70%;
    margin-bottom: 10px;
    color: #ff7b00;
    border: 1px solid #ff7b00;
}
</style>
""", unsafe_allow_html=True)

# ---------------------- SESSION STATE ----------------------
if "messages" not in st.session_state:
    st.session_state.messages = []   # store past messages only

API_URL = "http://10.233.127.18:8000/ask"
   # your FastAPI backend

st.title("🍽️ Restaurant Assistant")
st.write("#### Ask anything about the restaurant!")

# ---------------------- DISPLAY OLD MESSAGES ----------------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='chat-bubble-user'>{msg['text']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-bubble-bot'>{msg['text']}</div>", unsafe_allow_html=True)

# ---------------------- CHAT INPUT ----------------------
user_input = st.chat_input("Ask a question...")

if user_input:
    # show user bubble
    st.session_state.messages.append({"role": "user", "text": user_input})
    st.markdown(f"<div class='chat-bubble-user'>{user_input}</div>", unsafe_allow_html=True)

    # send to backend
    try:
        res = requests.post(API_URL, json={"question": user_input}, timeout=20)
        bot_reply = res.json()["answer"]
    except:
        bot_reply = "⚠️ Cannot reach server. Check if FastAPI is running."

    # show bot bubble
    st.session_state.messages.append({"role": "bot", "text": bot_reply})
    st.markdown(f"<div class='chat-bubble-bot'>{bot_reply}</div>", unsafe_allow_html=True)
