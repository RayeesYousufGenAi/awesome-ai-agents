import argparse
import json

def analyze(data):
    return [w*(1+data["redshift"]) for w in data["rest_wavelengths"]]

def main():
    parser=argparse.ArgumentParser(description="Astronomical redshift wavelength calculator")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
