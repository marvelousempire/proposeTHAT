# Research review

- Date: 2026-11-25 (America/New_York). Verification written 7:08 AM ET; packaged for proposeTHAT after the 7:41 AM ET owner ask "finish the proposal and open it".
- Source: boss/clusterthat main `1e503d1` (PR 111 merge `ace5107`, PR 112 merge `618fa91`, PR 114 merge `1e503d1`); `docs/sahs/PINEAL-SAHS-PROPOSAL.md`; `handbook/sahs-ane-hybrid-sensing.md`; receipts listed in section A; FiveMac and Spark read-only captures in `raw/` (this folder); parked ClusterThat branch `hold/organism-contract-stub-t69u` `a1baca4` (probe failures only). Upstream links: https://github.com/QwenLM/FlashQLA and https://github.com/Plaaasma/FlashQLA-Blackwell. Apple Core ML compute-unit docs for the ANE path.
- Why Guide: Record what is already measured on FiveMac and the Spark, who owns each sampler, what is still dangling, and the hardware limits, with an honest label on every claim, so a later implementation slice has a package to work from.
- Declaration of intent: Research and ProposeTHAT package only. Implementation coding HOLD (t638u). This filing does not commit Pineal or ClusterThat code, does not start macmon as a service, does not restart 19300, 9386/19504, 19410 or 56581, and does not touch DGX vLLM on 8003.
- Existing stackTHAT matches: ClusterThat SAHS router and pulse schema (CLI, not deployed); macmon 0.12.1 already installed under `~/.clusterthat/power-rails-20261124/` (probe, not a service); pineal-live Rust server on 19300 with a CTP-09 ledger only; pineal-kernel retrieval slices; cluster-that-pineal wiki pulse-line pages with no runtime.
- Super Rick / Scrappy-Doo / Queen Yeah Right / Ace Roundup: pending (no quality review requested this filing)
- Decision: HOLD
- Actual install/test: not performed in this filing. Today's work was read-only verification (thermal, one macmon sample, Spark `torch.cuda.get_device_properties`). Earlier measurements are cited from merged ClusterThat receipts.

Labels used below:

- **Measured-on-your-machine** (M-here): measured on FiveMac or the Spark, with command or receipt, date, path and commit.
- **Measured-upstream** (M-up): vendor, paper or other repo, with a link. Not reproduced here unless also marked M-here.
- **Estimated** (Est): extrapolated from a measured point, with the basis named.
- **GAP**: unverified, missing, or failed.

ASKED; Avery asked FiveMac to gather Pineal and hardware facts for the ProposeTHAT package, with an honest label on every claim, then finish the proposal and open it. OUTPUT; this experiment folder holds the four deliverables, today's raw captures, and six proposed next slices awaiting owner go; BEFORE; the facts were spread over three merged ClusterThat PRs, one parked branch and a diagnostics folder, ProposeTHAT documents 02, 04, 05 and 09 did not exist, and the Spark 99 KB figure was only a number in the ask; NOW; the Spark limit is measured twice today at 101,376 bytes (exactly 99 KiB), FiveMac thermal and power were read again without sudo, and this folder is the package because the numbered docs were not found; EVIDENCE; `raw/SHA256SUMS` in this folder, boss/clusterthat main `1e503d1`, PR 112 merge `618fa91`, PR 111 merge `ace5107`, parked branch `hold/organism-contract-stub-t69u` `a1baca4`.

## Doc numbering: GAP

Searched Gitea `averygoodman/proposeTHAT` (main `424f1cc`, and branches `clusterthat/unsloth-investigations-20261123` and `gaps/mirror-closeout-20261123`), ClusterThat's `docs/propose-that/`, `~/Developer/*propose*` worktrees, `~/Developer/_diagnostics`, and the box workspace. No file numbered 02, 04, 05 or 09 exists, and no "revised plan" package was found. The convention in use is one folder per experiment: `README.md`, `review.md`, `manifest.json`, `recommendations.json`, `Makefile`. This folder is therefore the package, grouped by the four t638u deliverables.

## A. Existing measurements and receipts

