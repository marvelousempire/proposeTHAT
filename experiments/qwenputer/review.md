# Qwenputer research · November 19, 2026

Original: https://github.com/divagr18/qwenputer. Model: https://huggingface.co/divagr1925/Qwen3.5-4B-Qwenputer

## Function / result
Candidate technology for exact computation performed within modified Qwen3.5 weights, including CPU-like state and internal computation, without an external tool executor for the specific compiled functions. Value to prove: actual faster or more reliable local task execution than a normal Qwen + deterministic calculator on the same host and workload.

## Unique ideas
- Compiled RISC-V CPU in model weights, not merely prompting a model to simulate a CPU.
- DeltaNet state used as memory.
- Experimental in-weight filesystem and neural processor.
- QwenFX separate research on an embedded coding agent.
Publisher demonstrates CPU tests, CHIP-8 and C/MicroPython, but exact version and scope require audit.

## Where we are stronger
Our owned Qwen runtime, Hermes/Hello, function/role permissions, safe external tool execution, local durable stores, independently verifiable network/host actions and ClusterTHAT multi-machine orchestration. Qwenputer does not replace these. A function inside weights might be much slower than running native code for that function.

## Hardware reality
FiveMac M5 Max 128 GB has sufficient **capacity for candidate-sized weights on paper**, but required Triton/CUDA paths may be unsupported on Apple Metal. DGX Spark GB10 128 GB is candidate for CUDA path, **only if exact model and kernels work** and Qwen3-32B-FP8 remains untouched. NAS and Thunderbolt NVMe are storage resources, not memory additions. No host was probed. ClusterTHAT can compare independent tasks versus pipeline; cannot assume cross-vendor single-model sharding.

## Safety and privacy
No third-party model inference, cloud fallback, unattended code execution, or private data export. Treat firmware and instruction payloads as code and sandbox accordingly. Record model provenance, licenses, runtime dependencies, reproducible checksums and benchmarks.

## Decision
**RESEARCH, isolated local proof only.** No download, installed runtime, machine benchmark, ACT V5 receiving or verified advantage yet.
