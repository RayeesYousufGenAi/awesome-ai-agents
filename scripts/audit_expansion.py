"""Audit literal specifications, reporting bounded lexical overlap examples."""
import ast
import itertools
import re
from pathlib import Path

def specs():
    for path in sorted(Path("agents").glob("*/app.py")):
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="SPEC" for t in node.targets):
                try:
                    spec=ast.literal_eval(node.value)
                except (ValueError,TypeError,SyntaxError):
                    continue
                if isinstance(spec,dict) and isinstance(spec.get("task"),str):
                    yield path,spec

def tokens(text):
    return set(re.findall(r"[a-z0-9]+",text.lower()))

def main():
    entries=list(specs())
    seen={}
    prepared=[]
    for path,spec in entries:
        key=" ".join(sorted(tokens(spec["task"])))
        if key in seen:
            raise SystemExit(f"Duplicate task: {path} and {seen[key]}")
        seen[key]=path
        prepared.append((path,tokens(spec["task"])))
    overlaps=0
    for (a,u),(b,v) in itertools.combinations(prepared,2):
        intersection=len(u&v)
        if intersection/max(1,len(u)+len(v)-intersection)>=0.65:
            overlaps+=1
            if overlaps<=100:
                print("Review possible overlap:",a,b)
    print(f"Checked {len(entries)} specifications; {overlaps} lexical overlap pairs (first 100 shown)")

if __name__=="__main__":
    main()
