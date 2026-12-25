# OpenTick — approved candidate, staged source intake (2026-12-21)

Research parent: [proposeTHAT #57](https://github.com/marvelousempire/proposeTHAT/issues/57). Receiving owner: [Market Compass #31](https://github.com/marvelousempire/app-market-compass/issues/31).
Original intent: evaluate the self-hosted TradingView alternative for the existing trading application; preserve existing work.

## Frozen evidence and scope
- Candidate: [RitOnchain/opentick @ 5ca2a77fc4cc3e97cfd19509753653a6c237b265](https://github.com/RitOnchain/opentick/tree/5ca2a77fc4cc3e97cfd19509753653a6c237b265), MIT (README and LICENSE).
- Existing owner: [Market Compass @ 460c04cba7a15e0ffe00abdba20b9aaafccb73da](https://github.com/marvelousempire/app-market-compass/tree/460c04cba7a15e0ffe00abdba20b9aaafccb73da).
- Reviewed upstream web/engine.js, crates/adapters/src/lib.rt, crates/server/src/main.rt. Reviewed owner workstation_studies.py, workstation_data.py, workstation.py, paper_trading.py, web/local-market-chart.js, proposethat_intake.py.
- Source review only. Publisher's size/speed/RAM claims not benchmarked. FiveMac/DGX ARM cannot be assumed to run the native x86-64 Rattle toolchain. Browser pure calculations are the first candidate.

## Decision: reuse selectively, not replace
| ID | Function and result | Current decision |
|---|---|---|
| opentick-r01 | Compare lightweight UI rendering and same-fixture visual fidelity, chart payload and latency | Benchmark against pro-workstation and local-market-chart; not admitted |
| opentick-r02 | Compare SMA/EMA/RSI/MACD/BB/ATR/stochastic/VWAP against TA-Lib and owner conventions | Reference only; differences in seeding, timestamps, warmup, New York vs UTC sessions must be explicit |
| opentick-r03 | Preserve annotation coordinates when viewport, timeframe and reload change | Compare against existing drawing owner |
| opentick-r04 | Exercise threshold crosses/cooldown and stale quotes | Compare before adapting; no alert on synthesized observation |
| opentick-r05 | Replay without future leakage | Reject chart-only replay as trade-history proof: orders still run on current prices |
| opentick-r06 | Compare deterministic integer accounting | Local simulation only, never replace explicit Alpaca paper ledger; test Number conversion at large magnitudes |
| opentick-r07 | Validate depth data provenance/ordering | Keep simulated book separate, explicit opt-in feeds; reject automatic live-to-synthetic source fallback for evidence |
| opentick-r08 | Compare portable offline pure-function path | Approved sandbox required; no connect(), native server, credentials or runtime deployment |

The upstream browser fallback is explicitly tagged by its UI; it is automatic, not a claim that the upstream UI hides it. Native bars are synthetic. Its ingestTick gap bars use the prior close as the next open; Market Compass actual-event opening price must be the first recorded trade. Its notional multiplies via BigInt and then converts to Number, which cannot guarantee exact integer micro-dollar values throughout the declared amount range. These are source-derived findings, not candidate runtime test results.

## Initial executable qualification fixtures
Run `python3 check_fixtures.py` from this folder: six reference expectations passed locally using an independent rational/integer oracle. `node --check compare.cjs` passed syntax validation. The comparison harness is prepared but not executed against the candidate. It intentionally checks actual-first-trade and integer precision requirements rather than pretending existing semantics are equivalent. In a *proved* sandbox only, check the upstream commit and license then `node compare.cjs /approved/pinned/opentick/web/engine.js`. Record per-case errors and do not change expectations merely to make tests green. Test Market Compass separately using these same fixtures through its existing owner calls, with no broker access. All remaining drawing/replay/feed/UI/runtime benchmarks and regressions are open.

## Receiving path
Use existing ResearchTHAT/TWO and House of Cue Cards for independent review; Market Compass owns data and execution decisions, SAH/BenchmarkTHAT own actual measurements, Pineal owns existing matrix bindings, ClusterTHAT owns placement, MakeWAY constructs admitted MicroSlices for Oh Negative first with ACT V5 support. No additional registry or installation is introduced. Review exact current Oh Negative capability inventory before receiving. The eight candidate IDs here are provisional, not generated inventory entries. Each needs its own input/output/settings/refusal/recovery contract, owner-verifiable test and acceptance receipt.

## HOLD / rollback
Forge and GitHub shell checkout attempts failed certificate validation; no bypass attempted. OS isolation preflight using bubblewrap network namespace failed with operation not permitted. No candidate execution, production merge, live feed, credentials or order effects. This additive GitHub branch is a review handoff only, not canonical catalog admission. Canonical owner must check local/Forge clean state, deduplicate, complete 13-section record and children, run actual inventory generator and all regressions, establish sandbox isolation and independent review, then benchmark and receive only passing behavior. Rollback before admission is discarding this staged intake branch; existing app is unchanged.
