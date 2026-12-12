# Directory development

Run `python scripts/build_catalog.py` from the repository root, then `python -m http.server 8000 --directory docs`. Open localhost:8000. GitHub Pages requires Settings > Pages > Source: GitHub Actions. Deployment is restricted to main. The catalog labels source presence, not runtime readiness.

Local chatbot: install Ollama separately, run `ollama pull llama3.2` and `ollama serve` if the service is not already running. Install chatbot requirements, run `streamlit run app.py` from its directory, select Local Ollama. No OpenAI key is needed in local mode. The model runs on the machine hosting Streamlit. Local runtime has not yet been verified.
