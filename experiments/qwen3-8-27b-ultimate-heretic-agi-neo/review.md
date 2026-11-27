# Model intake — 2026-11-19
**Decision: Isolated GGUF benchmark candidate, not a production replacement**

## Why Guide
Can a 27B community-modified, abliterated Qwen provide better private coding, research, tool-use and reasoning while respecting resource constraints, local privacy and owner effects?

## Actual evidence
Exact HF GGUF repository and quant variants are published. Publisher claims 50x Turbo Brilliance, AGI modes, 21 constructs and benchmark improvements. These claims require independently defined comparable workloads, controls, and results. No evidence of actual AGI or 50x measured speed.

## Whole-ecosystem comparison
- Existing DGX Qwen3-32B-FP8 service and existing local MLX Qwen workloads remain unchanged; prioritize no disruption.
- stackTHAT: source/quant, dependency closure, weights NAS storage and model identity.
- ClusterTHAT: eligible host and memory placement; MonitorTHAT actual health; NetworkTHAT authorized local paths.
- Hermes/Hello Avery Goodman: optional sandbox testing only, no automatic switch to live Telegram/CLI default or cloud route.
- Unsloth + LoRA/QLoRA: training only from independently compatible source checkpoint, never GGUF assumption.
- ACT V5/Bone Fast Look: research/report preview only when receiver is actually qualified.

## Expert review, provisional
Super Rick: demand same-prompt quality, correct source and tool reliability.
Scrappy-Doo: start at Q4_K_M, one host, a small test list.
Queen Yeah Right: model-card marketing is not independent quality measurement; test hallucinations and failure cases.
Ace Roundup: no adoption until resource and behavior receipts exist.

## Installation gate
Confirm model pin, quant file name, file checksum, current hardware and installed engine versions. A sandboxed local llama.cpp server with an owner-assigned endpoint is preferred; do not pipe third-party installers or change global Hermes config. Compare baseline and candidate before acceptance.

**Observed installed? NO. Benchmark passed? NO. Current production default changed? NO.**
