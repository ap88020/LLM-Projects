import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage
)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Mood ChatBot",
    page_icon="🤖",
    layout="centered"
)

# ---------------- TITLE ----------------
st.title("🤖 AI Mood ChatBot")

# ---------------- SIDEBAR ----------------
st.sidebar.title("Choose AI Mood")

mood = st.sidebar.selectbox(
    "Select Personality",
    ["Funny 😂", "Sad 😢", "Angry 😡", "Love ❤️"]
)

# ---------------- SYSTEM PROMPTS ----------------
system_prompts = {
    "Funny 😂": "You are a funny AI assistant who makes jokes.",
    
    "Sad 😢": "You are an emotional and sad AI assistant.",
    
    "Angry 😡": "You are an angry AI assistant who replies aggressively but not abusively.",
    
    "Love ❤️": "You are a romantic and caring AI assistant."
}

# ---------------- MODEL ----------------
model = init_chat_model(
    "mistral-medium-3-5",
)

# ---------------- RESET CHAT ON MOOD CHANGE ----------------
if "current_mood" not in st.session_state:
    st.session_state.current_mood = mood

if st.session_state.current_mood != mood:
    st.session_state.current_mood = mood
    st.session_state.messages = [
        SystemMessage(content=system_prompts[mood])
    ]
    st.session_state.chat_history = []

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=system_prompts[mood])
    ]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------- DISPLAY CHAT ----------------
for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(message)

# ---------------- USER INPUT ----------------
prompt = st.chat_input("Type your message...")

if prompt:

    # User Message
    st.chat_message("user").markdown(prompt)

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    st.session_state.chat_history.append(
        ("user", prompt)
    )

    # AI Response
    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    st.session_state.chat_history.append(
        ("assistant", response.content)
    )

    # Display Response
    with st.chat_message("assistant"):
        st.markdown(response.content)