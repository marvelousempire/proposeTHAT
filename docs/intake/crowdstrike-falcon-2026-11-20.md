# proposeTHAT intake — CrowdStrike Falcon security architecture

**Captured:** 2026-11-20
**Source type:** Commercial security platform / architectural comparison, NOT an open-source project
**Product:** CrowdStrike Falcon
**Upstream:** https://www.crowdstrike.com/en-us/platform/endpoint-security/falcon-for-macos/
**Source revision:** Official site checked 2026-11-20; exact software build unverified
**License:** Proprietary; subscription, deployment permissions and commercial terms unverified
**Stage:** RESEARCH INTAKE ONLY — not an admitted/validated proposeTHAT experiment; no installation or device enrollment authorized

## Original request and intent
Operator requested: “proposeTHAT CrowdStrike”.
Interpretation: research Falcon and its transferable security practices against the existing THAT ecosystem, before any purchasing or installation. Avoid replacing existing product owners or breaching local-first and vendor-telemetry boundaries.

## Function and independent result
**Function (Nephew One):** inventory existing protective capability and evaluate CrowdStrike’s endpoint detection, response, device inventory, threat intelligence, and deployment discipline against our owners.

**Result (Niece One):** independently demonstrate with a disposable, authorized, isolated test endpoint that a representative suspicious event is captured, attributed, routed to the existing health interface, and handled without unauthorized actions or unexpected sensitive-data egress. Acceptance cannot be asserted until the actual evidence exists.

## Ownership and interactions
- proposeTHAT: one parent study, distinct child recommendation records, source citations and evidence stages
- AI Skills Library / SkillTHAT: canonical research method
- ResearchTHAT: source and version corroboration
- stackTHAT / MakeTHAT: existing implementation and dependencies inventory
- Systems Activity Health Studio: security findings and health reporting surface
- MonitorTHAT: alerts, event history and sensor health
- DiagnoseTHAT: causes and evidence trails
- NetworkTHAT: connections, security zones and traffic boundaries
- ClusterTHAT: actual attached machine and service roster
- BenchmarkTHAT: overhead, false positives and recovery benchmarks
- ACT V5 Grand Canvas: visualization only when underlying integrations are proven
- Automata: protects containment/remediation actions
- Nephew One FUNCTION / Niece One independent RESULT; Paid In Full tracks unfinished acceptance
- FiveMac, DGX Spark and NAS are protected production-like assets, not first installation targets

## Numbered child recommendations (proposed, not implemented)
| ID | Title / Function | Measurable result | Candidate owner | Priority | Next safe test |
| --- | --- | --- | --- | --- | --- |
| crowdstrike-falcon-r01 | Endpoint behavior alerts | Known benign test event recorded with correct host/time | MonitorTHAT | P0 | Compare existing local detection with isolated test |
| crowdstrike-falcon-r02 | Authenticated endpoint inventory | Actual devices match known attached roster | ClusterTHAT / NetworkTHAT | P0 | Reconcile host IDs against verified inventory |
| crowdstrike-falcon-r03 | Investigation timeline | Reconstruct event and evidence provenance | DiagnoseTHAT | P0 | Replay authorized synthetic incident |
| crowdstrike-falcon-r04 | Protected response | No isolation/remediation without approval; rollback works | Automata | P0 | Simulate authorization and restore |
| crowdstrike-falcon-r05 | Threat-intelligence research | Identify permitted, dated and source-verified intelligence | ResearchTHAT | P1 | Compare legal/API access and offline utility |
| crowdstrike-falcon-r06 | Cross-app security canvas | Proven detections visible with source and status | Systems Activity Health Studio / ACT V5 | P1 | Wire mocked event, then real readback |
| crowdstrike-falcon-r07 | Security performance baseline | Measure CPU, memory, disk, latency and false positives | BenchmarkTHAT | P1 | Controlled before/after test on disposable host |
| crowdstrike-falcon-r08 | Cloud privacy boundary | No unauthorized transfer of private logs or identities | NetworkTHAT | P0 | Document exact outgoing destinations and consent |
| crowdstrike-falcon-r09 | Staged update and recovery | Canary, rollback and preserved offline recovery path | MonitorTHAT / Paid In Full | P0 | Run failure-injection rehearsal in sandbox |
| crowdstrike-falcon-r10 | Optional vendor pilot | Licensing, supported OS, permissions, approvals and removal tested | TableTHAT / approved security owner | HOLD | Obtain terms then separately authorize pilot |

All demand, ROI, performance, commercial benefit, license expense and security outcomes remain unknown until independently measured.

