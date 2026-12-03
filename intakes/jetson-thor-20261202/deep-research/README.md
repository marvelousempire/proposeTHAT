# Jetson Thor — prudence-first investigation | December 2, 2026 (ET)

**PARTIAL / HOLD.** Same investigation and parent as PR #32. Research request authorizes investigation, not purchase, install, cameras, new access or motion. Preserve the tested decode-only utility; it does not establish AI inference. The initial “research complete” wording was premature.

## Key finding
TensorRT Edge-LLM is officially supported on DGX Spark. The November 13 v0.12.0 release lists Qwen3.8-Flash-Next; the September 16 standardized agentic result is from Thor, not our Spark. Compare the existing protected route and bounded isolated candidate, exact model and source, no automatic upgrade. NVIDIA reports 52.33 output tokens/s, 247.12 ms median first token, 87.94% BFCL, 1007 turns in 24m36s vs 2h37m reference (about 6.38x). Different quantization and runtime: no isolated causality. Reference accuracy gate is single-turn; full browser first useful content is separate. v0.12.0 has documented prefill regression for some Thor models versus 0.10.1. Read https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/, https://mlcommons.org/2026/07/mlperf-inference-v61-edge-agentic/, https://github.com/mlcommons/inference/blob/master/language/edge-agentic/README.md, https://github.com/NVIDIA/TensorRT-Edge-LLM/releases, https://nvidia.github.io/TensorRT-Edge-LLM/0.12.0/user_guide/getting_started/limitations.html.

## Mechanism and anatomy
Sensor -> admitted timestamped capture -> decode/ISP -> bounded preprocessing -> qualified perception -> typed observation -> contextual reasoning -> existing owner authorization -> simulated or separately authorized action -> independent result. Protect the foreground conversation and reject stale data; not a claim of installed flow.

Matrix multiply, reduced precision and sparsity, memory traffic and roofline reasoning, exact-prefix and recurrent-state reuse, speculative verification, sensor sampling, pixel encoding, clock alignment, queue backpressure, serial-link latency, energy and thermal throttling. Distinguish measured values from arithmetic examples.

SoM, carrier, ARM CPU, Blackwell GPU and Tensor Cores, PVA, codec blocks, unified LPDDR5X, cache, PCIe/NVMe, camera and Ethernet interfaces, power/cooling. T5000 128GB, T4000 64GB; exact mechanical, electrical, supported sensors and software require full verified datasheet, carrier and firmware.

A roofline model separates compute ceilings from memory ceilings. A simple dense, one-token, 4-bit, one full weight-read-per-token model for 27B needs 13.5 GB of weights before scales, state and overhead; 273/13.5 = 20.22 ideal tokens/s, 614/13.5 = 45.48. That simplified model is not a physical universal bound; cached data, batch verification, sparsity, MoE and speculative decoding change bytes per accepted token. CPU, GPU, media, PVA and network are not interchangeable. Treat model outputs as observations or proposals, never as physical action authorization.

