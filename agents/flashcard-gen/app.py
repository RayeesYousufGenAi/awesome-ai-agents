import streamlit as st
from langchain_openai import ChatOpenAI
from pypdf import PdfReader
import os
from dotenv import load_dotenv


load_dotenv()

st.set_page_config(page_title="PDF Flashcard Creator", page_icon="📇")

# awesome-ai-agents-brand
st.caption("[Awesome AI Agents • Curated by Rayees Yousuf](https://github.com/RayeesYousufGenAi) · [Project & contributors](https://github.com/RayeesYousufGenAi/awesome-ai-agents)")

st.title("📇 PDF Flashcard Creator")
st.markdown("Create flashcards from the first 10 PDF pages (up to 30,000 characters). Extracted text is sent to OpenAI.")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("OpenAI API Key", type="password")
    num_cards = st.slider("Max Flashcards", 5, 20, 10)

uploaded_file = st.file_uploader("Upload a Study PDF", type="pdf")

if uploaded_file and st.button("Generate Flashcards ✨"):
    if not api_key:
        st.error("Please provide an OpenAI API Key.")
    else:
        try:
            with st.spinner("Reading PDF and extracting concepts..."):
                if uploaded_file.size > 10 * 1024 * 1024:
                    raise ValueError("PDF exceeds 10 MB")
                reader = PdfReader(uploaded_file)
                context = "\n".join(p.extract_text() or "" for p in reader.pages[:10])[:30000]
                if not context.strip():
                    raise ValueError("No extractable text")
                
                llm = ChatOpenAI(api_key=api_key, model="gpt-4o")
                
                prompt = f"""
                You are a learning expert. Create {num_cards} flashcards from the following study material.
                Each flashcard must have a 'Question' and an 'Answer'.
                Focus on key definitions, formulas, and core concepts.

                Material:
                {context}
                """
                
                response = llm.invoke(prompt).content
                
                st.success("Flashcards Generated!")
                st.markdown(response)
                

        except Exception as e:
            st.error("Unable to generate flashcards. Check the PDF and model settings.")

st.markdown("---")
st.markdown("Built for the [Awesome AI Agents](https://github.com/RayeesYousufGenAi/awesome-ai-agents) collection.")
