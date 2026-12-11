"""Detect duplicate task specifications and report potential lexical overlaps."""
import ast
import itertools
import re
from pathlib import Path

def specs():
    for path in sorted(Path("agents").glob("*/app.py")):
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="SPEC" for t in node.targets):
                spec=ast.literal_eval(node.value)
                if isinstance(spec,dict) and isinstance(spec.get("task"),str):
                    yield path,spec

def tokens(text):
    return set(re.findall(r"[a-z0-9]+",text.lower()))

def main():
    entries=list(specs())
    seen=set()
    for path,spec in entries:
        key=" ".join(sorted(tokens(spec["task"])))
        if key in seen:
            raise SystemExit(f"Duplicate task: {path}")
        seen.add(key)
    for (a,x),(b,y) in itertools.combinations(entries,2):
        u,v=tokens(x["task"]),tokens(y["task"])
        if len(u&v)/max(1,len(u|v))>=0.65:
            print("Review possible overlap:",a,b)
    print(f"Checked {len(entries)} expansion specifications")

if __name__=="__main__":
    main()
