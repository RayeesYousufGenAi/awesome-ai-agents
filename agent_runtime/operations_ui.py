import json
import streamlit as st
from agent_runtime.operations import calculate
from agent_runtime.core import run

def launch(spec):
    st.set_page_config(page_title=spec["name"])
    st.title(spec["name"])
    st.caption("Awesome AI Agents • Curated by Rayees Yousuf")
    text=st.text_input(spec["input"],value=spec["example"],max_chars=200)
    if st.button("Calculate locally"):
        try:
            st.json(calculate(spec["mode"],text))
        except ValueError as exc:
            st.error(str(exc))
    provider=st.selectbox("AI provider",["Ollama","OpenAI"])
    model=st.text_input("Model",value="smollm2:135m" if provider=="Ollama" else "gpt-4o-mini",key=provider)
    st.info("Optional interpretation shares calculated results with the selected provider.")
    if st.button("Interpret with AI"):
        try:
            st.text(run(spec,json.dumps(calculate(spec["mode"],text)),provider,model))
        except Exception:
            st.error("Check inputs and provider configuration.")
