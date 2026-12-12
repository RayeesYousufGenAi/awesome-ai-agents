import json
import sys

def analyze(graph, start):
    if not isinstance(graph, dict) or start not in graph:
        raise ValueError("Start must be a declared state")
    if any(not isinstance(v,list) or any(not isinstance(t,str) for t in v) for v in graph.values()):
        raise ValueError("Transitions must be lists of state names")
    dangling = sorted({(s,t) for s,targets in graph.items() for t in targets if t not in graph})
    seen = set()
    stack = [start]
    while stack:
        state = stack.pop()
        if state in seen or state not in graph:
            continue
        seen.add(state)
        stack.extend(graph[state])
    return {"unreachable": sorted(set(graph)-seen), "dangling": dangling, "terminal": sorted(s for s in seen if not graph[s])}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    print(json.dumps(analyze(**json.load(sys.stdin))))
