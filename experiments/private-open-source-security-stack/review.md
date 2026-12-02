# Private, Self-Hosted, Open-Source Security Stack — source study

## Operator decision (2026-11-20)
The operator selected **Wazuh, Velociraptor, osquery, Falco and Suricata instead of CrowdStrike** as the subject of proposeTHAT. CrowdStrike remains an optional external comparator only; it is NOT a deployment candidate or a substitute for local open-source research.

## Individual source and licensing verification required
| Project | Role | Primary source | Provisional license / caution |
|---|---|---|---|
| Wazuh | Local SIEM / endpoint monitoring, alerts | https://github.com/wazuh/wazuh | GPLv2 in core; verify all packaged components and exact version |
| Velociraptor | Forensics and bounded endpoint investigation | https://github.com/Velocidex/velociraptor | AGPLv3; independent privilege / artifact-control review |
| osquery | Endpoint state/inventory queries | https://github.com/osquery/osquery | Apache-2.0; *not* full protection or incident-response system |
| Falco | Linux runtime detections for servers/containers | https://github.com/falcosecurity/falco | Apache-2.0; not a Mac endpoint EDR replacement |
| Suricata | Network intrusion monitoring at authorized capture points | https://github.com/OISF/suricata | GPLv2; network visibility and traffic rights required |

**Qualification:** Distinguish open-source core code from downstream packages, telemetry services, licensed dashboards and hosted offerings. Verify live versions, signatures, security advisories, supported platforms and actual terms before installation. No currently pinned release, professional security audit or live device acceptance is claimed. Avoid unsupported assertions that a project is approved by elite engineers.

## Proposed staged architecture
1. Wazuh, isolated Linux manager and synthetic security events: prove local receive and storage.
2. Velociraptor on a separate bounded account and disposable endpoint: prove scoped evidence collection and isolation from production.
3. osquery for inventory only if existing tools do not already provide equivalent information.
4. Falco for Linux kernel/container event visibility if actual workload requires it.
5. Suricata on an authorized isolated network tap / test segment if network observability is useful.
6. Bring proven events into **Systems Activity Health Studio** and then **ACT V5**; never build a competing console. **Automata** protects remediation, **Nephew** performs FUNCTION, **Niece** verifies RESULT.

## Hardware and custody
FiveMac, DGX Spark and NAS remain protected production assets; no agent installation or service restart authorized. NetworkTHAT and ClusterTHAT must read live current status before proposing a disposable separate Linux test host. All private security event data remain locally stored. No vendor upload, remote hosted AI or automatic SaaS fallback; approved offline updates are separately audited.

## Acceptance
Check every component source, exact OS/CPU, release provenance and independent engineer evidence. In a disposable lab use synthetic events, measure alert delay and false positives, RAM/CPU/disk, data flow and no-unapproved-WAN-egress, and validate backup/restore and clean uninstall. Independent Niece acceptance is required before claiming a running result.

**State:** source research candidate; NOT INSTALLED, NOT TESTED, NOT ACCEPTED.
