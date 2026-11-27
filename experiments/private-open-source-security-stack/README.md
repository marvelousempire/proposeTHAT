# proposeTHAT — Private Open-Source Security Stack

**Selected candidates:** [Wazuh](https://github.com/wazuh/wazuh) · [Velociraptor](https://github.com/Velocidex/velociraptor) · [osquery](https://github.com/osquery/osquery) · [Falco](https://github.com/falcosecurity/falco) · [Suricata](https://github.com/OISF/suricata).

**Intended Function:** build a private, local-first security center out of independently maintained open-source components, connected through existing MonitorTHAT, DiagnoseTHAT, NetworkTHAT and Systems Activity Health Studio ownership.
**Required Result:** real independent test of local evidence, detection, response approvals, privacy egress, recovery and performance.
**Status:** research only; no machine installation, independent expert endorsement or runtime acceptance.

## Research records
[Detailed review](review.md) · [10 child proposals](recommendations.json) · [13-section record](../../records/private-open-source-security-stack.v2.json) · [Previous commercial comparison](../crowdstrike-falcon-local-security/review.md)

Run `make test` for static local checks. `make go` refuses any installation. Regenerate parent and child indexes from the repository root; never manually present their existence as a tested live system.
