
import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

# Sidebar
with st.sidebar:
    st.title("🤖 AI Chatbot")
    st.write("Powered by Groq + Llama AI")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.write("Ask me anything!")
    st.caption("AI assistant built using Streamlit.")

# Main heading
st.title("💬 AI Chatbot")
st.caption("Chat with your AI assistant")

# Check API key
if not api_key:
    st.error("GROQ_API_KEY not found. Please add it to your .env file.")
    st.stop()

# Create Groq client
client = Groq(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_prompt = st.chat_input("Type your message here...")

if user_prompt:

    # Display user message
    st.chat_message("user").markdown(user_prompt)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("AI is thinking..."):
            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful AI assistant. Give clear, friendly, and accurate answers."
                        },
                        *st.session_state.messages
                    ],
                    temperature=0.7,
                    max_tokens=1024
                )

                answer = response.choices[0].message.content
                st.markdown(answer)

                # Save AI response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {e}")
