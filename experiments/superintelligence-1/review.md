# Evidence and decision — 2026-12-30

## Identity and causal mechanism
- Release: https://github.com/CyberTofue/Superintelligence-1/releases/tag/v1.1.0 ; code commit e8c750f82772d83c976fa4d88b95bd21b8cf50e1; initial v1.0.0 December 25, v1.1.0 December 26. Apache-2.0 source/weights.
- Official model repository https://huggingface.co/plasmova/Superintelligence-1-GGUF revision 4d083ae48965e014b7b140615ef62cb32f1201ad; SHA256 and bytes verified for all three files against HF LFS metadata. 72.9M parameters, 2048 context, custom superintelligence architecture. The repository's latest training config may use block attention residuals; v1.1.0 published weights predate that change.
- Runtime https://github.com/CyberTofue/llama.cpp/tree/05b0251a47c0bfb660ed71246c789eb80cdaadfa ; isolated native C++ CPU build, no inference provider or standard-runtime compatibility inferred. Verified GGUF v3 metadata. Uses 20-layer slim transformer, 20B-token training claim and distinct effort budgets. Training and dataset rights are separate.
- Publisher reports GSM8K 18.95% single/23.58% vote-eight, MATH-500 4%, ARC-Challenge 27.3%, SciQ 79.4%. Not independent replication; training mix includes related benchmark families, so unknown leakage/comparability. No proof of frontier general intelligence. Publisher specifically notes lack of strict JSON/schema agent and exact arithmetic guarantees; upstream issue #2 also asks for improved instruction/action formatting.
- Independent contextual review: https://ai.info/news/superintelligence-1-v1-1-gsm8k-reasoning-claims . No independently verified equivalent benchmark reproduced here.

## Our real result
The model assets were fetched as public data and checked against published hashes. The source was pinned; upstream CMake project executed only inside a Linux user and network namespace plus private filesystem, no network route, capabilities zero, no home/workspace/host credentials, read-only source/assets, writable build, process time/file/virtual-memory limits. No privileged or host-global installs. CMake 3.31.6 and GCC 14.2.0. A first attempted llama-cli target failed because this revision requires server mode for it. Corrected to upstream llama-simple-chat target and linked bounded edge-runner against its static library. No service opened.

Strict exact final answer matching, case insensitive and trimmed; raw model answers are not treated as structured requests. One turn with pinned GGUF chat template, greedy sampling, CPU four threads, effort none max 64 or medium max 512, same 11 synthetic inputs in each configuration. Records: receipts/qualification.json and receipts/qualification-medium.json.
| Quant | None | Medium |
| -- | -- | -- |
| Q4 | 1/11 | 4/11 |
| Q8 | 1/11 | 3/11 |
| F16 | 1/11 | 3/11 |

13 exact results of 66. This is a task-specific result, not a ranking of model intelligence. Examples: request 7+9 returned 16; other math yielded incorrect answers; model repeatedly echoed instructions or emitted multiple labels. Q8/F16 improved on arithmetic with medium effort but still failed extraction and all intent cases. 65/66 returned visible output. Reserved-token input rejected (exit 2), missing artifact failed (exit 3), good prompt recovered. No claim of validated real-world classification, speed on any physical target, memory use, independent benchmark, energy or token savings.

## Bell Ring and ownership
- Existing Brain before-model/route.mjs (GitHub mirror 4e96c2347cef03f97307d74a280a51918b8d2e8d) already routes exact calculations and lexical work without model calls, preserves unresolved text and holds unsafe ambiguity. Do not replace it. Small candidate may be a bounded suggestion after local machinery; failed strict routing disconfirms adoption. The Brain fleet/registry.mjs already owns registered bounded instruments and explicit approval.
- Oh Negative mirror 39e5e6e83900f72b6e3314d2505fd8316eb32ecb: current AGENTS.md preserves five-file anatomy, native ACT rules, settings and no dropdowns. Its cinematic capability inventory is not relevant to model inference; preparation uses existing model/settings owners. A cassette showing measured candidate state is potentially useful, but only after existing ProposeTHAT/Oh Negative owner receives the experiment via actual canonical live catalog.
- HermesTHAT AGENTS.md: no credential or model-cache copying, no bypass of Automata, Forge-first. stackTHAT actual owner health is read-only, not installer. No new model fleet or agent authority.
- Pineal/Bootstrap language matrices and ClassifyTHAT may use only independently validated bounded suggestions. Ledger/CalculateTHAT owns arithmetic. Test fixed domain holdout against existing machinery before reconsideration. SAH owns latency and memory telemetry. ModelTHAT/Hermes own serving, ClusterTHAT placement; Approval Engine remains deterministic.

## Hardware and delivery
No live owner host probe. FiveMac CPU sandbox first; tiny files suggest other Macs, NAS and phone are candidates only after actual RAM/runtime/architecture/thermal proof. DGX Spark is not needed for a 72.9M single model but could study retraining only after exact source dependencies, dataset rights and useful holdout; do not displace current services. No cross-machine model sharding proposed; independent requests only if placement owners qualify. NAS is owner-controlled storage, not assumed compute. GGUF file size is not runtime resident memory.

## Council and gates
One parent, four separately numbered children. ResearchTHAT, TWO/House of Cue Cards and Niece independent native evidence joins are not verified. Actual Forge authority unavailable in this session; local mirror source candidate only; do not push GitHub mirror above Forge. Not installed in native Hermes, not integrated in Oh Negative, no ACT receiving, no production change. Current source packet must be applied via GitTalk on canonical clean checkout, official inventory regenerated and regression gate run, then HandbookTHAT and actual existing owners linked; maintain hold unless criteria change. No automatic fallback to cloud. Rollback: stop scoped process; delete only lab build and assets, never remove protected model fleet. No runtime authority from the record.

## Clean reconstruction
A second empty build directory, same pinned source and verified assets, rebuilt with LLAMA_OPENSSL=OFF. The independently repeated Q4 no-effort synthetic 7+9 request returned 16; stdout and performance receipt in receipts/retest.txt and receipts/retest-metrics.txt. This is a producer repeat, not independent Niece or physical owner acceptance.
