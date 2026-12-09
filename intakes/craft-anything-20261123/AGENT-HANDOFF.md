# Craft Anything — approved intake and FiveMac sandbox handoff
Date: 2026-11-23
Decision: APPROVED FOR CONTROLLED LOCAL INTAKE by operator; not approved for unrestricted host execution.

Upstream: https://github.com/storytold/craft-anything
Owner: proposeTHAT (research and receipts)
Teaching owner: ai-skills-library / SkillTHAT
Runtime owners: Automata and selected sandbox provider; Starter Box is a disposable build workflow, NOT proof of process isolation.
Consumer candidates: makeWAY, ACT V5 Grand Canvas, SliceTHAT/StubTHAT, BenchmarkTHAT, DiagnoseTHAT.
Machine: FiveMac, verify current live inventory before allocating any resources.

## Mandatory automatic behavior after operator approves a proposal
1. Immediately inspect real existing repos and canonical Gitea first. Reuse existing experiment, capability, sandbox owner, and install infrastructure. No new duplicate project.
2. Open and populate an executable handoff PR in proposeTHAT and a teaching PR in ai-skills-library, with links and owner responsibilities. A written PR is not itself an agent dispatch.
3. Verify upstream identity, license, exact immutable git commit/tag, checksums for release binaries, host compatibility, permissions and provenance. Do NOT execute unknown downloaded code during discovery.
4. Verify an actual OS-level containment method is present and works; prefer an existing owned sandbox provider, otherwise implement/test one in its proper owner repo. Craft Anything clean-room mode is NOT an OS sandbox. Starter Box `make spin` only creates directories and does NOT isolate programs.
5. Sandbox requirements: disposable filesystem; separate unprivileged identity or VM/container with verified boundaries; no access to private home, SSH keys, Git credentials, NAS volumes or host sockets; deny network by default, allow only strictly needed pinned upstream download through a controlled staging step; no privileged Docker socket; limited CPU/RAM/disk/time; explicit exit cleanup and receipts; keep owner repo intact. For macOS, do not claim Docker/Podman/Linux image alone proves macOS GUI or Apple APIs compatibility. If no suitable provider exists, HOLD execution while creating one, never fake isolation.
6. Acquire approved pinned upstream source into quarantine within the established boundary; check dependencies and licenses. Do not commit vendor source as our own, and do not auto-install global binaries, auto-add MCP entries or let a third-party setup overwrite existing `--all-tools` configuration.
7. Test source/CLI first with read-only tools, then separately permissioned agent operation using a benign owned test application. Run a practical end-to-end study, build, compare, and refine, capturing artifacts and screenshots in private test storage.
8. Benchmark Rust, Go, Python, Node.js and Bash independently on representative integration workloads, measure tool-call overhead, then pick the strongest specialist(s) without replacing upstream Rust for ideological reasons. Benchmark on FiveMac, optionally DGX Spark only after explicit placement.
9. Deliver source and acceptance receipt, PR URLs, failure/rollback steps, exact machine state (source / sandbox provisioned / downloaded / installed / running / verified). Deliver a simple local command after the real installation is accepted. Keep Gitea authority; GitHub mirrors only where authorized. Never overwrite a dirty checkout.
10. Paid In Full tracks unfinished gates. Agent dispatch via Automata only after its existing authorization and worker-binding rules; creating a GitHub PR does not prove the workers were notified or ran.

## Immediate FiveMac agent work order
- Locate existing sandbox service, `starterbox`, `woocomm-sandbox`, Automata, stackTHAT, and current makeWAY/ACT V5 boundaries.
- Produce a real containment smoke test: from inside the guest, accessing a secret fixture at an unmounted host path MUST fail, contacting an unapproved network address MUST fail, and resource/stop/cleanup test MUST pass. Never put an actual secret in the fixture.
- If sandbox absent or ineffective, implement the minimum secure owned provider and test it before upstream execution.
- Pin the commit of `storytold/craft-anything`, inspect `README.md`, `LICENSE*`, installer/CLI and agent setup documentation. Do not assume Claude Code is available or that Hermes/Codex integrations already work.
- Run `craft-anything-cli doctor` and `craft-anything-cli setup --dry-run` ONLY inside the approved test boundary after source/binary validation. Do not run setup writes without an agent config diff and owner approval.
- Prefer existing local models/agent clients and validate compatibility honestly; developer documentation prioritizes Claude Code, so log any unproven Hermes/Codex pathway.
- Prove first with our own small UI, no private or third-party game assets.
- Feed acceptance into proposeTHAT inventory via generator, not hand-edited indexes. Publish reusable skill through AI Skills Library owner.
- Produce a live FiveMac receipt, negative findings, rollback proof and linked PR/commit references.

