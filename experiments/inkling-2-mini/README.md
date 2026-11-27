# Inkling 2 Mini native integration

Both direct native lanes are qualified at configured65,536 context: Mac MLX-vLM0.8.1 / MLX0.32.5 Metal GPU and DGX vLLM0.34.1rc1.dev254+gde7cf7f8c / CUDA13.0. They use original mixed NVFP4/MXFP8 safetensors and matching DSpark. Neither uses Ollama or GGUF, and ANE generation is not claimed.

Each passed8/8 direct fixtures,8/8 actual Go ClusterTHAT → Pineal Live → native engine fixtures and an actual native Hermes request. Named Mac services and the native Hermes profile are installed. Original Qwen services were restored after the operator's approved pauses: Mac arguments/preset unchanged, DGX exact container and98,304 context unchanged. Inkling is capacity guarded; DGX is stopped qualified standby. No automatic model pausing or default promotion is installed.

The final Mac short-fixture comparison passed8/8 for both: Inkling median4.360s versus Qwen3-Coder-Next4bit2.563s. DGX Inkling passed8/8 at7.141s; Qwen32B passed6/8 strict format checks because two factual JSON answers used Markdown fences. There is no qualified Qwen DGX overall median. Shared-load sequential runs and warm caches prevent causal speedup claims. Earlier8K trials remain historical in the receipt/review.

Inkling's speed comes from sparse experts, reused loop weights, native low precision and a matching speculative draft. Looping adds compute but can reduce written reasoning. Pineal uses that qualified generation backend and bounded retrieval; Inkling-specific training/pruning and its draft cannot be attached to an arbitrary Qwen or embedding model. DGX prefix caching is enabled; Mac MLX APC was false during tests.

See [native evidence](native-runtime-receipt.json), [historical Ollama trial](runtime-receipt.json) and [review](review.md). [ClusterTHAT implementation](https://gitmore.app/boss/clusterthat/pulls/181), [Nephew registration](https://gitmore.app/averygoodman/nephew/pulls/4758). Raw private receipts remain at `~/.local/share/inkling2-native/receipts/`, with hashes in the native evidence.

Sources: [publisher architecture](https://thinkingmachines.ai/news/inkling-2-mini/), [vLLM recipe](https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini?hardware=dgx_spark_gb10&features=reasoning,tool_calling,spec_decoding).
