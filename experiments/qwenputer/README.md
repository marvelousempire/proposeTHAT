# Qwenputer — experimental computer inside Qwen3.5-4B

Official source: https://github.com/divagr18/qwenputer
Model: https://huggingface.co/divagr1925/Qwen3.5-4B-Qwenputer

This is **not another general Qwen chat model**: compiled, deterministic RISC-V / calculator circuits precede Qwen layers, with model recurrent state used as RAM. Additional independent research lines include QwenFX agent, in-weight filesystem, NPU and QwenPU vector operations. Publisher's demonstrations and numbers are not verified locally.

## Whole-ecosystem comparison
- Language Pie: possible new form of combined algorithm/inference execution rather than generic Python/Rust/Go shell.
- Optimus Instant Baby and Automata: study whether deterministic in-model execution reduces round trips in bounded calculations; do not assume existing runtime/agent code can be replaced.
- ClusterTHAT: compare local FiveMac (Apple Metal, compatibility unknown) versus custom DGX GB10 (CUDA/Triton compatibility unknown) and parallel task placement. One in-weight CPU is **not distributed memory between hosts**.
- Hermes/Hello: maintain protected Qwen3-32B-FP8 service, model defaults, local-only inference and agent command authority.
- ROMTHAT/gameTHAT: interesting CHIP-8/RISC-V simulation science, not evidence of emulator parity.
- SkillTHAT/ModelTHAT: pin exact source/model/checkpoint and test deterministic behavior.

## Privacy and host controls
No third-party enterprise inference, Cloudflare Workers, hosted browser or remote model endpoints; no uploaded private prompts, credentials or checkpoints. Public upstream model download requires explicit owner-approved source and model integrity checking. No production service changes. Source terms are not permission to execute arbitrary coding-agent actions.

## Experiment
1. Read and pin repo commit and exact model version.
2. Check available CUDA/Triton/Transformers/Mac-compatible kernels and real memory before choosing host. Do not assume all PyTorch Triton paths work on M5 Metal.
3. Isolate one deterministic arithmetic/RISC-V program and verify exact independent outputs against a standard local CPU implementation; check negatives and stop conditions.
4. Compare actual latency, output correctness and memory against a standard local Qwen+calculator tool and existing Hermes workflow.
5. Only if meaningful, investigate QwenFX/filesystem separately. Distinguish transient DeltaNet state from persistent durable storage.
6. Preserve read-only experimental report; no production model or ACT receiving until owner proofs.

`make check`, `make test`, `make status`, `make go`, `make stop` are metadata-stage controls. `go` always HOLDs until a genuine isolated, locally verified runtime is developed.