| # | Fact | Label | Source (path, commit, date) |
|---|---|---|---|
| A1 | CLPC "Energy Counters" (CPU, GPU, ANE, DRAM, DCS, Package, nJ) readable live without sudo via IOReport | Measured-on-your-machine | FiveMac, macmon 0.12.1 + `referee_clpc.py`, 8:39–8:42 PM ET, Tuesday, November 24, 2026; `receipts/fivemac-power-rails-20261124/RUN-20261124.md` in boss/clusterthat, commit `908422d`, merged `618fa91` (PR 112) |
| A2 | IOReport "Energy Model" group frozen on macOS 27.2.1 (0 of 178 samples moved; only `GPU Energy` live) | Measured-on-your-machine (the freeze). The cause "missing entitlement" is Measured-upstream (macmon 0.12.1 source) | same receipt |
| A3 | Rails mean W: ANE load ANE 1.546 / package 37.245; GPU load GPU 62.393 / package 98.408; idle package 16.376 (busy box) | Measured-on-your-machine | same receipt; `integrations/sahs-router/data/fivemac-power-rails-20261124.json` |
| A4 | Two readers agree within 0.16 W per rail mean (1.13 W package under GPU load) | Measured-on-your-machine | same receipt, `summary.json` |
| A5 | ANE cool-down ≤ 0.6 s; GPU back in idle band at 29.9 s | Measured-on-your-machine | same receipt |
| A6 | Work per watt: ANE own rail 0.714 TFLOP/s/W vs GPU 0.219 (about 3.3×); package-extra 0.053 vs 0.166 (GPU wins) | Measured-on-your-machine, this one workload | same receipt |
| A7 | ANE dispatch floor: median 0.221 ms (1024×4096 fp16 FFN, batch 1, includes Python + Core ML) | Measured-on-your-machine (upper bound) | `receipts/sahs-ane-hybrid-20261124/` in boss/clusterthat, commit `589d6de`, merged `ace5107` (PR 111), 5:51–6:05 PM ET, Tuesday, November 24, 2026 |
| A8 | Batching: 0.2209 ms/item at batch 1 vs 0.0151 at batch 64 (14.6×) | Measured-on-your-machine | same |
| A9 | ANE weight stream about 146 GB/s (4096×16384 fp16, batch 1) | Measured-on-your-machine | same |
| A10 | Resident state: gated-delta update d=1024 fp16 in Core ML `MLState` 0.273 ms vs passed in and out 0.847 ms (3.1×); d=1536 stateful 0.443 ms | Measured-on-your-machine | same, `probe/gdn_state.jsonl`, `probe/gdn.jsonl` |
| A11 | CPU_ONLY and small-d stateful runs errored ("model was not loaded or compiled with the Core ML Framework") | Measured-on-your-machine (failure) | same |
| A12 | Break-even batch for ANE on package watts about 1,252 | Estimated (extrapolated past measured cap 64; per-call host-cost model unproven) | `receipts/sahs-power-routing-20261124/RUN-20261124.md`, commit `69848fb`, merged `1e503d1` (PR 114) |
| A13 | Host cost is fixed energy per call (13.07 mJ) rather than busy-wait | GAP (one point cannot tell them apart; experiment B1–B5 in `docs/sahs/NEXT-MICRO-SLICE-POWER.md` not run) | PR 114 |
| A14 | SRAM cliff 2 MB / M5 Max 4.7 MB; 64 banks × 16-byte granule; ridge about 141 FLOP/B | GAP (claimed; not observable; the schema forbids a `measured` label on SRAM or bank fields) | handbook `sahs-ane-hybrid-sensing.md` section 2 |
| A15 | 7:04:28 AM ET, Wednesday, November 25, 2026: chip 38.21 W, CPU 26.86, GPU 1.09, ANE 0.00, RAM 3.12, DCS 2.83, system 57.76; CPU 77.0 °C, GPU 64.5 °C; memory pressure level 0 | Measured-on-your-machine | `raw/fivemac-macmon-sample.txt` (this folder) |
| A16 | Today's IOReport PMP0 bandwidth probe: all rates -8.886e18 (invalid); AMC probe: AssertionError | Measured-on-your-machine (FAILED probes; numbers unusable) | parked branch `hold/organism-contract-stub-t69u` `a1baca4`, `receipts/organism-proposethat-20261125/raw/pmp-live.json`, `amc-live.json` |
| A17 | Pineal retrieval kernel slices (BM25, fusion, dense) Rust == C, p50 0.326 ms dense f32 | Measured-on-your-machine | pineal-kernel `8d7f0a0`, `86e35d9`, `8ffd0fb`, Sunday, November 23, 2026 |

