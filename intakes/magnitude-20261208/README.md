# Magnitude — staged technology intake (2026-12-08)

**Decision:** PROPOSED / runtime HOLD. Not installed, tested, integrated or approved for production. This is a GitHub candidate, not canonical Gitea publication. Gitea read attempt returned 429; GitHub inventory and code search showed no Magnitude entry, but canonical deduplication is pending. No model or third-party installer executed. No private hardware telemetry queried. No ResearchTHAT/TWO/HOCC owner dispatch or receipt fabricated.

## Original discovery
> Magnitude just passed 10,000 GitHub stars. It runs large open models on the hardware you already have, splitting the work across GPU, RAM and SSD, then tuning kernels for your specific chip. It works with Pi, OpenCode, Codex and Claude Code.

## Source and evidence
- https://github.com/magnitudedev/magnitude — upstream README, Apache-2.0, 11k+ stars in retrieved snapshot; exact star count varies.
- https://magnitude.dev/ — vendor architecture and integration claims; supported GGUF families, sparse mixture-of-experts, predictive expert loading, hardware-specific kernels and OpenAI-compatible API. Hermes also listed.
- https://magnitude.dev/benchmarks — vendor benchmark release v0.3.20 dated 2026-12-07. Immutable source revision, artifact checksums, dependency and model licenses still to verify before execution.
- https://trend.ondo.sh/github/r/magnitudedev--magnitude/en.html — third-party tracker reports 10,348 stars on Dec 6; not independent performance proof.

## Published baseline (tokens/sec generation; vendor only)
| Model | DGX Spark 128 GB | Mac mini M5 Pro 48 GB | Reported disk size |
|---|---:|---:|---:|
| Inkling 2 Mini | 86 | 75 | 19 GB |
| Qwen 4 35B A3B | 162 | 99 | 44 GB |
| Qwen 3.8 Flash Next | 93 | 56 | 66 GB |
| GLM 5.3 Flash | 36 | not reported | 102 GB |
| DeepSeek V4.1 Flash | 46 | 13 | 249 GB |
| Inkling 2 Small | 18 | not reported | 191 GB |

Vendor settings: 64k context, speculative decoding enabled; quantizations vary across models (and potentially hardware); these are not measured FiveMac results, quality parity, end-to-end latency, or cross-engine proof.

## Causal mechanism and limits
Sparse models activate a subset of experts per token; memory tiers cache and load experts on demand. This is not general distributed inference across computers, not a promise of dense-model efficiency or ANE support. On unified-memory hosts GPU and system memory share physical capacity. Disk latency, quantization quality, active working set and concurrent load remain limiting. Stars are adoption interest, not performance proof.

## Owner and hardware boundaries
Pineal measures; ClusterTHAT selects an admitted host; Language Pie exposes a replaceable execution binding; HermesTHAT/Hello consume the local API; Oh Negative presents existing settings and controls. ResearchTHAT evidence, TWO observation, HOCC review and Niece independent acceptance remain pending. FiveMac and DGX Spark are intended trial hosts subject to fresh owner telemetry and resource approval; keep existing MLX/vLLM/SAHS paths untouched. No production port or worker identity guessed. NAS may hold approved artifacts only; don't assume remote NVMe behaves like local disk. Oh Negative canonical source and exact capability inventory not verified; no conversion or receiving asserted.

## Acceptance sequence
1. Reconcile canonical Gitea and current owner sources; deduplicate; pin release/source, verify hashes, dependency/model licenses; preserve existing protected services.
2. Inspect approved sandbox: host/secret isolation, network default deny, local bind, resource caps, teardown and recovery; HOLD if absent. Download from approved upstream only after bounded approval. Disable auto-update and external fallback.
3. Record actual host resource and health; start small supported model; test offline generation and local API with non-sensitive fixtures. Measure cold/warm time to first token, tokens/sec, total task latency, memory, SSD reads, quality, temperature, power where available, failures and concurrent sessions.
4. Compare against eligible MLX/vLLM/SAHS using same model, quantization and settings where available; label unequal comparisons. Test structured tool calls, cancellation, pressure, denial and recovery; check no unapproved egress. Large model is gated by free space, memory, quality and safe workload.
5. Receive only after independent proof: existing ClusterTHAT registration, Pineal measurements, Language Pie binding, HermesTHAT consumer and Oh Negative cassette with five cards (host fit, model, benchmark, agent, evidence). Use existing MicroSlice/PF allocation; no new controller or scheduler.
6. Use canonical generator to create full experiment and 13-section record; run make inventory, inventory-check, check, test, acceptance on accepted checkout. Preserve version and evidence, native receipts, rollback and one-command FiveMac receiving through established owner. No Five Star claim before operational acceptance.

## Children
- magnitude-r01 — Hardware fit: Read CPU/GPU/unified memory, SSD capacity, throughput and live pressure; no fleet mutation. Proof: Verify current host telemetry on FiveMac and Spark and refuse stale samples.
- magnitude-r02 — Isolated runtime: Run a pinned, authenticated Magnitude build in an approved host-isolated environment. Proof: Verify sandbox, release digest, dependency and model licenses, local bind and network default-deny; run small supported model.
- magnitude-r03 — SSD expert streaming: Measure model generation when weights exceed physical memory without destabilizing host. Proof: Compare identical model/quant/context with disk and RAM counters; monitor responsiveness, temperature, and abort thresholds.
- magnitude-r04 — Engine comparison: Measure useful speed and quality against existing MLX, vLLM and eligible SAHS routes. Proof: Use identical model/quant where possible, fixed prompts, cold/warm runs, TTFT, generation speed, memory, energy and quality; report non-comparable configurations.
- magnitude-r05 — Agent interoperability: Serve structured messages, tool calls, streaming and cancellation through a private adapter. Proof: Use synthetic fixture with actual local endpoint and Hermes; test failure, cancellation and zero unapproved egress; no global agent config.
- magnitude-r06 — Worker placement: Admit only evidence-qualified worker/model pairs and route by resources and policy. Proof: Test busy worker, stale health, rejected placement, queue/cancel and explicit local-only fallback.
- magnitude-r07 — Oh Negative controls: Expose model selection, settings, start/stop, health, resource limits, and proof through existing owner anatomy. Proof: Review current canonical owner revision, allocate existing PF and MicroSlice identities, prove actual mounted controls and independent result; no new scheduler.
- magnitude-r08 — Inventory and delivery: One traceable record, receiving command, rollback and dated native evidence. Proof: Generate canonical 13-section record and living indexes on qualified checkout, run gates and independently accept on FiveMac and Spark.

## Stage receipts
Public source research: completed, publisher claims distinguished. Canonical source reconciliation: HOLD (Gitea connector 429). Upstream exact revision, sandbox, hardware inspection, installation, benchmark, native acceptance, inventory generation and council participation: HOLD. The staging area intentionally does not modify generated indexes or canonical source.
