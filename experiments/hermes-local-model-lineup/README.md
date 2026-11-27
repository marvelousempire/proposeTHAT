# hermes-local-model-lineup — local-only ecosystem evaluation

Source: https://github.com/unslothai/unsloth

**Role:** Local model selection, serving, quantization and fine-tuning comparison

**Expected result:** Benchmark trainable and deployable Qwen, DeepSeek, Mistral, GLM, Kimi and gpt-oss on actual FiveMac/DGX under Hermes tool tasks

## What we actually have already
GGUF is commonly a quantized inference file for llama.cpp; model training should use separately supported source checkpoint via Unsloth or verified MLX LoRA. Existing Qwen3-32B-FP8 must remain unchanged; MLX/Metal Mac, CUDA/vLLM DGX and optional llama.cpp are separate seats.

### Owner hierarchy
ModelTHAT → Hermes → Automata → NetworkTHAT/YouSirJuan → ClusterTHAT → stackTHAT → SkillTHAT. These are roles for evidence comparison, not permission to install a second engine.

### Unknowns
- Actual current installed model catalog and Unsloth compatibility unknown
- Live KV/memory/power/network data and protected inference capacity unmeasured

### Restrictions
No cloud inference, no automatic model downloads, no credential collection or remote model fallback. All execution, LLM inference, screenshots, agent memories, credentials, and private projects remain local. Internet retrieval of public model source requires separate permission and verified hashes. No hosted Claude/GPT/Gemini/OpenRouter inference or remote agents. Neither a skill manifest nor a source checkout is installed runtime evidence.

### Actions
`make check` and `make test` are static research checks. `make go` refuses pending exact owner and live hardware qualification. No production services or ports touched.