## Verified public-source observations
1. CrowdStrike documents macOS endpoint protection, telemetry, response and remote containment: https://www.crowdstrike.com/en-us/platform/endpoint-security/falcon-for-macos/
2. Official platform FAQs list supported operating systems and version requirements; these may change: https://www.crowdstrike.com/en-us/products/faq/
3. Falcon sensor has cloud communication requirements; Dell's documented egress paths include HTTPS/443: https://www.dell.com/support/kbdoc/en-us/000177899/crowdstrike-falcon-sensor-system-requirements
4. CrowdStrike's July 19, 2024 Windows sensor update incident and root-cause analysis illustrates update/recovery risks; this particular event did not affect macOS/Linux: https://www.crowdstrike.com/en-us/blog/falcon-content-update-preliminary-post-incident-report/ and https://www.crowdstrike.com/wp-content/uploads/2024/08/Executive-Summary_Root-Cause-Analysis_Channel-File-291.pdf

## Safety and delivery gates
- Do not install Falcon on FiveMac, DGX Spark, NAS, or any existing Mac from this intake.
- Do not export secret tokens, machine logs, source code, user data or telemetry to a vendor.
- Proprietary Falcon sensor cannot be copied or relabeled as an open-source capability.
- A commercial Falcon pilot requires separate informed approval, terms/privacy review, exact OS/sensor support and an isolated rollback test.
- Prefer inspecting existing locally owned defensive controls before acquiring redundant tooling.
- Canonical Gitea takes precedence where configured; never overwrite dirty or divergent local work.
- No install, test, license purchase, source inventory regeneration or running security integration is claimed by this memo.

## Admission follow-up
Inspect the real `experiments/` tree and `inventory/experiments.json` for duplicate sources; if admitted create the complete v2 13-section record, manifest, README, review, Makefile and recommendations JSON in the actual proposeTHAT experiment folder. Run `make inventory`, `make inventory-check`, `make test` on an authorized clean checkout and retain the resulting receipts. Only after independent macOS/Linux and privacy/rollback acceptance should candidate capabilities be marked adopted.


## Mandatory open-source private-hosted alternative analysis — 2026-11-20

**Canonical policy:** https://github.com/marvelousempire/ai-skills-library/blob/main/skills/research/proposethat-research-inventory/SKILL.md

| Candidate | Functional slice | Self-host/privacy classification | Primary source | Next proof |
| --- | --- | --- | --- | --- |
| Wazuh | SIEM, local endpoint collection, threat detection | Open-source core, self-hostable; verify exact edition/component licenses and event egress | https://documentation.wazuh.com/current/installation-guide/index.html | Check isolated manager, Mac sensor compatibility, rules, detection and no outbound private log transfer |
| Velociraptor | Endpoint forensic investigations and hunting | AGPL; self-host Linux server; workstation agents require separate qualification | https://docs.velociraptor.app/docs/overview/support/ | Test signed binaries, restricted artifact collection and local evidence handling |
| osquery + OSCTRL/Zentral | Endpoint state, inventory and queries | Open-source ingredients with distinct independent licenses; does not itself supply full prevention | https://github.com/osquery/osquery | Confirm approved manager edition, agent support, local queries and storage |
| Falco | Linux container/runtime detection | Open-source runtime alerts; not general macOS endpoint EDR | https://falco.org/docs/getting-started/ | Sandbox Linux events, privilege scope and false-positive rate |
| Suricata | Network intrusion detection | Open-source candidate; requires permitted observable traffic | https://suricata.io/ | Validate interface visibility and local alerts |
| Fleet | Endpoint management and osquery orchestration | **Open core**, self-hostable; paid premium features must be labeled separately | https://fleetdm.com/docs/get-started/faq | Feature-by-feature license and self-host capability audit |
| Security Onion | Network + host security observability | **Not wholly OSI open-source**; includes Elastic License 2.0 components | https://docs.securityonion.net/en/3/main/license/ | Audit terms and resource footprint before considering |

**Proposed first local combination**: Wazuh for centralized security findings, Velociraptor for investigations, osquery for machine inventory and Falco for supported Linux hosts, with optional Suricata for observable network segments. This is not a ready deployment, independent security endorsement or proof of CrowdStrike parity. Security Onion and Fleet must not be misclassified as fully open source.

**Evidence gates for an engineer-grade recommendation:** independent review/audit documents, signed maintained releases, actionable security advisories, reproducible offline tests, license review, minimal privilege, local event storage, WAN-disconnected tests, backup/restore and measured CPU/RAM/latency. Unknown external engineering endorsement stays UNKNOWN. Synthetic-only testing until authorized.

**Disposition:** PRIORITIZE LOCAL OPEN SOURCE RESEARCH; HOLD vendor deployment. Parent experiment admission, generated inventory and real FiveMac/DGX/NAS tests are not yet complete.
