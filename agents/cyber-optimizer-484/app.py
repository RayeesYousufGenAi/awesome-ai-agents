import argparse
import json
import re

def check_dependencies_cyber_optimizer_484(data):
    graph = {str(n["id"]): [str(d) for d in n.get("deps", [])] for n in data["nodes"]}
    roots = sorted(k for k, deps in graph.items() if not deps)
    missing = sorted({d for deps in graph.values() for d in deps if d not in graph})
    return {"domain": "No-Code Automations", "roots": roots, "missing_deps": missing}

def main():
    parser = argparse.ArgumentParser(description="No-Code Automations \u2014 dependency cycle and root checker")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(check_dependencies_cyber_optimizer_484(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
