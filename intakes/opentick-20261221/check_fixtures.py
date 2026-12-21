"""Independent reference calculations. Does not import or execute upstream code."""
from fractions import Fraction
import json
from pathlib import Path

def expected(case):
    cid = case["id"]
    if cid == "sma-3":
        p = case["period"]
        xs = case["closes"]
        return [Fraction(sum(xs[i-p:i]), p) for i in range(p,len(xs)+1)]
    if cid == "ema-3":
        p = case["period"]
        xs = case["closes"]
        prev = Fraction(sum(xs[:p]),p)
        result = [prev]
        for x in xs[p:]:
            prev += Fraction(2,p+1)*(x-prev)
            result.append(prev)
        return result
    if cid.startswith("rsi-"):
        ds = [b-a for a,b in zip(case["closes"],case["closes"][1:])]
        gains = sum(max(d,0) for d in ds)
        losses = sum(max(-d,0) for d in ds)
        return [Fraction(100*gains,gains+losses) if gains+losses else 50]
    if cid == "gap-first-real-trade":
        return case["first_trade"]
    if cid == "micro-dollar-exactness":
        return str(int(case["price_micro"])*int(case["quantity_micro"])//1_000_000)
    raise ValueError(cid)

def main():
    data = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    assert data["synthetic_only"] is True
    ids = set()
    for c in data["cases"]:
        assert c["id"] not in ids
        ids.add(c["id"])
        target = c.get("expected",c.get("expected_open",c.get("expected_notional_micro")))
        assert expected(c) == target, c["id"]
        print("PASS reference",c["id"])
    print(f"{len(ids)} independent reference checks; upstream and Market Compass execution NOT RUN.")

if __name__ == "__main__":
    main()
