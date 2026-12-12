"""Provider configuration, independent of Streamlit and model SDKs."""

def model_options(provider, model, api_key):
    if not model.strip():
        raise ValueError("Model required")
    if provider == "OpenAI":
        if not api_key:
            raise ValueError("API key required")
        return dict(model=model, api_key=api_key, timeout=60, max_retries=0)
    if provider == "Local Ollama":
        return dict(model=model, api_key="ollama", timeout=60, max_retries=0,
                    base_url="http://127.0.0.1:11434/v1")
    raise ValueError("Unknown provider")
