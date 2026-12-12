"""Translation glossary coverage."""
import argparse
import json

def analyze(data):
    import re
    words=set(re.findall(r"\w+",data["text"].casefold()))
    return sorted(t for t in data["terms"] if t.casefold() not in words)

def main():
    parser=argparse.ArgumentParser(description="Translation glossary coverage")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
