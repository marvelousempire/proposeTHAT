# Qwen3.8-27B Ultimate Heretic Uncensored Turbo Brilliance 50x AGI NEO
**November 19, 2026 | proposeTHAT model experiment | no deployment**

Exact model publisher: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF

This is a third-party, modified Qwen3.8 27B GGUF family, **not a new 50-times-faster AGI architecture**. The publisher advertises 21 AGI constructs, over 50 prompting/reasoning modes, lower refusal behavior, and 2–10%+ performance improvements; these are not independently proved for our tasks. Uncensored/abliterated tuning may increase unsafe or inaccurate responses; use for research behind normal system permissions.

## Comparisons and hardware
- FiveMac: 128GB system RAM in historic inventory, M5 Max with Metal; good candidate for isolated llama.cpp GGUF. Confirm current memory/Metal runtime and toolchain on machine.
- DGX Spark: plausible CUDA/GGUF host but already has a protected Qwen3-32B-FP8 route; never evict, retune or stop it to fit this model without separate approved maintenance.
- Existing model selection: compare Qwen3-32B-FP8, the local MLX Qwen variants, and existing abliterated models on identical prompts.
- Quantization: publisher-listed Q4_K_M about 16.8 GB file; Q5_K_M about 19.5 GB; Q6_K about 22.1 GB; Q8_0 about 28.6 GB. Runtime uses additional RAM for the attention cache and context. Evaluate 4K, 16K and 32K contexts before assuming claimed 64K–256K capacity.
- If you need vision, verify exact GGUF multimodal support and the separate ~0.9GB projector; don't infer from the model title.
- **Unsloth training rule**: GGUF is inference; only the upstream trainable safetensors checkpoint may be evaluated for Unsloth LoRA/QLoRA support, not claimed compatible without actual proof.
- Never download full repository (hundreds of gigabytes of quant variants). Pin and fetch only the single reviewed artifact and optional projector with known digests.

## One-command research status
```sh
make check
make test
make status
make go
```
The check/test targets validate the manifest, **not model inference**. `make go` refuses until a reviewed source pin, live resource inventory, approved owner and isolation plan exist.

## Benchmark targets
Record actual model/build/tokenizer/quant SHA, startup, prompt/prefill speed, output tokens/sec, RAM/VRAM, 24-tool calling, code patch correctness, refusal and hallucination behavior, reproducible reasoning, private local-only network behavior, quality versus existing Qwen3 on same task, and rollback. Keep settings and prompts in local receipts; no model weights or private inputs in GitHub. Changes to Hermes default, provider routes and server ports prohibited without explicit approval.
