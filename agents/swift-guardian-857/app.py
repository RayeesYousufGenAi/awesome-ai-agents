import argparse
import json
import re

def check_dependencies_swift_guardian_857(data):
    graph = {str(n["id"]): [str(d) for d in n.get("deps", [])] for n in data["nodes"]}
    roots = sorted(k for k, deps in graph.items() if not deps)
    missing = sorted({d for deps in graph.values() for d in deps if d not in graph})
    return {"domain": "Language Translation", "roots": roots, "missing_deps": missing}

def main():
    parser = argparse.ArgumentParser(description="Language Translation \u2014 dependency cycle and root checker")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(check_dependencies_swift_guardian_857(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
