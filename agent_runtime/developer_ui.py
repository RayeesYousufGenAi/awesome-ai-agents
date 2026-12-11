import json
import streamlit as st
from agent_runtime.developer import analyze
from agent_runtime.core import run

def launch(spec):
    st.set_page_config(page_title=spec["name"])
    st.title(spec["name"])
    st.caption("Awesome AI Agents • Curated by Rayees Yousuf")
    text=st.text_area(spec["input"],max_chars=20000)
    if st.button("Analyze locally"):
        try:
            st.json(analyze(spec["mode"],text))
        except Exception:
            st.error("Invalid source or JSON input.")
    provider=st.selectbox("AI provider",["Ollama","OpenAI"])
    model=st.text_input("Model",value="smollm2:135m" if provider=="Ollama" else "gpt-4o-mini",key=provider)
    st.info("Optional AI interpretation sends calculated results to the selected provider. Results may contain confidential identifiers.")
    if st.button("Interpret with AI"):
        try:
            result=analyze(spec["mode"],text)
            st.text(run(spec,json.dumps(result,allow_nan=False),provider,model))
        except Exception:
            st.error("Analysis failed. Check input and model settings.")
