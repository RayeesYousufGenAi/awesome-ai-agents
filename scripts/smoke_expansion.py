"""Run all shared-runtime startup checks, partitioned across CI shards."""
import ast
import subprocess
import sys
from pathlib import Path


def main():
    shard,total=map(int,sys.argv[1:])
    if not 0<=shard<total:
        raise ValueError("Invalid shard")
    paths=[]
    for path in sorted(Path("agents").glob("*/app.py")):
        tree=ast.parse(path.read_text(encoding="utf-8"))
        if any(isinstance(n,ast.ImportFrom) and (n.module or "").startswith("agent_runtime.") and any(a.name=="launch" for a in n.names) for n in tree.body):
            paths.append(path)
    selected=paths[shard::total]
    if not selected:
        raise SystemExit("Empty smoke shard")
    for path in selected:
        subprocess.run([sys.executable,"tests/runtime_smoke.py",str(path)],check=True,timeout=60)
    print(f"Shard {shard}: {len(selected)} of {len(paths)} startup checks passed")

if __name__=="__main__":
    main()
