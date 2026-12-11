import streamlit as st
from agent_runtime.core import run

def launch(spec):
    st.set_page_config(page_title=spec["name"])
    st.title(spec["name"])
    st.caption("Awesome AI Agents • Curated by Rayees Yousuf")
    st.markdown("[Project and contributors](https://github.com/RayeesYousufGenAi/awesome-ai-agents)")
    provider=st.selectbox("Provider",["Ollama","OpenAI"])
    model=st.text_input("Model",value="smollm2:135m" if provider=="Ollama" else "gpt-4o-mini",key=provider)
    st.info("Ollama sends input to your local model. OpenAI sends input to an external service. Remove confidential data.")
    text=st.text_area(spec["input"],max_chars=20000)
    if st.button("Run review"):
        try:
            st.text(run(spec,text,provider,model))
        except Exception:
            st.error("Review failed. Check input, model availability and credentials.")
