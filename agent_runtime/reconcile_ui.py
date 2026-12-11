import json
import streamlit as st
from agent_runtime.reconcile import analyze
from agent_runtime.core import run

def launch(spec):
    st.set_page_config(page_title=spec["name"])
    st.title(spec["name"])
    st.caption("Awesome AI Agents • Curated by Rayees Yousuf")
    st.write(spec["task"])
    text=st.text_area("Two CSV datasets separated by ---",value=spec["example"],max_chars=20000)
    if st.button("Analyze locally"):
        try:
            st.json(analyze(spec,text))
        except Exception:
            st.error("Invalid CSV or input limits exceeded.")
    provider=st.selectbox("AI provider",["Ollama","OpenAI"])
    model=st.text_input("Model",value="smollm2:135m" if provider=="Ollama" else "gpt-4o-mini",key=provider)
    st.info("Optional AI interpretation shares calculated results, potentially including identifiers. Remove confidential data.")
    if st.button("Interpret with AI"):
        try:
            st.text(run(spec,json.dumps(analyze(spec,text)),provider,model))
        except Exception:
            st.error("Analysis failed. Check inputs and provider settings.")