## Distinctions
APPROVED means operator authorized the controlled trial. This document does not mean the software was downloaded, installed, isolated, integrated, or accepted. Do not mark complete without independent FiveMac readback.


## December 9 — resume this original approved order

This is the same November 23 operator-approved controlled intake, not a new research parent. [December 5 continuation #36](https://github.com/marvelousempire/proposeTHAT/pull/36) supplied 16 CA requirement IDs and a dated 311-core-tool / 17-toolset inventory. The ten exact source blobs are retained in [continuations/20261205](continuations/20261205/README.md). That snapshot's original HOLD statements and old terminology remain historical; the source receipt pins upstream bb3209f684b1c46c7bb03a7786a9bef06c02738a. It proves documentation identity, not dependency safety, containment, execution, or tool qualification. Do not create a third intake or silently overwrite original evidence.

Apply the current [Bell Ring recognition](../../AGENT.md), Engine Welding, CABPODS and [Workflow Manifesto TTAR return](https://github.com/marvelousempire/philosophy-workflow-manifesto/blob/4d6b741f8bf49af5096bd76cff54f6a2838fffb1/handbook/TTAR-FORM-MACHINE-RECONCILIATION-20261208.md). Resolve the actual current OS containment owner, permissions, approved benign fixture, pinned upstream source and dependency closure before any execution. Clean-room is not OS isolation; no arbitrary target, protected data, host secret, or unapproved network access.

Retain all CA01–CA16 in the existing order and receive mandatory R-DEMO (repeatable demonstration of the exact delivered result, independently observed, no extra charge) through the actual CDRM owner. Reuse the existing 13-section research generator, not a hand-edited index. Independent sandbox functionality can be accepted separately from installation on FiveMac or production; do not reduce the original wider order. The [current Five Star v2 closure](https://github.com/marvelousempire/philosophy-five-star-hospitality-service-pack/blob/d58404c2c86aa37244b2aa673738147ff099086d/handbook/sandbox-delivery-inspection.md) requires repair, clean reconstruction, full retest, independent demo and zero known open in-scope defects for hardened completion. Continue feasible independent authorized work when one prerequisite is held. No actual runtime, canonical reconciliation, installed agent or new cartridge is claimed.

Existing work first: recover current parent, accepted scope, owner source, unique open/closed PR content and exact receipts; update the original undertaking with an append-only return point. Do not count copied source, a plan, or a branch as an executed operation.

## December 9 — visual realization is a shared product obligation

Founder directs the beautiful design, 3D and creative capabilities considered in Craft Anything/ArtCraft to inform every applicable human-facing product, not merely this pilot. Follow the proposed [Five Star visual-realization supplement #57](https://github.com/marvelousempire/philosophy-five-star-hospitality-service-pack/pull/57), existing Standard Visual Stack, canonical Super Rick and Design Anatomy. Keep all sixteen CA requirements and the three original pilots. Compare the existing [seven-tool ArtCraft research](../../experiments/artcraft-adobe-suite/README.md) and 3DTHAT/ComputeTHAT owners before choosing an adapter. Treat inspection, geometry, native canvas, image/vector layers, camera, timeline/keyframe editing, color, compositing, document publishing and export as distinct candidate capabilities. Route only approved, licensed, isolated, independently exercised capabilities to existing app owners; no claim that all donor tools are installed. For each applicable receiving surface record visual scope, reference, functional control, settings, owner, actual rendered result, fallback, performance and independent visual acceptance in the existing order. The [Form Machine PR #90](https://github.com/marvelousempire/philosophy-workflow-manifesto/pull/90) is a first bounded implementation, not the completion of this Craft Anything order. Do not introduce another intake or universal GPU dependency.
