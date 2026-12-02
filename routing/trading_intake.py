#!/usr/bin/env python3
"""Deterministic, read-only proposeTHAT routing; no network or financial actions."""
import json
import re
import sys

TRADING = {
    "trading", "trader", "trade bot", "trading bot", "copy trading",
    "copy-trading", "stock market", "stocks", "forex", "crypto futures",
    "perpetual futures", "options trading", "stock screener",
    "technical indicator", "technical analysis", "rsi", "macd",
    "market compass", "portfolio trading", "brokerage", "hyperliquid",
    "invo trading", "involio",
}
AMBIGUOUS = {"training bot", "training bots", "training app", "training skills"}

def _is_owner_improvement(clean):
    """A proposal *about* Market Compass, not a rival's trading-source intake."""
    if "market compass" not in clean:
        return False
    if re.search(r"\b(?:compare|comparison|versus|vs|against|competitor|external)\b", clean):
        return False
    return bool(
        re.search(r"\b(?:audit|improve|improvement|improvements|enhance|enhancement|upgrade|inspect|refine|roadmap)\b", clean)
        or "proposethat market compass" in clean
        or "proposethat for market compass" in clean
    )

def route(description):
    if not isinstance(description, str):
        raise TypeError("description must be text")
    clean = re.sub(r"[^a-z0-9]+", " ", description.lower()).strip()
    if not clean:
        return {"route": "needs-clarification", "reason": "No subject supplied."}
    padded = " " + clean + " "
    evidence = sorted([
        term for term in TRADING
        if (" " + term.replace("-", " ") + " ") in padded
    ])
    if _is_owner_improvement(clean):
        return {
            "route": "market-compass",
            "owner": "marvelousempire/app-market-compass",
            "mode": "owner-improvement",
            "rule": "inspect-existing-product-before-proposing",
            "evidence": evidence,
            "actions_permitted": ["research", "compare", "propose"],
            "trade_execution": False,
            "score_influence": False,
            "automatic_owner_intake": False,
        }
    if evidence:
        return {
            "route": "market-compass",
            "owner": "marvelousempire/app-market-compass",
            "mode": "outside-trading-source",
            "rule": "mandatory-two-way-comparison",
            "evidence": evidence,
            "actions_permitted": ["research", "compare"],
            "trade_execution": False,
            "score_influence": False,
            "automatic_owner_intake": False,
        }
    if any((" " + term + " ") in padded for term in AMBIGUOUS):
        return {
            "route": "needs-clarification",
            "reason": "Training and trading intent are not interchangeable.",
        }
    return {
        "route": "proposeTHAT",
        "owner": "marvelousempire/proposeTHAT",
        "reason": "No explicit trading evidence; a human may reclassify.",
    }

if __name__ == "__main__":
    print(json.dumps(route(" ".join(sys.argv[1:])), indent=2))
