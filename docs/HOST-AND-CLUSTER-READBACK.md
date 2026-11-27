# FiveMac + DGX Spark — no-effects proving handoff

Status: owner-safety instructions; no physical probe performed in this GitHub edit.

## Why
An ordinary NVIDIA DGX Spark specification is not our customized Spark's active setup. An M5 Max specification does not establish mounted TB5 NVMe, current power mode or free unified memory. The evidence must be collected by the real host, not guessed from the repo or summed across devices.

## Current documented hardware anchors
- FiveMac: 16-inch MacBook Pro M5 Max, 18 CPU / 40 GPU cores, 128GB unified memory, 8TB internal SSD. Dated profile in `marvelousempire/yousirjuan:docs/NETWORKTHAT.md`.
- FiveMac HyperDrive Next / external Samsung 990 Pro NVMe: physical TB5-capable attachment in dated NetworkTHAT wiring. No current negotiated protocol, mounted volume or measured transfer proven by this file.
- DGX Spark: NVIDIA Grace Blackwell GB10, 20 CPU cores, 128GB coherent unified memory, 4TB-class internal NVMe. Historically configured with protected vLLM/Qwen3-32B-FP8 and specialty model lanes in Nephew. Live custom kernel/tuning/reservations have not been fetched here.
- DXP6800 Pro: a 10GbE-class direct DGX/NAS storage link is documented. NAS Thunderbolt4 attachments to Macs require their own measured link. DGX USB-C is not Thunderbolt.
- OneMac, TwoMac, BigMac and NAS are possible support workers; they cannot automatically pool GPU RAM.

## Generate snapshots on each actual host
From the reviewed proposeTHAT checkout, on FiveMac:
```sh
python3 tools/collect_host_snapshot.py --output "$HOME/.proposethat/private/fivemac-$(date -u +%Y%m%dT%H%M%SZ).json"
```
On DGX Spark, using an existing approved checkout on that machine:
```sh
python3 tools/collect_host_snapshot.py --output "$HOME/.proposethat/private/dgx-$(date -u +%Y%m%dT%H%M%SZ).json"
```

Snapshots use local read-only `system_profiler` / `sysctl` / `df` on macOS and `free` / `lsblk` / `nvidia-smi` on Linux where installed. They do not SSH, collect environment variables, show secrets from process arguments, download models, install dependencies, modify network or shut down any service. Files are private (0600), and the file path is deliberately under an ignored local directory. Snapshot `host_id` stays null until authenticated YouSirJuan/NetworkTHAT identity binding. Source tests do not prove snapshots ran.

**Still required:** actual service health/version, configured inference runtime, Torch/CUDA/MLX/llama.cpp variant, kernel and FlashAttention support, active model weight residency, worker power/thermal mode, usable free RAM, NAS free space, negotiated link and measured one-way/bidirectional transfer. These require additional owner-approved, read-only observations. Do not parse raw passwords or commit any private snapshot.

## Real ClusterTHAT comparison
Evaluate five modes with actual task measurements: FiveMac-only, Spark-only, independent parallel workloads, staged pipeline, and (only if a genuine cross-vendor runtime exists) distributed-model inference. Measure operator latency, tokens/second, first-token time, memory headroom, power, transfer, recovery and Qwen production contention. The best option is chosen by verified work and resource cost, not by an assumed '256GB unified GPU'. ClusterTHAT nominates; Automata admits; NetworkTHAT validates network and identity; stackTHAT validates runtime compatibility. If a stage lacks proof, leave it candidate or blocked.

## Incident and recovery
Never automatically stop or change production vLLM/Qwen, Hermes, network paths, Gitea, mounted NAS, secrets or model server defaults. On failed probes retain prior service state and record the failed observation. Escalate any necessary maintenance window to the original owner/approval.
