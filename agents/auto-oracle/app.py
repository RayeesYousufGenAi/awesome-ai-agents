import argparse
import json

def analyze(data):
    return sum(x["quantity"]*x["grams"] for x in data["items"])+data.get("packaging_grams",0)

def main():
    parser=argparse.ArgumentParser(description="Ecommerce basket shipping weight")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
