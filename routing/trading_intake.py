#!/usr/bin/env python3
"""Pure classifier for handoff; no network, API effects, trades or side effects."""
import json
import re
import sys

TRADING = {"trading","trader","trade bot","trading bot","copy trading","copy-trading",
"stock market","stocks","forex","crypto futures","perpetual futures","options trading",
"stock screener","technical indicator","technical analysis","rsi","macd",
"market compass","portfolio trading","brokerage","hyperliquid","invo trading","involio"}
AMBIGUOUS = {"training bot","training bots","training app","training skills"}

def route(description):
    if not isinstance(description,str):
        raise TypeError("description must be text")
    clean=re.sub(r"[^a-z0-9]+"," ",description.lower()).strip()
    if not clean:
        return {"route":"needs-clarification","reason":"No subject supplied."}
    padded=" "+clean+" "
    evidence=sorted([term for term in TRADING if (" "+term.replace("-"," ")+" ") in padded])
    if evidence:
        return {"route":"market-compass","owner":"marvelousempire/app-market-compass",
                "rule":"mandatory-two-way-comparison","evidence":evidence,
                "actions_permitted":["research","compare"],"trade_execution":False}
    if any((" "+term+" ") in padded for term in AMBIGUOUS):
        return {"route":"needs-clarification","reason":"Training and trading intent are not interchangeable."}
    return {"route":"proposeTHAT","owner":"marvelousempire/proposeTHAT",
            "reason":"No explicit trading evidence; a human may reclassify."}

if __name__=="__main__":
    print(json.dumps(route(" ".join(sys.argv[1:])),indent=2))
