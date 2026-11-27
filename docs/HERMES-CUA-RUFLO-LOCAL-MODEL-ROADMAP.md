# Hermes + CUA + Ruflo + local model placement — 2026-11-19

**Decision:** Adopt research method; test CUA via the *existing Hermes toolset*; selectively assess Ruflo plugins; compare models on exact customized FiveMac/DGX; keep all inference and private controls self-hosted. **No installation or default switch has occurred.**

## What already exists in the owned system
- Nephew pins `ruflo@3.25.1` in `src/ruflo-pinned-version.js`. Earlier attempt to vendor the entire ~62 MB Ruflo monorepo failed build due dependencies; native pinned passthrough succeeded. No second full Ruflo agent daemon recommended.
- Hello/Nephew browser modes include private Playwright Chromium, loopback CDP and real Safari. Native desktop authority remains with Drive My Mac / Hermes CUA under approved contracts.
- Documented Hermes and ClusterTHAT owner workflows, Qwen3-32B-FP8 on DGX, M5 MLX serving, model/skill/routing proposals exist. Actual current machine versions, environments and service health must be reobserved.
- NetworkTHAT confirms FiveMac is **M5 Max MacBook Pro** 18 CPU/40 GPU cores, 128 GB unified RAM, 8 TB internal SSD, external HyperDrive Next TB5 + NVMe. DGX Spark is custom **GB10 128 GB**, not default unmodified vendor setup. NAS/DGX 10GbE are storage/data paths; two distinct 128GB hosts do not automatically share model memory.

## Proposed existing-owner architecture
1. **Hello/Nephew intent and permission** receives user's exact words.
2. **Hermes** stays the conversational/tool worker; `computer_use` delegates to the Hermes-bundled `cua-driver` on the actual machine, only for native UI jobs. Use existing Hello `browser_exec` / Playwright/connected browser for browser work, and native API/files/terminal tools for direct deterministic actions.
3. **Automata** admits effects, bounded approvals; no YOLO, no private screenshots or browser sessions sent to enterprise endpoints.
4. **ClusterTHAT** nominates host by measured capacity/reachability; only work genuinely helped by multiple workers is split.
5. **Ruflo** supplies a selectively audited learning/federation/testgen or workflow module **only if** it adds value to existing Nephew and SkillTHAT; avoid unguarded full project init, cloud-provider defaults or duplicated hooks/daemon/memory.
6. **Model runtime** uses locally served MLX/Metal on Mac, approved vLLM/CUDA on DGX, and optional llama.cpp/GGUF on qualified host; no hosted API/remote agent automatic fallback. The training source and inference artifact are different objects.
7. **stackTHAT / NetworkTHAT / MonitorTHAT** provide dated provenance/installed model/runtime/energy/storage state. proposeTHAT owns comparisons and records, not running agents.

## Model shortlist for measured evaluation, not model installation
| Family | Candidate role | Hardware considerations | Training |
| --- | --- | --- | --- |
| Existing local Qwen3-32B-FP8 | Control baseline: coding, tools, reasoning | DGX protected service, no eviction or config changes | Pin original trainable checkpoint separately |
| Qwen3.5-35B-A3B | Versatile fast/medium agent + vision test | 35B total, ~3B activated per token; total weights and KV still occupy memory; compare MLX on Mac and compatible CUDA/vLLM on Spark | Verify exact Unsloth/MLX base checkpoint and recipe |
| Qwen3.5 4B or 9B | Fast planner, structured tool intents, LoRA lab | FiveMac local and DGX candidate after engine check | Unsloth Qwen3.5-4B notebook exists; meaningful small test first |
| Qwen3.8 27B and unofficial abliterated variants | Specialist reasoning candidate | GGUF Q4/Q5 on M5 with llama.cpp; explicit source and license pin | Never assume GGUF is a trainable Unsloth base |
| Mistral open-weight small/medium | Independent challenge model (coding/structured agent work) | Compare exact checkpoint and quant with available Mac/DGX runtimes | Depends on particular source, license and Unsloth support |
| DeepSeek V4.1 Flash / huge V4 | Long-context powerful competitor reference | Published high-end recipes need very large GPU farms/offload; do not claim native one-node DGX fits | Candidate only after architecture/weights check, likely not primary local |
| GLM/Kimi/gpt-oss | Optional independent specialist benchmark | Choose smaller validated local quant; many frontier variants exceed one host | Verify trainability individually and value over local Qwen |

GGUF is a compressed inference-file format (commonly llama.cpp), **not** a training method; llama.cpp is the engine. FP8 and AWQ are quantization/storage formats; vLLM is a high-throughput runtime. MLX is Apple's local ML framework. LoRA/QLoRA is fine-tuning of a compatible model checkpoint. Quantization lowers inference memory, but quality, context, flash attention/kernel compatibility and exact tokenizer must be tested.

## Source-grounded existing features and safe checks
Official upstream Hermes Computer Use docs: https://hermes-agent.nousresearch.com/docs/user-guide/features/computer-use
Existing Hello browser owner: https://github.com/marvelousempire/nephew/blob/main/docs/operator/hello-browser-control.md
Ruflo upstream: https://github.com/ruvnet/ruflo
Ruflo existing pin: https://github.com/marvelousempire/nephew/blob/main/src/ruflo-pinned-version.js
Unsloth training/serving: https://github.com/unslothai/unsloth
llama.cpp: https://github.com/ggml-org/llama.cpp
MLX-LM: https://github.com/ml-explore/mlx-lm
Qwen3.5-35B-A3B exact weights: https://huggingface.co/Qwen/Qwen3.5-35B-A3B

On the actual **already authorized Hermes checkout**, read-only checks:
```sh
hermes --version
hermes computer-use status
hermes computer-use doctor
hermes tools list
```
Do not call `hermes computer-use install`, `hermes update`, `npx ruflo init`, `curl | bash`, or enable CUA Accessibility/Screen Recording until owner-preservation and specific user consent are handled. On Mac, required operating-system permissions are granted by the operator to the approved driver identity and not claimed through GitHub actions.

## Test ladder
1. **No-effects assessment**: correct Hermes version, tool inventory, CUA driver health, pinned Ruflo and current host/model/storage facts. No production config changes.
2. **Controlled desktop trial**: temporary local window/document and bounded CUA capability manifest, local inference only, no browser account or private Finder folders; verify no-foreground/click/typed data and clean session stop.
3. **Local Ruflo comparison**: test one fixed workflow/test generator in a disposable project with no remote provider, no global hooks; compare Nephew's current result.
4. **Model compare**: identical held-out prompts for planning, coding, 24-tool accuracy, JSON/structured output, vision/GUI and error recovery; measure tokens/s, time to first token, memory and wattage on actual eligible host.
5. **Cluster**: first independent parallel tasks, then pipeline; attempt single model sharding only if actual cross-vendor backend/network evidence supports it. Validate behavior and output.
6. **Local-only egress audit and recovery**: deny-by-default outbound network for agent/model processes while allowing explicitly requested public web access; prevent cloud model fallback, telemetry with project contents and browser session export; verify actual egress with independent receipts.
7. **Owner acceptance**: only after proof and user approval, install a limited capability through existing Hermes/Nephew/SkillTHAT/ACT V5 owner.

**No proof inflation:** the new proposeTHAT source folder and typed v2 records are built and committed; real host audit, local model installation, CUA driver test, full Ruflo plugin evaluation, system-level receiving and actual ClusterTHAT benchmark remain unfinished.