## B. Sampler ownership and unfinished connections

| Reader / counter | Owner | Wired? | Label |
|---|---|---|---|
| macmon 0.12.1 at `~/.clusterthat/power-rails-20261124/macmon-root/bin/macmon` (CLPC + SMC PSTR + SMC temps) | ClusterThat probe (t66u). Long-running Pineal use is FiveMac's call, not yet made | **Dangling**: no macmon process running at 7:04 AM ET, Wednesday, November 25, 2026; nothing samples on a schedule | Measured-on-your-machine (`pgrep`) |
| `referee_clpc.py`, `probe-rs/ioreport-rails` (Rust, no crates) | ClusterThat, `receipts/fivemac-power-rails-20261124/probe/` | Probe only, not a service | Measured-on-your-machine |
| `pineal.pulse.sahs/v1` schema with `ane_mw`, `package_mw`, `thermal_state`, `gdn_state`, `power_measured` | ClusterThat `integrations/sahs-router/schema/` (main `1e503d1`) | **Dangling**: no emitter exists in `cluster-that-pineal`, `pineal-live`, `pineal-kernel` or `pineal-memory`. The proposal's ask that FiveMac name the owner repo and path is still open | Measured-on-your-machine (search) |
| `sahs-router` (decide + fixed `GatedDeltaState`) | ClusterThat, main | Pure CLI; **not deployed** in the live ClusterThat app on 9047; no live caller | Measured-on-your-machine (handbook status line) |
| Pineal pulse lines / measure-decide-route-record | `cluster-that-pineal` wiki `Auxiliary-Pulse-Lines.md` (`5bbd6b7`) | **No running code** (status: DOCUMENTED) | Measured-on-your-machine |
| pineal-live Rust server (pid 40832, port 19300) | FiveMac, pineal-live `3000acd` | Has CTP-09 dedup ledger `/v1/ledger` only; no measure step, no power or thermal fields | Measured-on-your-machine (search of `src`) |
| `organism-contract` stub crate (pulse, route, Neumann, ATT_BLOCK) | ClusterThat t69u | **Parked** on `hold/organism-contract-stub-t69u` `a1baca4` (7:00 AM ET, Wednesday, November 25, 2026), marked do not merge | Measured-on-your-machine |
| CTP-01 per-device build matrix (M5 Max / Spark variants) | FiveMac | **Pending approval**: patches in `~/Developer/_pending-pineal-approval/ctp-01/` and branch `fivemac/ctp-01-build-matrix-20261123` `c8a7340`; Spark has no cargo or rustc | Measured-on-your-machine |
| `ProcessInfo.thermalState` | Apple public API | Read by hand today; not wired into any pulse | Measured-on-your-machine |

## C. Hardware limitations

