import json
import math
import statistics
import sys

def analyze(prices):
    if len(prices) < 2 or any(not isinstance(p, (int, float)) or isinstance(p, bool) or not math.isfinite(p) or p <= 0 for p in prices):
        raise ValueError("Provide at least two positive finite prices")
    returns = [math.log(b)-math.log(a) for a,b in zip(prices,prices[1:])]
    peak = prices[0]
    drawdown = 0.0
    for price in prices:
        peak = max(peak, price)
        drawdown = max(drawdown, 1-price/peak)
    return {"log_return": sum(returns), "period_volatility": statistics.pstdev(returns), "max_drawdown": drawdown}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    print(json.dumps(analyze(json.load(sys.stdin)), allow_nan=False))
