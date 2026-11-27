# Dated evaluation — 2026-11-19

## FUNCTION / RESULT
Local model selection, serving, quantization and fine-tuning comparison. Benchmark trainable and deployable Qwen, DeepSeek, Mistral, GLM, Kimi and gpt-oss on actual FiveMac/DGX under Hermes tool tasks

## TWO-WAY UNIQUE BENEFIT
GGUF is commonly a quantized inference file for llama.cpp; model training should use separately supported source checkpoint via Unsloth or verified MLX LoRA. Existing Qwen3-32B-FP8 must remain unchanged; MLX/Metal Mac, CUDA/vLLM DGX and optional llama.cpp are separate seats.

Existing owner comparison: ModelTHAT, Hermes, Automata, NetworkTHAT/YouSirJuan, ClusterTHAT, stackTHAT, SkillTHAT.

## ACTUAL SOURCE AND LIVE STATE
Source identified: https://github.com/unslothai/unsloth. Exact current revision and license pending. Actual current installed model catalog and Unsloth compatibility unknown. Live KV/memory/power/network data and protected inference capacity unmeasured. No live FiveMac/DGX/ClusterTHAT proof, no model/agent benchmark, no accepted ACT V5 receiving. Source research only.

## RISK AND PRIVACY
No cloud inference, no automatic model downloads, no credential collection or remote model fallback. Local model processing and execution only. No remote enterprise agent requests, telemetry with private content, cloud fallback, or global side effects. Explicit approvals and runtime egress verification required before adoption.

## RECOMMENDATION
Selective isolated testing behind existing owners, not another default model/harness or duplicate daemon. Preserve protected Qwen/Hermes/Ruflo paths and NAS data. Compare exact same test workload and measure correctness, speed, failure/recovery, tools, memory and owner receipts. HOLD if no verified local seat.
