# unkernel — ProposeTHAT research

Source: https://github.com/pithings/unkernel/tree/b5d17268ce93aabc30aa846c31b27b343575cd12

Reviewed December 4, 2026. License: GPL-2.0 kernel; MIT SDK; component review required.

Upstream compiles a Linux kernel to WebAssembly and emulates aarch64 user programs. Proposed value is a portable local Linux workspace or controlled fixture runner. This overlaps existing execution/sandbox owners; it does not replace their admission or prove a security boundary. The publisher's fast-boot and compatibility claims have not been independently reproduced here. Compare native/container execution for boot time, correctness, peak memory and retained-work behavior. Node/browser backend, worker/SMP, cross-origin isolation and storage quotas require separate proof. Host mounts, sockets, host callbacks and device bridges must be explicitly reviewed; start without private mounts, networking or devices. Guest memory can remain allocated until the kernel stops; stop() is not clean shutdown. Verify poweroff and persistence failure recovery. Component-specific licenses must be preserved. No ACT cassette or native integration has been built. Source identity inferred from operator spelling Unkernal; operator confirmed it is separate from NetOps.

Decision: HOLD product installation/adoption. Bounded isolated component tests are recorded below; independent app receiving and operational effectiveness remain unverified. No private data was used.

1. **Embedded Linux workspace:** Embed a disposable Linux environment in a called product workspace. Receiving owners: Automata / ACT V5 / MakeTHAT. Acceptance: a reproducible fixture, measured before/after benefit, refusal/recovery and independent owner readback.

2. **Reproducible fixture execution:** Run fixed Linux command fixtures with explicit timeout and exit status. Receiving owners: BenchmarkTHAT / Automata. Acceptance: a reproducible fixture, measured before/after benefit, refusal/recovery and independent owner readback.

3. **Retained guest work:** Evaluate disk persistence, snapshot recovery and clean shutdown. Receiving owners: ACT V5 / StackTHAT. Acceptance: a reproducible fixture, measured before/after benefit, refusal/recovery and independent owner readback.

Retain existing runtime owners and accepted work. Abandon experiment-owned artifacts for rollback; never stop shared services. No installed app or fleet qualification is claimed; host sandbox denial controls are bounded evidence, not a general security certification.

## December4 bounded execution

See [component proof](component-proof.json). Offline Node worker guest with no host mounts, network or device bridges; no app bridge. Component controls passed; actual product-owner adoption and real app receiving remain unverified.

Reusable lesson: Bind snapshots to their actual kernel fingerprint, restore a separate working state and verify the saved master remains unchanged. A guest is not automatically a host security boundary.

### Reproduce the component proof

The two checked-in `.mjs` programs expect the exact npm package unpacked as sibling `package/`. They were run with Node26.13.1 under an independently tested macOS OS sandbox, with nonlocal networking and unrelated file access denied. Archive integrity and its distinct npm revision are in component-proof.json. Do not treat these programs as an installer or run them outside the declared isolation. `smoke.mjs` boots256MiB; `snapshot-proof.mjs` uses128MiB and stores its own disposable snapshot beside the script. They do not receive an Oh Negative cassette or call a model.
