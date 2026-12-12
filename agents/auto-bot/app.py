import argparse
import json

def analyze(data):
    expected=set(data["expected"])
    observed=set(data["observed"])
    return {"missing":sorted(expected-observed),"unexpected":sorted(observed-expected)}

def main():
    parser=argparse.ArgumentParser(description="Crypto transfer reference reconciliation")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
