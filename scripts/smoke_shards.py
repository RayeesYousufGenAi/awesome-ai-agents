"""Run bounded smoke shards with isolated environments per dependency manifest."""
import ast
import hashlib
import subprocess
import sys
import tempfile
import venv
from pathlib import Path


def main():
    shard, total = map(int, sys.argv[1:])
    if not 0 <= shard < total:
        raise ValueError("Invalid shard")
    paths = sorted(Path("agents").glob("*/app.py"))[shard::total]
    failed = []
    with tempfile.TemporaryDirectory() as tmp:
        environments = {}
        for path in paths:
            try:
                tree = ast.parse(path.read_text(encoding="utf-8"))
                req = path.parent / "requirements.txt"
                data = req.read_bytes()
                key = hashlib.sha256(data).hexdigest()
                if any(x in data for x in (b"-r ", b"-c ", b"../", b"./", b"-e ")):
                    key = hashlib.sha256(str(req).encode()).hexdigest()
                if key not in environments:
                    env = Path(tmp) / key
                    venv.EnvBuilder(with_pip=True).create(env)
                    python = env / "bin" / "python"
                    subprocess.run([str(python), "-m", "pip", "install", "-r", str(req)], check=True, timeout=600)
                    environments[key] = python
                python = environments[key]
                streamlit = any((isinstance(n, ast.Import) and any(a.name.startswith("streamlit") for a in n.names)) or (isinstance(n, ast.ImportFrom) and (n.module or "").startswith(("streamlit", "agent_runtime"))) for n in ast.walk(tree))
                command = [str(python), "tests/runtime_smoke.py", str(path)] if streamlit else [str(python), str(path), "--help"]
                subprocess.run(command, check=True, timeout=60, stdin=subprocess.DEVNULL)
            except (OSError, SyntaxError, subprocess.SubprocessError) as exc:
                failed.append(str(path))
                print(f"FAILED {path}: {exc}", flush=True)
    if failed:
        raise SystemExit(f"{len(failed)} startup failures: " + ", ".join(failed))
    print(f"Shard {shard}: {len(paths)} startup checks passed")

if __name__ == "__main__":
    main()
