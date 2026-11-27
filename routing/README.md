# Market Compass intake router — deterministic source micro-slice

proposeTHAT can now distinguish two requests. **Product-improvement mode** audits the existing Market Compass app and recommends repairs or additions under its owner. **Outside-trading-source mode** compares a trading-related outside source in both directions against Market Compass. Both are research-only. The code routes requests; **it does not itself conduct the audit, write a dossier, open a Market Compass app screen, or forward a message automatically**.

From the accepted local proposeTHAT checkout:

```sh
python3 routing/trading_intake.py "proposeTHAT Market Compass: audit the alerts and receipts"
python3 routing/trading_intake.py "Compare an Invo trading app to Market Compass"
cd routing && python3 -m unittest -v test_trading_intake
```

The JSON includes `route`, `owner`, `mode`, permitted research actions and explicit `trade_execution=false`, `score_influence=false`, `automatic_owner_intake=false`. Forward the classified request to the existing owner **only through an approved, verified receiving method**. Keep private request text local; do not commit it to a public review.

**Owner-mode researcher:** verify the actual repository, current STATUS and nine-chapter handbook, tests, existing 115 node IDs, Market Studio and Actor ownership, Gitea-versus-GitHub source revision, and any last commissioned FiveMac receipt. Produce individually numbered candidate improvements with FUNCTION, measurable RESULT, prior implementation reference, two-sided evidence, unknowns, safety boundary, and next bounded test. Do not assume an untested feature is missing or a GitHub commit is live.

**Outside-source researcher:** preserve original source and revision, license, limitations and prior review; use Market Compass's [two-way intake specification](https://github.com/marvelousempire/app-market-compass/blob/main/docs/TRADING-SOURCE-INTAKE-AND-TWO-WAY-COMPARISON.md). Never copy an outside execution service, access broker secrets, infer profitable performance, or silently modify Market Compass scoring.

**Authority:** The canonical skill is [AI Skills Library](https://github.com/marvelousempire/ai-skills-library/blob/main/skills/research/proposethat-research-inventory/SKILL.md). This file is a small read-only classifier, not a second trading app. Real Hermes skill receiving, Market Compass intake and live FiveMac acceptance remain distinct, unverified steps.


## Direct local owner receiving (new source implementation)

An approved local request can now be delivered to Market Compass using the explicit **tools/submit_market_compass.py** bridge. It runs the existing classifier, permits only an HTTP loopback owner endpoint, POSTs a bounded request, and performs a second GET to prove the owner stored the exact text. It refuses to claim success if the owner does not read back the same request or if the no-trade/no-score conditions are missing.

On a clean, accepted proposeTHAT checkout with the updated Market Compass source running locally:

    python3 tools/submit_market_compass.py --description "proposeTHAT Market Compass improve research" --subject "Market Compass" --goal "Find one measurable improvement" --base-url http://127.0.0.1:8000

To inspect the packet without any network call, add --dry-run. To test without an actual Market Compass process, run:

    python3 -m unittest tests/test_market_compass_handoff.py -v
    make test

The server saves private, source-only records; **it does not run outside research, load Hermes, install skills, contact third-party services or promote Gitea source**. First verify the actual local service host/port. The accepted Market Compass version must include the owner endpoints at /api/proposethat/intakes; an older commissioned version will not receive the packet.
