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

def implementation_audit():
    """Report identical normalized implementations, including shared-runtime wrappers."""
    import hashlib
    from collections import defaultdict
    groups = defaultdict(list)
    for path in sorted(Path("agents").glob("*/app.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        # Remove docstrings and descriptive SPEC metadata, not executable logic.
        tree.body = [node for node in tree.body if not (
            isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        ) and not (
            isinstance(node, ast.Assign) and any(
                isinstance(target, ast.Name) and target.id == "SPEC"
                for target in node.targets)
        )]
        digest = hashlib.sha256(ast.dump(tree, include_attributes=False).encode()).hexdigest()
        groups[digest].append(str(path))
    duplicates = [paths for paths in groups.values() if len(paths) > 1]
    print(f"Implementation audit: {sum(map(len, groups.values()))} files; {len(groups)} normalized AST groups")
    print(f"Identical implementation groups: {len(duplicates)}; files in those groups: {sum(map(len, duplicates))}")
    for paths in sorted(duplicates, key=len, reverse=True)[:30]:
        print(f"Shared implementation ({len(paths)} files):", ", ".join(paths[:5]))
    print("Identical wrappers may delegate to distinct runtime specifications; manual behavior review required.")

def main():
    implementation_audit()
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
