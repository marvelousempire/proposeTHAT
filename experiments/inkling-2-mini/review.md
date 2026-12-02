# Current native receiving · November27


Both direct native lanes are qualified at configured65,536 context: Mac MLX-vLM0.8.1 / MLX0.32.5 Metal GPU and DGX vLLM0.34.1rc1.dev254+gde7cf7f8c / CUDA13.0. They use original mixed NVFP4/MXFP8 safetensors and matching DSpark. Neither uses Ollama or GGUF, and ANE generation is not claimed.

Each passed8/8 direct fixtures,8/8 actual Go ClusterTHAT → Pineal Live → native engine fixtures and an actual native Hermes request. Named Mac services and the native Hermes profile are installed. Original Qwen services were restored after the operator's approved pauses: Mac arguments/preset unchanged, DGX exact container and98,304 context unchanged. Inkling is capacity guarded; DGX is stopped qualified standby. No automatic model pausing or default promotion is installed.

The final Mac short-fixture comparison passed8/8 for both: Inkling median4.360s versus Qwen3-Coder-Next4bit2.563s. DGX Inkling passed8/8 at7.141s; Qwen32B passed6/8 strict format checks because two factual JSON answers used Markdown fences. There is no qualified Qwen DGX overall median. Shared-load sequential runs and warm caches prevent causal speedup claims. Earlier8K trials remain historical in the receipt/review.

Inkling's speed comes from sparse experts, reused loop weights, native low precision and a matching speculative draft. Looping adds compute but can reduce written reasoning. Pineal uses that qualified generation backend and bounded retrieval; Inkling-specific training/pruning and its draft cannot be attached to an arbitrary Qwen or embedding model. DGX prefix caching is enabled; Mac MLX APC was false during tests.

See [native evidence](native-runtime-receipt.json), [historical Ollama trial](runtime-receipt.json) and [review](review.md). [ClusterTHAT implementation](https://gitmore.app/boss/clusterthat/pulls/181), [Nephew registration](https://gitmore.app/averygoodman/nephew/pulls/4758). Raw private receipts remain at `~/.local/share/inkling2-native/receipts/`, with hashes in the native evidence.

Sources: [publisher architecture](https://thinkingmachines.ai/news/inkling-2-mini/), [vLLM recipe](https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini?hardware=dgx_spark_gb10&features=reasoning,tool_calling,spec_decoding).

---

# Historical initial trial — superseded by native receiving above

# Inkling 2 Mini — November 27 trial

## 1. Identity and provenance
Official [announcement](https://thinkingmachines.ai/news/inkling-2-mini/) and [model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini), source revision `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`, Apache-2.0. Ollama `v0.40.18` Darwin archive SHA256 `015261f434d31d7f0781f8ba6b59cc8e1f70ecb562a4e6db44dfdd5e02f7e562` matched publisher checksums and GitHub release digest.

## 2. Function and result
Provide a usable local Inkling coding/chat trial. Recognize success through actual API replies, independently checked synthetic coding output and local entry-point receiving. An installed runtime or downloaded weights alone is insufficient.

## 3. Existing owners
Hermes owns agent use, ModelTHAT owns model selection, makeWAY/stackTHAT own resource routing, BenchmarkTHAT owns comparison, ClusterTHAT owns machine placement. Automata and SkillTHAT keep their existing execution/teaching authority. ACT V5 is presentation only; no ACT shell change is required for this model trial.

## 4. Useful difference and overlap
Publisher describes a 26.4B-parameter looped MoE with 3.4B active and 5.4B weight activations per token. Reported benchmark scores are publisher results, not local proof or an established advantage over installed Qwen.

## 5. Actual hardware
FiveMac reports 128 GiB unified memory, Apple M5 Max Metal and about 1.4 TiB free storage. Other machines were not probed or commissioned. Existing Qwen/Hermes and voice processes remain protected.

## 6. Runtime and format
Separate Ollama `v0.40.18`, official `inkling-2-mini:26b-a5b-nvfp4` native 4-bit variant. Use 8192-token trial context and one loaded candidate to bound memory. The public 1M-context claim is not a tested local operating setting.

## 7. Cluster placement
Single FiveMac worker only. No pooled RAM, remote compute, DGX change or production routing claim.

## 8. Performance
One warm synthetic Python generation measured 204 tokens / 7.55 seconds (27.03 tokens/s). Compare same-task quality and timings against the exact existing Qwen revision before choosing a default. Five Language Pie candidates and cross-machine speed are unmeasured; no fabricated numbers.

## 9. Privacy and risk
The final macOS sandbox denies file contents and attributes under the user home outside the dedicated trial directory, with only parent-directory metadata allowed for path resolution. Final inference profile blocks external outbound networking while allowing loopback. Runtime cloud features are disabled. Public upstream downloads are separate from inference. No private prompts are used for the initial tests.

## 10. Experiment and acceptance
Verify archive checksum; prove private-file/external-network refusal; download and verify model blobs; start the final offline process; test deterministic arithmetic, generated code and tool-call structure; verify the normal local entry point. Keep source and actual runtime receipts separate.

## 11. Decision
Operator authorized getting the named proposal going on November 27. Local trial passed the bounded arithmetic, coding, tool-format and Hermes checks; default promotion and comparative superiority remain unproved.

## 12. Presentation and receiving
No new ACT surface or public Door. The loopback model endpoint and separate existing Hermes CLI profile passed actual response checks. Native UI, vision and long-running autonomous workflows are separate, unproved capabilities.

## 13. Receipts and rollback
Private detailed receipts live locally under the trial directory, outside Git. Source records contain only non-sensitive summaries. Stop only the experiment-owned service to roll back; retain model cache and evidence. Existing Hermes configuration, sessions, default model and active local engines are preserved.

Actual bounded trial evidence is recorded in [runtime-receipt.json](runtime-receipt.json). Source Make targets remain held without experiment adapters; this is separate from the verified installed local service and profile.

## Native supersession — November27

The preceding sections describe the historical Ollama trial, not the requested final
architecture. [Current native receiving evidence](native-runtime-receipt.json)
records direct MLX/DSpark and matched Qwen fixtures. The original checkpoint is
reused without numerical conversion. Mac capacity admission currently refuses;
DGX full inference is not proved. The working Qwen services remain unchanged.

Why it can be efficient: sparse expert selection and native low precision reduce
weight traffic; shared middle-layer loops reuse stored weights while adding compute
and potentially shortening written reasoning. Pruning followed by recovery training
is a trained model property. DSpark is a matching draft model whose proposals are
verified together; acceptance determines benefit. Prefix reuse and bounded retrieval
can help Pineal's generation backend; none of these turns on trained looping or
accelerates arbitrary BM25/embedding work. See the official announcement and
[vLLM recipe](https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini).
