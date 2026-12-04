# netops-skill — ProposeTHAT research

Source: https://github.com/Con-Benksl/NetOps/tree/7f5a5d62d0f1900a72808064d1c535e7646d9061

Reviewed December 4, 2026. License: MIT.

Upstream supplies a root NetOps router and five workflows: start, scan, build, fix and manage, plus a Python standard-library CLI. Its principal value is diagnosis of the failing connection segment while preserving the agent's own path. This overlaps NetworkTHAT/YouSirJuan and MonitorTHAT; reuse evidence and control-channel concepts through those owners rather than introducing a second network authority. README requires Python 3.10–3.14 for CLI; optional skill installer requires Node 22.20+. No installer is needed for source review. README recommends v0.6.0, but this intake pins the inspected source commit, not a verified release artifact. The gate returns allow/warn, not an unconditional deny; a risk acknowledgment is not our execution authorization. Local DNS, routes, firewall, TUN and proxy changes remain outside this research request. First test synthetic redaction, attribution, target scope and same-path recovery fixtures in proven isolation; later bounded observations need explicit target scope. One scoped loopback scan has now completed; no SSH, scheduled monitor or network mutation was performed. Independent security and effectiveness evidence remains absent.

Decision: HOLD product installation/adoption. Bounded isolated component tests are recorded below; independent app receiving and operational effectiveness remain unverified. No private data was used.

1. **Segment diagnosis:** Attribute observed failures to client, local network, VPS ingress, proxy routing, exit or destination. Receiving owners: NetworkTHAT / YouSirJuan. Acceptance: a reproducible fixture, measured before/after benefit, refusal/recovery and independent owner readback.

2. **Control-channel protection:** Evaluate dependency detection and explicit recovery contracts before network changes. Receiving owners: NetworkTHAT / Automata. Acceptance: a reproducible fixture, measured before/after benefit, refusal/recovery and independent owner readback.

3. **Redacted diagnostic bundles:** Preserve vantage, time, confidence and limitations in private JSON evidence. Receiving owners: MonitorTHAT / StackTHAT. Acceptance: a reproducible fixture, measured before/after benefit, refusal/recovery and independent owner readback.

4. **Exact-plan change review:** Compare upstream planned-change receipts with existing owner authorization and rollback. Receiving owners: Automata / NetworkTHAT. Acceptance: a reproducible fixture, measured before/after benefit, refusal/recovery and independent owner readback.

Retain existing runtime owners and accepted work. Abandon experiment-owned artifacts for rollback; never stop shared services. No installed app or fleet qualification is claimed; host sandbox denial controls are bounded evidence, not a general security certification.

## December4 bounded execution

See [component proof](component-proof.json). 23 upstream control-channel tests and one declared local ClusterTHAT diagnostic; no repairs or network mutations. Component controls passed; actual product-owner adoption and real app receiving remain unverified.

Reusable lesson: Preserve the observed HTTP method. A HEAD404 with GET200 is not a network failure and does not authorize repair.
