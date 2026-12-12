"""Smart Chatbot — AI-powered conversational assistant.
Author: Rayees Yousuf (@RayeesYousufGenAi)
"""
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from provider import model_options

load_dotenv()
st.set_page_config(page_title="Smart Chatbot", page_icon="🤖")

# awesome-ai-agents-brand
st.caption("[Awesome AI Agents • Curated by Rayees Yousuf](https://github.com/RayeesYousufGenAi) · [Project & contributors](https://github.com/RayeesYousufGenAi/awesome-ai-agents)")
st.title("Smart Chatbot")
provider = st.sidebar.selectbox("Provider", ["OpenAI", "Local Ollama"])
model = st.sidebar.text_input("Model", value="gpt-4o" if provider == "OpenAI" else "llama3.2", key=provider)
key = os.getenv("OPENAI_API_KEY", "") if provider == "OpenAI" else "ollama"
if st.sidebar.button("Clear conversation"):
    st.session_state.messages = []
if st.session_state.get("active_provider") != provider:
    st.session_state.messages = []
    st.session_state.active_provider = provider
if "messages" not in st.session_state:
    st.session_state.messages = []
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
if prompt := st.chat_input("Ask me anything"):
    if not key or not model.strip():
        st.warning("Configure your API key and model first.")
    else:
        try:
            options = model_options(provider, model, key)
            llm = ChatOpenAI(**options)
            history = st.session_state.messages[-30:] + [{"role": "user", "content": prompt}]
            response = llm.invoke(history).content
            st.session_state.messages.extend([{"role": "user", "content": prompt}, {"role": "assistant", "content": response}])
            st.rerun()
        except Exception:
            st.error("Model request failed. Check provider, credentials and model availability.")
