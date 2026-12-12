"""Real local inference; requires a running Ollama with smollm2:135m."""
import sys
from pathlib import Path

from langchain_openai import ChatOpenAI

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agents/chatbot"))
from provider import model_options

model = ChatOpenAI(**model_options("Local Ollama", "smollm2:135m", ""))
result = model.invoke("Say hello in one sentence.").content
assert isinstance(result, str) and result.strip(), "Empty inference response"
print("Local model returned nonempty text")
