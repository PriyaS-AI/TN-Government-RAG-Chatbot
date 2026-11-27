
import streamlit as st
import sys
from pathlib import Path

# Add src folder to Python path
PROJECT_DIR = Path(__file__).resolve().parent
SRC_DIR = PROJECT_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

from chatbot import generate_answer

st.set_page_config(
    page_title="Tamil Nadu Government Schemes Assistant",
    page_icon="🏛️",
    layout="centered"
)

st.title("🏛️ Tamil Nadu Government Schemes Assistant")

st.caption(
    "Ask questions about Tamil Nadu Government schemes "
    "and receive answers using AI-powered hybrid retrieval."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if question := st.chat_input("Ask about government schemes..."):

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching government schemes..."):
            try:
                answer = generate_answer(question)
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"An error occurred: {error}")

# Clear chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.sidebar.title("About")
st.sidebar.write(
    "This chatbot uses FAISS vector search, "
    "Neo4j knowledge graph, NetworkX and OpenAI."
)

