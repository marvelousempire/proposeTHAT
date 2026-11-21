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