| Item | Finding | Label |
|---|---|---|
| ANE from Rust | No direct ANE kernel API. The only path is Core ML (`MLComputeUnits` `.cpuAndNeuralEngine`; `MLComputePlan` reports the per-op device). All SAHS ANE runs used Python coremltools 9.0; no Rust Core ML binding exists on FiveMac. Placement must be a decision plus a Core ML hint | Measured-upstream (Apple Core ML docs); Measured-on-your-machine for MLComputePlan placement (PR 111 `probe/plan*.jsonl`) |
| ANE energy visibility | The CLPC `ANE` counter rises and falls with ANE work; "exclave hides ANE energy" is not supported | Measured-on-your-machine (PR 112) |
| Thermal without sudo | `NSProcessInfo.thermalState` = 0 (nominal) at 7:05:26 AM ET, Wednesday, November 25, 2026; `pmset -g therm` recorded no warnings; SMC CPU and GPU temps via macmon. `powermetrics` refuses: "must be invoked as the superuser" | Measured-on-your-machine (`raw/fivemac-thermal-nosudo.txt`) |
| CLPC itself (the controller's decisions, P-states, budgets) | Not readable; only its energy counters are | Measured-on-your-machine (only counters found); controller internals are GAP |
| Free ANE SRAM, bank use | No public reading | GAP (proxy only, `estimated_proxy`) |
| GB10 per-block shared memory opt-in | **101,376 bytes = 99 KiB exactly**, matching the owner's 99 KB. Default per block 49,152; per SM 102,400; 48 SMs; L2 24 MiB; compute 12.1; driver 580.178.04; CUDA 13.0 (nvcc V13.0.88) | Measured-on-your-machine: Spark `torch.cuda.get_device_properties` (`sharedMemPerBlockOptin`), 7:03:59 and 7:05:27 AM ET today (`raw/spark-gb10-smem-20261125.txt`); ClusterThat got the same number at 6:51 AM ET |
| FlashQLA on GB10 | Upstream QwenLM/FlashQLA v0.1.2 adds SM120/121 forward only, 32-token chunks (no backward). The fork Plaaasma/FlashQLA-Blackwell says it shrank the shared-memory footprint to fit 99 KiB, and claims 2.76× versus FLA Triton at B=1, T=32768, Hk=Hv=64 on GB10 | Measured-upstream (https://github.com/QwenLM/FlashQLA, https://github.com/Plaaasma/FlashQLA-Blackwell); speedup not reproduced here |
| FlashQLA installed on Spark? | Host Python: `flash_qla`, `tilelang`, `fla`, `vllm` all absent. Inside vLLM containers: not checked (8003 off-limits) | Measured-on-your-machine (host, ClusterThat 6:51 AM ET); containers GAP |
| Rust on Spark | No cargo or rustc on Spark | Measured-on-your-machine (7:05 AM ET today) |
| GDN_FAST label | No code, doc or upstream source found under that name | GAP |
| Language Pie "Rust-tip dispatcher" | Only `philosophy-language-pie` `resolver` (`dispatch()` is role planning, `execution_performed: false`) and the Rust machinery contract docs; no tip dispatcher | GAP |

## D. What is not verified

Busy-wait versus per-call host cost (A13); the SRAM cliffs (A14); any ANE versus GPU speedup for GDN or attention on FiveMac; FlashQLA on our Spark; IOReport bandwidth (A16 failed); thermal behaviour of the ANE under long load (only 25 s runs).

## Proposed next slices

All six are **PROPOSED** and wait for owner go. None is implemented in this filing. Details and acceptance lines are in `recommendations.json`.

1. Name the Pineal repo and path that owns the pulse sender (or decline the schema).
2. Decide whether Pineal may adopt the existing macmon 0.12.1 as a long-running reader.
3. Add a measure step to Pineal measure-decide-route-record, once a sender owner and reader are chosen.
4. ANE placement as a Core ML compute-unit hint, with thermal fallback already described by SAHS; do not invent a GDN_FAST kernel.
5. On GB10, treat 101,376 bytes as the measured shared-memory cap and take a chunked path when a chunk would exceed it; the FlashQLA-Blackwell path is GAP on the host.
6. Keep fixed-size Gated DeltaNet residency and the stride-pad rule in SAHS; a later slice may add a stride-math unit test without treating the 64-bank layout as measured.

## Local notes, not part of this PR's git history

- Diagnostics copy on FiveMac: `~/Developer/_diagnostics/proposethat-pineal-hw-20261125/` (verification markdown sha256 `e921f1b09bc4f1c759f0cdc4c3cbd3b8d5c31d30c34da2648ace34e012bb2bc1` at 7:06 AM ET).
- Empty unpushed ClusterThat worktree from before the coding hold, left untouched: `~/Developer/clusterthat-wt-sahs-gdn-20261125` on `feat/sahs-gdn-residency-strides-20261125` at main `1e503d1`, no commits.
