"""Credential-free startup checks; run in a fresh process per application."""
import os
import sys
from pathlib import Path

from streamlit.testing.v1 import AppTest

path = Path(sys.argv[1]).resolve()
os.environ.pop("OPENAI_API_KEY", None)
sys.path.insert(0, str(path.parent))
app = AppTest.from_file(str(path), default_timeout=30).run()
assert not app.exception, [str(e) for e in app.exception]
print("Startup passed:", path.name)
