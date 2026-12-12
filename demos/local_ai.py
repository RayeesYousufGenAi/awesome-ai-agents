"""Credential-free local AI demo; run with Streamlit on your own computer."""
import streamlit as st
from local_model import generate

st.set_page_config(page_title="Local AI Playground")
st.title("Local AI Playground")
st.caption("Awesome AI Agents · Curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi) · [Project & contributors](https://github.com/RayeesYousufGenAi/awesome-ai-agents)")
st.caption("Runs against Ollama on this machine. No cloud API key required.")
mode = st.selectbox("Workflow", ["Email draft", "Summarize", "Chat"])
model = st.text_input("Installed Ollama model", "smollm2:135m")
prompt = st.text_area("Your input", max_chars=8000)
if st.button("Generate"):
    try:
        with st.spinner("Generating locally..."):
            st.write(generate(mode, model, prompt))
    except (ValueError, OSError, RuntimeError):
        st.error("Check your input, installed model and local Ollama service.")
