"""Audit unique dependency manifests without exceeding CI matrix limits."""
import hashlib
import subprocess
import sys
from pathlib import Path


def main():
    shard, total = map(int, sys.argv[1:])
    if not 0 <= shard < total:
        raise ValueError("Invalid shard")
    groups = {}
    for app in sorted(Path("agents").glob("*/app.py")):
        manifest = app.parent / "requirements.txt"
        if not manifest.is_file():
            raise SystemExit(f"Missing manifest: {manifest}")
        data = manifest.read_bytes()
        # Relative includes and local dependencies must retain their own context.
        key = str(manifest) if any(x in data for x in (b"-r ", b"-c ", b"../", b"./", b"-e ")) else hashlib.sha256(data).hexdigest()
        groups.setdefault(key, manifest)
    failed = []
    for manifest in list(groups.values())[shard::total]:
        result = subprocess.run([sys.executable, "-m", "pip_audit", "-r", str(manifest)], check=False, timeout=600)
        if result.returncode:
            failed.append(str(manifest))
    if failed:
        raise SystemExit("Audit failures: " + ", ".join(failed))
    print(f"Shard {shard}: audited dependency manifests from {len(groups)} groups")

if __name__ == "__main__":
    main()
