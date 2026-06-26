import streamlit as st
import ollama

from src.chatbot import Chatbot

st.title("Chatbot giải đáp thắc mắc học vụ HCMUT-VNU")
if "message" not in st.session_state:
    st.session_state.messages = []

@st.cache_resource(show_spinner=False)
def get_chatbot():
    bot = Chatbot()
    bot.VectorInitiate()
    return bot

chatbot = get_chatbot()
# initialize chat bot
if prompt := st.chat_input("Nhap cau hoi"):
    st.session_state.messages.append({
        "role" : "user",
        "content" : prompt
    })

    st.chat_message("user").write(prompt)
    # get chat bot answering
    answer = chatbot.Rag_Answering(prompt)

    st.session_state.messages.append({
        "role" : "Chatbot",
        "content" : answer
    })
    st.chat_message("Chatbot").write(answer)

