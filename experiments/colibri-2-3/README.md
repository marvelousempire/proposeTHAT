# Colibri 2.3 — research proposal

Purpose: determine whether this inference engine improves useful local answers or enables otherwise infeasible workloads while retaining existing Hermes/Qwen services.

Decision: HOLD runtime adoption. The isolated component test returned57; the fresh capacity guard stopped further model testing. No app installation, same-chat benchmark, model download or shared-service change occurred.

## Verified source

Official release: https://github.com/JustVugg/colibri/releases/tag/v2.3.0 (December 3, 2026).
Pinned commit: `2a89b1db88c2dac71d365c11385522da45e2e3b3`; annotated tag object `48fc8933a662bb1d6f30b3092fe2110c63517da1`. LICENSE at the tag is Apache-2.0. Model weights and optional dependencies need their own license review.

## Fit and comparison

Colibri is a C inference engine with GPU, RAM and SSD placement. It overlaps existing MLX/vLLM model serving; it is not a new model, Pineal retrieval engine or permission owner. Keep the existing Inkling parent and Hermes local-model study as baselines, with their dated receipts distinguished from fresh runtime state.

The release reports faster Inkling prompt processing and decoding, additional Qwen setup choices, Vulkan acceleration, tool JSON fixes and image editing. These are publisher measurements on named hardware, not measurements on our FiveMac or DGX. Independent reproduction is absent. GGUF quantization and native safetensors may differ: compare exact weights/precision and report any mismatch rather than attributing all gains to the engine.

## Recommendation

Prioritize Inkling and Qwen runtime comparisons, then tool compatibility. Treat SSD offload as a capacity fallback; measure cold-cache stalls and first useful answer before considering foreground chat. Do not infer interactive performance from decode throughput. New supported models are separate candidates, not automatically authorized downloads.

## Acceptance and recovery

NetworkTHAT/ClusterTHAT must freshly verify host identity, free capacity and reserved services. Review source/dependencies and demonstrate real OS isolation before executing upstream code. Use public fixed fixtures, same context and output limits, cold/warm runs and concurrent background load. Measure correctness, tool behavior, application-visible latency distributions, RAM/VRAM and SSD reads. Qualify each backend separately. Stop only experiment-owned resources and retain the unchanged accepted provider/default. No provider promotion, global installation or private-data egress is authorized by this research request.

Six numbered children are recorded in recommendations.json. Native app receiving, ACT presentation and production use remain unverified.

## December4 bounded execution

See [component proof](component-proof.json). Isolated local CLI arithmetic only; no app, routing or speed qualification. Colibri returned57;9.158s includes process/model load. It is stopped under the existing capacity guard. No same-chat comparison or speed improvement is established.

Reusable lesson: Check actual backend support and packaged dynamic-library closure before attributing publisher CUDA results to a Mac. Read fresh resource evidence before each model load.