## Claim ledger
### jetson-thor-c01: Thor launched to enable local multimodal reasoning and real-world robotics.
- Why: Avoid cloud round trips and coordinate perception, reasoning and action.
- Interpretation: The design goal is local heterogeneous computing, not a universal speed guarantee.
- Direct evidence: Vendor launch and named adoption announcements, 2025-08-25. ([source](https://nvidianews.nvidia.com/news/nvidia-blackwell-powered-jetson-thor-now-available-accelerating-the-age-of-general-robotics)).
- Related: Robotics workloads include deadlines and sensor bandwidth; compare current local pipeline.
- Counterevidence/limit: Cloud-free operation still requires local models, compatible sensors and installed runtime; adopter names are not measured outcomes.
- Verdict: **verified**; confidence: High for stated design goal and date; low for specific deployments.
- Next: Compare actual needs, existing services and local deadline tests.

### jetson-thor-c02: Up to 7.5x AI compute and 3.5x energy efficiency vs AGX Orin.
- Why: FP4 Tensor Cores, larger memory and workload specialization.
- Interpretation: Advertised maxima compare differing precision and workloads; not all models run faster by these ratios.
- Direct evidence: Publisher headline, not matched family experiment. ([source](https://developer.nvidia.com/blog/introducing-nvidia-jetson-thor-the-ultimate-platform-for-physical-ai/)).
- Related: T5000 sparse FP4 2070 vs Orin advertised 275 TOPS; ratio 7.53 is not same-precision measured speed.
- Counterevidence/limit: Different arithmetic, sustained clocks, runtime and accuracy; no independent matched run recovered.
- Verdict: **mixed**; confidence: High headline attribution; low universal implication.
- Next: Benchmark same model/precision/accuracy, joules per successful task and full wall power.

### jetson-thor-c03: T5000 peak 2070 sparse FP4 TFLOPS; 128 GB; 273 GB/s.
- Why: Tensor Cores exploit low precision and eligible structured sparsity.
- Interpretation: Peak operations and bytes per second are different bottlenecks.
- Direct evidence: Vendor quick specifications; module datasheet DS-11945-001 v1.3 extracted text gives 1035 dense FP4, 517 dense FP8 at MAXN. ([source](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/)).
- Related: DGX Spark 273 GB/s; Apple M5 Max 460/614 GB/s.
- Counterevidence/limit: Peak sparse throughput cannot be used as dense inference throughput or speed at lower power.
- Verdict: **verified**; confidence: High for published peak specs; zero actual family performance proof.
- Next: Confirm exact module, power profile, supported kernels, achieved compute and bandwidth.

### jetson-thor-c04: T5000 has 14 ARM cores, 2560 CUDA cores and PVA v3.
- Why: Separate serial work, parallel processing and vision operations.
- Interpretation: A CUDA core is not a CPU core; the counts do not rank dissimilar accelerators.
- Direct evidence: Vendor module specifications and datasheet extraction; PVA support depends on software. ([source](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/)).
- Related: DGX Spark has 6144 CUDA cores and 20 CPU cores, but fewer advertised sparse FP4 operations.
- Counterevidence/limit: Core count alone does not predict performance; PVA coverage limited; DeepStream 9.1 explicitly lacks DLA on Thor.
- Verdict: **verified**; confidence: High for declared configuration; low for our algorithm speed.
- Next: Probe actual supported VPI/PVA operators and compare CPU/GPU/native path.

### jetson-thor-c05: MIG partitions GPU workloads for predictable execution.
- Why: Hardware slices reduce interference between workloads.
- Interpretation: Thor integrated GPU permits at most two simultaneous instances, compute plus graphics; memory remains CPU-shared.
- Direct evidence: NVIDIA profile table and Jetson setup instructions. ([source](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-mig-profiles.html)).
- Related: Isolation can reduce contention if legal profiles and workload fit.
- Counterevidence/limit: 0 GB dedicated VRAM is expected; full 3g profile cannot coexist; enabling changes display/service posture; no guaranteed p99 deadline.
- Verdict: **mixed**; confidence: High for documented restrictions; unknown actual QoS.
- Next: Trial only on approved unused Thor; compare p95/p99, shared RAM and media resource allocation; no production MIG changes.

### jetson-thor-c06: Dual media engines and PVA offload vision work.
- Why: Fixed-function codec pipelines avoid doing every pixel operation on CUDA.
- Interpretation: Decode/encode and inference are distinct; zero-copy is an implementation property.
- Direct evidence: Module datasheet extracted text lists two encode and two decode engines for T5000, one each on T4000. ([source](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/)).
- Related: Spark has one encode and one decode engine; Apple M5 Max has media engines too.
- Counterevidence/limit: Codec support and multi-stream capacity depend on profiles, data movement, driver and total load. JPEG decode restrictions exist in DeepStream on Thor.
- Verdict: **verified**; confidence: High for declared hardware; no measured multi-camera inference.
- Next: Compare approved hardware decode vs software, pixel format and accuracy, actual camera and scene pipeline.

### jetson-thor-c07: Sensor bridge and SIPL unify high-speed sensor access.
- Why: A shared transport and GPU-directed buffers may reduce copies and wiring friction.
- Interpretation: HSB uses sensor adapters/FPGA and Ethernet; SIPL is a camera integration framework.
- Direct evidence: Official HSB source documentation and SIPL guide. ([source](https://nvidia-holoscan.github.io/sensor-bridge/)).
- Related: Raw image traffic calculation shows why nearby preprocessing matters.
- Counterevidence/limit: SIPL requires matched drivers and tuning; Argus drivers incompatible; Ethernet alone does not imply RDMA, synchronization or end-to-end real time.
- Verdict: **mixed**; confidence: High for design; unknown supported hardware and timing.
- Next: Verify sensor model, carrier, drivers, timestamp sync, measured copies and packet loss; no live feed.

### jetson-thor-c08: TensorRT Edge-LLM runs agent models on Thor and DGX Spark.
- Why: Optimized inference engine, hardware kernels, compact weights, persistent cache.
- Interpretation: Potential adoption without buying Thor. C++ deployment core is not a promise of dependency-free whole serving stack.
- Direct evidence: v0.12.0 support docs and current platform matrix; release tag observed short 513dcd1, 2026-11-13. ([source](https://nvidia.github.io/TensorRT-Edge-LLM/0.12.0/overview.html)).
- Related: Repo main license Apache-2.0; NVIDIA proprietary runtime, model and wheel terms separate.
- Counterevidence/limit: Exact v0.12 tag license fetch failed; exact Spark image/ABI and our custom checkpoint format unverified; no install performed.
- Verdict: **verified**; confidence: High for official support statement; unknown local compatibility.
- Next: Review exact tag full commit, dependency licenses, trusted artifacts, SM121 support and installed Spark stack.

### jetson-thor-c09: Vendor reported 52.33 t/s, median TTFT 247.12 ms, 87.94% BFCL score and 6.4x faster workload.
- Why: NVFP4, FP8 cache, speculative decoding and reused context.
- Interpretation: Qwen3.6-27B single-device MAXN MLPerf Edge Agentic submission, September 16 2026.
- Direct evidence: NVIDIA reports 1007 turns, 24m36s vs llama.cpp 2h37m; MLCommons method and reference confirm workload context. ([source](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/)).
- Related: MLCommons v6.1 peer-reviewed suite and Q4_K_M reference, separate accuracy gate 86.23% baseline and 83.64% floor.
- Counterevidence/limit: Quantization/runtime/cache differ; BFCL gate is single-turn, not whole agent correctness; no isolated causality or browser TTFT or Spark result.
- Verdict: **mixed**; confidence: High reported specific result; low transferability.
- Next: Reproduce exact public suite and then owned tasks; log model/quant/cache and first useful browser text.

### jetson-thor-c10: Approximately 96% hot prompt tokens in vendor run.
- Why: Reuse matching prefix KV and recurrent state instead of processing history again.
- Interpretation: Huge potential for multi-turn agents, not all queries.
- Direct evidence: NVIDIA report; vLLM independent implementation documents exact-prefix reuse. ([source](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/)).
- Related: Existing ClusterTHAT context-cache proof separates occupied memory and actual hit.
- Counterevidence/limit: Changed earlier token invalidates later blocks; cache hit reduces prefill not decode, cold prompts differ; session/tenant isolation essential.
- Verdict: **mixed**; confidence: High stated specific benchmark; no local cache result.
- Next: Record per-turn exact token match, hit/miss and state hash; cold/warm paired tests.

### jetson-thor-c11: NVFP4 stores 4-bit elements with fine scaling.
- Why: Smaller weights/activations reduce memory movement while preserving some numeric range.
- Interpretation: E2M1 element times local FP8 factor and global FP32 factor; block scaling overhead remains.
- Direct evidence: NVIDIA Transformer Engine documentation. ([source](https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/nvfp4/nvfp4.html)).
- Related: Dense streaming calculation and quantization comparison.
- Counterevidence/limit: Scale overhead, unsupported kernels, outliers and quality loss mean actual weight size and accuracy vary; GGUF Q4 is not NVFP4.
- Verdict: **verified**; confidence: High for encoding scheme; unknown quality on our tasks.
- Next: Compare exact approved checkpoint, BFCL, retrieval grounding, structured output and original quant.

### jetson-thor-c12: Speculative decoding can accelerate accepted tokens.
- Why: Draft candidates are checked by the main model in a batch.
- Interpretation: Benefit depends on acceptance rate, draft cost, target kernels and model support.
- Direct evidence: Official release notes list DFlash, MTP, DSpark, EAGLE and JetSpec on specific checkpoints. ([source](https://github.com/NVIDIA/TensorRT-Edge-LLM/releases)).
- Related: NVIDIA benchmark uses tree-based MTP; not a guarantee for our Qwen quant.
- Counterevidence/limit: Low acceptance, memory overhead, unsupported model or slow verification can erase speedup; independently compare outputs.
- Verdict: **mixed**; confidence: High for feature availability; unknown task result.
- Next: Measure accepted tokens per verification, draft overhead, latency, quality with speculation off/on.

### jetson-thor-c13: Latest Edge-LLM v0.12.0 includes Qwen3.8-Flash-Next and newer speculation.
- Why: Expand model support and batching.
- Interpretation: Investigate v0.10.1, v0.11.0 and v0.12.0, not blind upgrades.
- Direct evidence: Published release history plus current supported-model page. ([source](https://github.com/NVIDIA/TensorRT-Edge-LLM/releases)).
- Related: Our active quant may not be convertible without changing the exact model identity.
- Counterevidence/limit: Known lower Thor prefill for some NVFP4/FP8 paths vs 0.10.1; Conv3D vision-tower quantization failure; server interface may be experimental.
- Verdict: **mixed**; confidence: High release attribution; unknown local fit.
- Next: Pin exact versions and compare cold/warm separately; no existing model/default changes.

### jetson-thor-c14: DeepStream and Isaac ROS provide perception building blocks.
- Why: GStreamer stages and ROS graph expose reusable sensor and perception pipelines.
- Interpretation: Candidate engine components, not a competing CameraTHAT owner.
- Direct evidence: DeepStream 9.2 says JetPack 7.2.1 compatible; Isaac ROS 5.1 Nov16 says JP 7.2.1 and DS9.1. ([source](https://docs.nvidia.com/deepstream/text/DS_Release_notes)).
- Related: DS 9.1 provides multiview 3D tracking, analytics and telemetry; current native Apple frame seam is Apple Vision-specific.
- Counterevidence/limit: JetPack 7.2.2 is listed latest but whole combination not independently qualified; CUDA unified buffer, DLA/JPEG and Spark plugin limitations recorded in DS9.1.
- Verdict: **mixed**; confidence: High documented features; unknown compatibility and correctness.
- Next: Create exact version matrix; isolate a read-only recorded-frame adapter and negative cases.

### jetson-thor-c15: Agent skills automate device diagnosis and memory optimization.
- Why: Measure resident memory and tune services or runtime settings; avoid unnecessary loads.
- Interpretation: Teach existing SAH and SkillTHAT from reusable methods, not install all skills.
- Direct evidence: Public Jetson device and BSP skill catalog; NVIDIA July 15 reports partner memory reductions up to 15GB. ([source](https://github.com/NVIDIA-AI-IOT/jetson-device-skills)).
- Related: Existing SAH health/benchmark authority and Pineal machine fit.
- Counterevidence/limit: Partner outcomes are vendor-reported; methods may change services, clocks, flashing or privileges. No broad installer or auto-adoption.
- Verdict: **mixed**; confidence: High available method; unknown effect on our machines.
- Next: Inspect exact individual skill source/licensing; prefer read-only snapshots; independently test memory before/after.

### jetson-thor-c16: T3000 and T2000 provide smaller cheaper Thor-class options.
- Why: Same architecture but reduced RAM and peak compute for mainstream devices.
- Interpretation: T3000 32GB, 865 FP4 TFLOPS, 273 GB/s; T2000 16GB, 400 FP4 TFLOPS; expected Q1 2027.
- Direct evidence: NVIDIA July 15 announcement and T3000 emulation direction. ([source](https://blogs.nvidia.com/blog/jetson-thor-robotics-edge-ai-agent/)).
- Related: Same T3000 bandwidth may make some memory-bound tasks similar if model fits.
- Counterevidence/limit: Price and supply not verified; 32GB may not fit model+cache+services; T2000 emulation later; claims of comparable inference are workload-dependent.
- Verdict: **mixed**; confidence: High announced intent; low unshipped performance and cost.
- Next: Recheck availability, exact SKU, BOM, emulation vs real device after release.

### jetson-thor-c17: World and vision-language-action models can reason about and act in physical space.
- Why: Combine visual/semantic state with candidate action or prediction.
- Interpretation: Cosmos 3 Edge 4B announced; Isaac ROS and GR00T are candidates for simulation and perception.
- Direct evidence: NVIDIA describes model and intended uses; ROS releases mention simulation/reference architectures. ([source](https://blogs.nvidia.com/blog/jetson-thor-robotics-edge-ai-agent/)).
- Related: CameraTHAT, Eye, Automata own existing perception and action boundaries.
- Counterevidence/limit: Predicted scene is not measured truth, model output is not safety-certified command; no unattended actuation or person identification.
- Verdict: **mixed**; confidence: High announced scope; unknown real reliability.
- Next: Offline held-out simulation, uncertainty/refusal, human approved action only, independent safety review.

### jetson-thor-c18: 130W T5000 envelope and configurable power support sustained edge workloads.
- Why: DVFS and thermal controls balance speed, heat and energy.
- Interpretation: 40–130W module range is not whole-system AC draw or thermal limit of all environments.
- Direct evidence: Vendor specs and Jetson power docs describe voltage and thermal throttling. ([source](https://docs.nvidia.com/jetson/archives/r39.2/DeveloperGuide/SD/PlatformPowerAndPerformance/JetsonThor.html)).
- Related: Spark 140W SoC TDP; wall draw not equivalent to module TDP.
- Counterevidence/limit: MAXN is not constant real throughput; cooling, ambient, peripherals, rails and workload affect power.
- Verdict: **mixed**; confidence: High specified envelope; no measured energy or cooling proof.
- Next: Record wall watt-hours, clocks, ambient and p95 over sustained test; stop on owner thermal/capacity limits.

### jetson-thor-c19: Thor is the best next hardware purchase for this ecosystem.
- Why: Separate vision from protected chat and add capacity.
- Interpretation: This is our hypothesis, not NVIDIA's claim.
- Direct evidence: Existing source register has planned/not acquired slot; no matching local capacity experiment yet. ([source](https://github.com/marvelousempire/yousirjuan/blob/7b1f77bf4686e6bda7c2e7c76250ea94c7915522/docs/setup/01-hardware.md)).
- Related: Apple M5 Max and DGX Spark already include media engines; Edge-LLM supports Spark; smaller devices may suffice.
- Counterevidence/limit: No current workload, cost-benefit, actual throughput, spare capacity or physical proof; purchase premature.
- Verdict: **unknown**; confidence: No justified procurement conclusion.
- Next: SAH issue 26: current fleet baseline, alternative sizing, real BOM and independent review before explicit purchase decision.

### jetson-thor-c20: JetPack 7.2.2 is the latest listed SDK and improves network/sensor support.
- Why: New kernel/user space features and camera support.
- Interpretation: Jetson Linux 39.2.2, CUDA 13.2.2, TensorRT 11.4.1 listed; AF_XDP and additional sensor support.
- Direct evidence: Current NVIDIA download page. ([source](https://developer.nvidia.com/embedded/jetpack/downloads)).
- Related: SIPL, DeepStream and Isaac support pages specify their own baselines.
- Counterevidence/limit: Package page recommends system upgrade; cannot infer every library interoperates or safely upgrade live machine.
- Verdict: **verified**; confidence: High for listed SDK, unknown joint deployment.
- Next: Pin exact image and compatibility; no package change in current study.

## Calculations
### Raw camera rate
N*W*H*fps*bytes_per_pixel*8; inputs: 4,1920,1080,30,4; result: **7.962624 Gbit/s** (bits/s). Type: modeled. Assumptions: BGRA packed 32-bit; no headers. Uncertainty: Stride, timestamps, protocol and copies add cost. Baseline: Single 1080p30 BGRA 1.990656 Gbit/s.

### Four 4K streams
N*W*H*fps*bpp*8; inputs: 4,3840,2160,30,4; result: **31.850496 Gbit/s** (bits/s). Type: modeled. Assumptions: BGRA packed. Uncertainty: Real link payload below advertised; 25GbE insufficient for raw four 4K streams. Baseline: Four 1080p30 BGRA 7.962624 Gbit/s.

### NV12 raw camera rate
N*W*H*fps*1.5*8; inputs: 4,1920,1080,30; result: **2.985984 Gbit/s** (bits/s). Type: modeled. Assumptions: 8-bit YUV420 12 bits/pixel. Uncertainty: Conversion overhead, chroma precision and stride excluded. Baseline: BGRA rate 7.962624 Gbit/s.

### Metadata-only transport
N*fps*message_bytes*8; inputs: 4 streams,30fps,1024-byte observation; result: **0.98304 Mbit/s; about 8100x smaller than raw BGRA** (bits/s). Type: hypothetical. Assumptions: Illustrative 1 KiB per frame, no thumbnails. Uncertainty: Actual events vary; retained raw evidence still needed; not measured. Baseline: 7.962624 Gbit/s raw.

### Single frame link time
W*H*bpp*8/link_bits_per_s; inputs: 1920*1080*4 bytes; 1/5/10/25GbE; result: **66.3552 / 13.27104 / 6.63552 / 2.654208 ms** (ms). Type: modeled. Assumptions: Ideal serialization only; no protocol, queue or decode. Uncertainty: Actual transport slower; pipelining changes end-to-end latency. Baseline: 33.33 ms per frame at 30 FPS.

### Frame deadline
1000/fps; inputs: 30,60; result: **33.333 and 16.667 ms** (ms). Type: modeled. Assumptions: One frame period; pipelining can have longer bounded total latency. Uncertainty: Need p95/p99 age and drops, not FPS alone. Baseline: 30 vs 60 FPS.

### Sparse vs dense peak
2070/1035; 2070/1000; inputs: T5000 advertised sparse/dense FP4 and Spark sparse FP4; result: **2.00 sparse/dense; 2.07 Thor/Spark advertised sparse** (ratio). Type: modeled. Assumptions: Datasheet MAXN; theoretical peaks. Uncertainty: Neither ratio predicts app speed. Baseline: Dense T5000 1035 TFLOPS.

### Memory bandwidth balance
peak_FLOPS/peak_B_per_s; inputs: 1035e12 dense FP4,273e9 bytes/s; result: **3791.2 ops/byte** (operations/byte). Type: modeled. Assumptions: Roofline balance point for ideal peaks. Uncertainty: Actual kernels, cache and shared bandwidth differ. Baseline: Sparse peak balance 7582.4 ops/byte.

### Model weight floor
P*b/8; inputs: 27e9 params,4/8/16 bits; result: **13.5 / 27 / 54 GB** (decimal GB). Type: modeled. Assumptions: All dense parameters stored once, no metadata. Uncertainty: Scales, mixed precision, embeddings, cache and OS increase total. Baseline: 27B FP16 54 GB.

### Dense serial decode weight-stream model
B/(P*b/8); inputs: 27B,4bit,273 and 614 GB/s; result: **20.22 Thor/Spark; 45.48 M5 Max 40-core** (tokens/s). Type: modeled. Assumptions: One full raw weight read per output token, perfect bandwidth; not strict general upper bound. Uncertainty: Speculation, batching, cache, MoE and memory overhead invalidate simple model. Baseline: FP16 equivalent 5.06 and 11.37 tokens/s.

### Illustrative transformer KV storage
2*layers*kv_heads*head_dim*bytes*context; inputs: 32 layers,8 KV heads,128 dims,FP16,131072 tokens; result: **16 GiB; FP8 example 8 GiB** (GiB). Type: hypothetical. Assumptions: Generic attention model, NOT Qwen3.8 architecture; 1 sequence. Uncertainty: Hybrid/recurrent/attention layouts, scale overhead and cache paging differ. Baseline: At 32768 context 4 GiB FP16.

### Vendor workload ratio
157*60/(24*60+36); inputs: 157 min reference,24 min 36 sec optimized; result: **6.382x** (ratio). Type: modeled. Assumptions: Published rounded durations; different software and quantization. Uncertainty: No isolated attribution to hardware or individual optimization. Baseline: Same Thor reference workload.

### Average turn time
elapsed_seconds/1007; inputs: 9420 and 1476 seconds; result: **9.354 vs 1.466 seconds per recorded turn** (seconds/turn). Type: modeled. Assumptions: Average over complete workload, not TTFT. Uncertainty: Turn length varies; no actual browser measurement. Baseline: MLPerf vendor report.

### Illustrative hot cache remaining prefill
prompt*(1-hit_rate); inputs: 10000 tokens,96%; result: **400 uncached, 9600 reused** (tokens). Type: hypothetical. Assumptions: Assume exact valid shared prefix, simple arithmetic. Uncertainty: 96% observed in one vendor workload only; cold prompt 10000. Baseline: No cache 10000.

### Network vs memory bandwidth
GBps*8/link_Gbps; inputs: 273 GB/s vs 5/10/25 Gbit/s; result: **436.8x / 218.4x / 87.36x** (ratio). Type: modeled. Assumptions: Peak decimal link, no overhead. Uncertainty: RDMA may lower copies not erase link bottleneck; no pooled VRAM. Baseline: Local memory 273 GB/s.

### Module energy illustration
W/1000*24*365; inputs: 40W,130W continuous; result: **350.4 / 1138.8** (kWh/year). Type: hypothetical. Assumptions: Constant module draw, not wall measurement. Uncertainty: Idle/duty cycle, cooling, PSU loss unknown. Baseline: Electricity cost = measured wall kWh times actual rate.

### Purchase break-even labor illustration
price/hourly_net_value; inputs: 5499 USD,50 USD per net saved hour; result: **109.98 hours** (hours). Type: hypothetical. Assumptions: Example value only, kit price before tax/BOM/energy; no claimed savings. Uncertainty: Actual benefit, opportunity cost, ongoing labor unknown. Baseline: Existing hardware no incremental purchase.

### Latency budget
capture+decode+preprocess+infer+transfer+queue+render; inputs: 8+5+4+20+3+6+4; result: **50 ms; exceeds one 30fps frame period** (ms). Type: hypothetical. Assumptions: Illustrative serial times, not observed; overlap can preserve throughput. Uncertainty: P95 sums not exact joint p95; collect actual trace. Baseline: 33.333 ms period.

## Alternative and ownership comparison
| Candidate | What to prove | Constraint |
| --- | --- | --- |
| Current M5 Max | Existing Vision/Core ML/MLX, media engine, true concurrent app latency | Apple 128GB SKU has 614 GB/s; live owner identity needed, no CUDA equivalence |
| Current Spark | Existing CUDA plus isolated Edge-LLM version/model trial | 273GB/s, 128GB documented; protect current chat, no automatic migrations |
| Both existing machines | Separate work and send bounded observations, not giant raw frame/weight transfers | Actual transport and end-to-end time need measurement |
| Orin Nano Super / AGX Orin | $399/$3499 MSRP option if smaller workload suffices | Older precision/support; matched task, memory budget and quality |
| T4000 | $2999 volume module, 64GB; candidate BOM plus carrier/cooling | Not a complete kit price; one video encode/decode engine |
| T5000 dev kit | $5499 MSRP; high-capacity sensory placement only if gap proven | No actual device, no purchase approval |
| T3000/T2000 | 32/16GB future modules; compare actual availability | Q1 2027 vendor plan; no price or physical result established |

Sources: https://support.apple.com/en-us/126319, https://docs.nvidia.com/dgx/dgx-spark/hardware.html, https://developer.nvidia.com/embedded/faq, https://blogs.nvidia.com/blog/jetson-thor-robotics-edge-ai-agent/. Actual current hardware configuration, power, rights and service budget remain owner-probed unknowns. No cost/ROI claim.
## Value triage (TableTHAT candidate only)
Equal weights, 0–5, not a performance ranking. Need/urgency: 4 (explicit recurring responsiveness issue, current size unknown); expected productivity: unknown; repeatability: 4 (conversation and camera workflows); reuse: 5 (existing owners); continuity: 4 (local-first goal, actual availability unknown); privacy: 4 (local candidate, unverified); effort/maintenance: unknown; demand evidence: unknown (no external customer or time-saved measurement); license/hardware fit: 3 (Spark support declared, exact build rights unverified); reversibility: 4 (separate trial design, owner gates outstanding). No aggregate score with unknowns and no authority to procure. Candidate ranking: first reuse/compare; then size missing capacity; then request procurement separately if justified.
## Sources and stopping boundary
- launch: https://nvidianews.nvidia.com/news/nvidia-blackwell-powered-jetson-thor-now-available-accelerating-the-age-of-general-robotics
- tech: https://developer.nvidia.com/blog/introducing-nvidia-jetson-thor-the-ultimate-platform-for-physical-ai/
- specs: https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/
- faq: https://developer.nvidia.com/embedded/faq
- spark: https://docs.nvidia.com/dgx/dgx-spark/hardware.html
- mac: https://support.apple.com/en-us/126319
- jp: https://developer.nvidia.com/embedded/jetpack/downloads
- benchmarks: https://developer.nvidia.com/embedded/jetson-benchmarks
- agentic: https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/
- mlcommons: https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/
- mlmethod: https://mlcommons.org/2026/07/mlperf-inference-v61-edge-agentic/
- mlref: https://github.com/mlcommons/inference/blob/master/language/edge-agentic/README.md
- releases: https://github.com/NVIDIA/TensorRT-Edge-LLM/releases
- support: https://nvidia.github.io/TensorRT-Edge-LLM/0.12.0/overview.html
- supportMatrix: https://nvidia.github.io/TensorRT-Edge-LLM/user_guide/getting_started/support-matrix.html
- models: https://nvidia.github.io/TensorRT-Edge-LLM/0.12.0/user_guide/getting_started/supported-models.html
- limitations: https://nvidia.github.io/TensorRT-Edge-LLM/0.12.0/user_guide/getting_started/limitations.html
- license: https://github.com/NVIDIA/TensorRT-Edge-LLM/blob/main/LICENSE
- fp4: https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/nvfp4/nvfp4.html
- prefix: https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/
- mig: https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-mig-profiles.html
- migSetup: https://docs.nvidia.com/jetson/archives/r39.2.2/DeveloperGuide/SD/MiG.html
- sipl: https://docs.nvidia.com/jetson/archives/r39.2/DeveloperGuide/SD/CameraDevelopment/SIPLFramework/Introduction-to-SIPL.html
- camera: https://nvidia-holoscan.github.io/modules/camera/
- hsb: https://nvidia-holoscan.github.io/sensor-bridge/
- deepstream: https://docs.nvidia.com/deepstream/text/DS_Release_notes
- deepstream91: https://docs.nvidia.com/metropolis/deepstream/9.1/text/DS_Release_notes.html
- isaac: https://nvidia-isaac-ros.github.io/releases/index.html
- roadmap: https://blogs.nvidia.com/blog/jetson-thor-robotics-edge-ai-agent/
- skills: https://github.com/NVIDIA-AI-IOT/jetson-device-skills
- skillsCatalog: https://github.com/NVIDIA/skills
- power: https://docs.nvidia.com/jetson/archives/r39.2/DeveloperGuide/SD/PlatformPowerAndPerformance/JetsonThor.html
- hardware: https://github.com/marvelousempire/yousirjuan/blob/7b1f77bf4686e6bda7c2e7c76250ea94c7915522/docs/setup/01-hardware.md
- native: https://github.com/marvelousempire/camera-that/blob/a54432723b58982c31c939135bab98d0caf24e79/docs/NATIVE-FRAME-INPUT.md
- sah: https://github.com/marvelousempire/systems-activity-health-studio/issues/26
December 2 2026 ET / December 3 UTC; public web queries for launch, specs/datasheet, JetPack, MLPerf and independent benchmarks, Edge-LLM release/model support/known issues/license, sensor bridge/SIPL/MIG, Orin and smaller modules, DeepStream/Isaac, Mac/Spark specs, NVIDIA skills, FP4/cache. GitHub main and exact existing PR sources inspected. PDF text retrieved but image screenshots denied; tag-specific LICENSE failed; main license inspected. No private queries sent to public web.

Bounded current public and owner-mirror pass completed; material primary source, exact license/artifact, independent review, fleet, native House, compiled receiver, and economics gaps remain. Do not mark complete.

## Explicit open work
- G01 / ResearchTHAT: Native snapshot custody and exact primary evidence IDs/lines absent. Use existing engineering room allowlisted acquisition or permitted import, independent source readback; full exact datasheet image/screenshot retrieval failed despite text extraction; confirm exact hardware revision.
- G02 / TWO / Aces / Niece: Independent exact-revision adversarial review not received. Review each claim, vendor conflicts, all calculations and source limitations; sign actual private receipt against frozen digest.
- G03 / House of Cue Cards (within TWO): Actual POW and Three-Year-Old Test not observed. Use existing native House gate, close nine drafted cards on exact digest; no fabricated accepted card receipts.
- G04 / SAH / ClusterTHAT / CameraTHAT: No measured family CPU/GPU/accelerator, camera accuracy, chat response, thermal or energy baseline. Execute issue 26 using current owner reservations; retain protected models and use approved synthetic/recorded fixtures.
- G05 / Language Pie / ClusterTHAT: Exact Edge-LLM full release SHA, tagged license and dependency/model artifact rights not acquired; local Spark ABI unverified. Read tagged source and wheel hashes, support/precision, actual local driver, safe isolation; compare current native model and compatible exact checkpoint.
- G06 / ResearchTHAT / TWO: No independent matched hardware performance study retrieved. Acquire reproducible benchmark logs and independently reproduce on actual approved hardware; vendor/MLCommons submissions are not family measurements.
- G07 / Oh Negative / MakeWAY / ACT V5: Existing declaration review not a complete compiled five-file cartridge, ACT inheritance or native receiver. Compile exact owner source and byte compare; actual CDRM registration, Particular Frequency allocation and existing Door reopen remain held.
- G08 / ProposeTHAT / GitTHAT: Canonical Gitea and current local clean checkout not accessible in this session; governing Library PR 220 unmerged. Reconcile clean canonical work, run exact current depth/council/work/review and inventory gates with native receipts; no force push or duplicate parent.
- G09 / TableTHAT / Yousir Juan: Physical possession, exact carrier/sensors, landed BOM, demand and purchase authorization absent. Benchmark current fleet; get quotes and verified compatibility only if gap warrants purchase. No purchase or actuation.
- G10 / SkillTHAT: NVIDIA skills source provenance and rights review not completed. Pin individual skill sources and compare existing SAH methods; no global agent install, flashing, package or service modification.
## Council
All nine provisional Presidential Q Cards appear in the shared depth draft. They remain proposals, not House accepted cards. ResearchTHAT native evidence custody, TWO independent audit, House POW and native receiving have not happened in this chat. No new research parent, no duplicate evidence authority, no private data sent to public web. Use existing ResearchTHAT engineering and source owners, current ProposeTHAT and AI Skills Library council/trigger candidate, MakeWAY CDRM/Oh Negative first, ACT V5 supported, and Five Star Delivery closure. No new scheduler, owner, route or physical action.
