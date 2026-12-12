import json
import streamlit as st
from agent_runtime.series import analyze
from agent_runtime.core import run

def launch(spec):
    st.set_page_config(page_title=spec["name"])
    st.title(spec["name"])
    st.caption("Awesome AI Agents • Curated by Rayees Yousuf")
    st.write(spec["task"])
    text=st.text_area("Comma-separated observations",value=spec["example"],max_chars=20000)
    if st.button("Analyze locally"):
        try: st.json(analyze(spec,text))
        except (ValueError, OverflowError): st.error("Invalid numeric input.")
    provider=st.selectbox("AI provider",["Ollama","OpenAI"])
    model=st.text_input("Model",value="smollm2:135m" if provider=="Ollama" else "gpt-4o-mini",key=provider)
    st.info("Optional AI interpretation sends calculated results to the selected provider.")
    if st.button("Interpret with AI"):
        try: st.text(run(spec,json.dumps(analyze(spec,text)),provider,model))
        except Exception: st.error("Analysis or provider failed.")
