# Home Assistant — ProposeTHAT intake | 2026-12-01

**Decision: HOLD for controlled local trial; strong adoption candidate, not adopted.**
Founder request: “ProposeTHAT Home Assistant”. No permission to install, pair real devices, change the network, enable cameras or operate a device is inferred.

Home Assistant is proposed as the replaceable physical-device integration engine, not a second Automata, Hello, Pineal, ClusterTHAT, CameraTHAT or identity system. Upstream stable release observed: 2026.11.3 (2026-11-23; short commit 92da9f1); Apache-2.0 Core. Exact image digest, dependency licenses, actual host and runtime are unverified.

## Reading order
1. [Source and alternatives](01-source-and-alternatives.md)
2. [Owner mapping and device matrix](02-owners-and-devices.md)
3. [Controlled trial and five-star acceptance](03-trial-and-acceptance.md)
4. [Machine-readable recommendations](recommendations.json)
5. [Isolated source candidate](trial/compose.yaml) and [minimal virtual-device configuration](trial/configuration.yaml)

This is a staged intake outside experiments/ to preserve the generated living inventory. Promote only by creating a proper experiment folder and validated 13-section record, applying existing templates, reviewing all child recommendations and running the canonical `make inventory`, `make check`, `make test` and `make acceptance` on a clean receiving branch. No hand-edited generated index. Do not claim physical receiving from a source check. Canonical method: ../../docs/RESEARCH-AND-PROVING-ENGINE-V2.md. Existing GitHub/Gitea reconciliation remains owner-governed.
