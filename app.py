import streamlit as st
from agents.qa_agent import answer_question

# Page config
st.set_page_config(page_title="Insurance RAG Chatbot", layout="centered")

st.title("📄 Insurance Claims Chatbot (RAG System)")
st.write("Ask questions based on your CSV data stored in ChromaDB")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# User input
user_input = st.text_input("Ask your question:")

# On submit
if user_input:
    response = answer_question(user_input)

    # Store conversation
    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("Bot", response))

# Display chat history
for role, msg in st.session_state.chat_history:
    if role == "You":
        st.markdown(f"**🧑 You:** {msg}")
    else:
        st.markdown(f"**🤖 Bot:** {msg}")