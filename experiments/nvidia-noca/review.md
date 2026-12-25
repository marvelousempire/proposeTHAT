# NOCA source and pilot review — 2026-12-21

## Identity and evidence
- NVIDIA/NOCA: https://github.com/NVIDIA/NOCA, reviewed immutable commit `532a0fc983640b6540d47e6d6e0007792c27620c`, GitHub reports commit verified; root [Apache-2.0 LICENSE](https://github.com/NVIDIA/NOCA/blob/532a0fc983640b6540d47e6d6e0007792c27620c/LICENSE). Full dependency, image and release-signing review is still due.
- Upstream [controller source](https://github.com/NVIDIA/NOCA/tree/532a0fc983640b6540d47e6d6e0007792c27620c/controllers), [requirements](https://docs.nvidia.com/noca/docs/quickstart/requirements), [architecture](https://docs.nvidia.com/noca/docs/how-it-works), [standalone terminal guide](https://github.com/NVIDIA/NOCA/blob/532a0fc983640b6540d47e6d6e0007792c27620c/controllers/terminal_controller/README.md). Each independent controller can operate without the Go CLI, OpenShell, or model provider. Pilot used terminal app with in-process ASGI transport (no actual network listener). Persistent Bash operates with the target account's rights; never expose it to a live user desktop or model directly. Cancellation of an async task is not proof its children stop; a timeout does not justify replay of a mutation.
- [Paper](https://arxiv.org/abs/2612.29645): author-reported 44.4% full success on 108 OSWorld 2.1 tasks, 83% partial credit; no independent reproduction here. A controller result is not end-to-end task accuracy.
- Mac controller requires unlocked Aqua and explicitly received screen recording/accessibility rights. Linux desktop requires X11 and AT-SPI. Vendor documents Linux operator managed provisioning/linking limitations. DGX target/agent is not assumed supported merely because it is NVIDIA hardware.

## Existing owner / Bell Ring comparison
Mirror source observed before preparation: proposeTHAT `b92c3ba31e5eeeefe0c5b8594b23a608ad071df8`, existing `hermes-cua-driver` and current Brain, HermesTHAT, app-approval-engine, Automata, PlanetTHAT, SAH owner README. Oh Negative inspected `07c8dadc07b0d4893cd6e7c32801d234bc8069f3` (README, AGENTS, docs/12, docs/15, docs/25, feature catalog MW-01–18, receiving proof). These are mirror source observations, not installed readback. See receiving crosswalk. Preserve existing Brain/ClusterTHAT intelligence and Automata motor. Native Hermes CUA may already satisfy a given target; NOCA wins only on the same workload and proof.

- Independent controller API → existing computer-use/ACT cassette → bounded substitute adapter (compare direct Hermes implementation; discard if no improvement).
- Target-side effect isolation → existing Planet restricted guests and AAE → separate guest/agent and exact grant (test unauthorized path, wrong target and interrupted effect).
- Observed result → existing SAH/TWO/Ledger → actual output readback not self-certified success (compare independent artifact and reject unresolved effect).
- Planner and model roles → Brain/Pineal/ClusterTHAT → **use Lite/direct, not second default planner** (native planner only optional comparison).

## TableTHAT / evidence
Need: repeated real local installation, operation and result verification; user has repeatedly requested actual integrated app proof. Reuse, repeatability and reduced dependency are promising; no measured demand by external customers, costs saved, comparative benchmark, future reliability, maintenance burden or speed gain. All unknown pending comparison. Use identical fixture, target, model route, expected bytes and outcome definitions; compare wall time, success, retries, resource use, owner evidence, stop/recovery, no egress. For a new MicroSlice, SAH/Language Pie gates measure Rust/Go/Python/Node/Bash on actual applicable hardware; upstream language not rewritten arbitrarily.

## Nine cue questions (preparer answers, NOT independent House receipts)
1. What is it? A controller toolkit with separable model and target sessions.
2. Why? Turn a request into actually observed GUI/browser/terminal effects; reduce claimed-but-unproved work.
3. Who? Existing authorized operators, not a new autonomous privilege holder.
4. Where? Disposable guest first; FiveMac and DGX only after actual owner readback.
5. How? Original controller accessed by existing adapter, scope and approval boundary before each effect, independent result after.
6. What is unique? Standalone target APIs and evidence/recovery contracts; compare existing CUA rather than presume novelty.
7. What can fail? Broad target account rights, stale screen, prompt injection, shared shell state, lost async IDs, ambiguous effects, incompatible platforms/dependency lock.
8. How prove? Same fixture test, positive actual bytes, deny/timeout/recovery, comparative Language Pie on actual seats, Niece/TWO independent owner readback.
9. What decision? Bounded lab pilot authorized and terminal subset passed; broader work held until actual owner acceptance. Do not publish another authority or auto-enable services.

## Pilot receipt and contrary evidence
See `pilot/receipt.json`: 23 checks passed including initial containment and actual Bash/file/async results. Exact source subset; installed FastAPI/Pydantic/httpx/uvicorn versions recorded, full vendor requirements not installed or qualified. Test namespace has no network, no secret env, no host workspace, read-only runtime and source, dropped capabilities, per-process memory/CPU/file size limits, bounded tmpfs and deadline. Aggregate memory/process limits and full hostile-code sandbox are not certified; do not run unknown installers. The fixed terminal timeout and recovery passed, but vendor explicitly cautions about descendants and uncertain effects; no cancellation safety claim. No direct TLS handshake or desktop/browser session was observed. No model or actual approval/ACT receipt. Source-level research remains HOLD pending canonical Council and native acceptance.
