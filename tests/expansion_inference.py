from agent_runtime.core import run
from scripts.audit_expansion import specs

entries=list(specs())
assert len(entries)>=24
for path,spec in entries[:2]:
    result=run(spec,"Synthetic example: item A has 10 recorded units and 8 observed units. No other evidence.", "Ollama","smollm2:135m")
    assert result.strip()
    print("Live response received:",path)
