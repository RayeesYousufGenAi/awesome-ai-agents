"""Pipeline topological dependency validator."""
import argparse
import json

def analyze(data):
    from graphlib import TopologicalSorter
    graph=data["dependencies"]
    missing=sorted({p for parents in graph.values() for p in parents if p not in graph})
    if missing:
        raise ValueError("Unknown dependencies: "+str(missing))
    return list(TopologicalSorter(graph).static_order())

def main():
    parser=argparse.ArgumentParser(description="Pipeline topological dependency validator")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
