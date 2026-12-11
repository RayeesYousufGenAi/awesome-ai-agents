# RAG Assistant

PDF question answering using local lexical retrieval and OpenAI generation. No vector database. Set OPENAI_API_KEY, install requirements, run `streamlit run app.py`. Selected excerpts and questions are transmitted to OpenAI. Limits: 10 MB, 100 pages; scanned PDFs require OCR elsewhere. Lexical retrieval may miss semantic matches.

## Historical documentation and credits

The following original documentation is retained for attribution and history; its ChromaDB setup is superseded.

# 📄 RAG Document Assistant

Upload any PDF and ask questions — the agent retrieves relevant chunks and generates accurate answers using RAG (Retrieval-Augmented Generation).

## ✨ Features
- 📄 Upload and process any PDF document
- 🔍 Semantic search using ChromaDB
- 🧠 GPT-4 powered answer generation
- 📋 Shows source chunks for transparency

## 🛠️ Tech Stack
- **LangChain** — RAG pipeline
- **ChromaDB** — Vector storage
- **OpenAI** — Embeddings + GPT-4
- **Streamlit** — Web UI

## 🚀 Quick Start

```bash
cd agents/rag-assistant
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
streamlit run app.py
```

## 👤 Author
Rayees Yousuf — [@RayeesYousufGenAi](https://github.com/RayeesYousufGenAi)

<!-- awesome-ai-agents-brand -->
**Awesome AI Agents • Curated by Rayees Yousuf** | [GitHub profile](https://github.com/RayeesYousufGenAi) | [Original collection](https://github.com/RayeesYousufGenAi/awesome-ai-agents)

Original authors and contributors retain their respective credits.
