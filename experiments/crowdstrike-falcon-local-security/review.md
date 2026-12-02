# CrowdStrike Falcon versus local-first open-source alternatives

Date: 2026-11-20. **Research only.**

## Need
Find strong, security-engineered, privately self-hostable alternatives to proprietary CrowdStrike Falcon without new compulsory vendor control planes or cloud upload of private endpoint data.

## Verified documentation, with limits
- CrowdStrike Falcon: https://www.crowdstrike.com/en-us/platform/ — proprietary platform, cloud-connected management; feature scope depends on paid modules.
- Wazuh: https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-macos.html — macOS Apple Silicon agent listed; root privileges required for documented install; check current package and manager compatibility. Local management: https://documentation.wazuh.com/current/installation-guide/index.html
- Velociraptor: https://docs.velociraptor.app/docs/overview/support/ — Linux is the officially supported production server platform; https://docs.velociraptor.app/downloads/ states AGPL license and signed builds.
- osquery: https://github.com/osquery/osquery — operating-system query/inventory instrument, not a full EDR prevention product.
- Falco: https://falco.org/docs/getting-started/ — Linux/container runtime detection, not a Mac EDR substitute.
- Suricata: https://suricata.io/ — inspect traffic only where permitted and visible.
- Fleet: https://fleetdm.com/docs/get-started/faq — self-hostable open-core candidate; feature and license boundaries must be checked.
- Security Onion: https://docs.securityonion.net/en/3/main/license/ — includes non-OSI licensed components; not wholly open source.

No independent elite engineering endorsement, security audit, compatibility of the operator's actual OS builds, host install or measured performance is currently verified. Do not claim full Falcon parity.

## Preliminary architecture
Local isolated Linux server → Wazuh local manager and encrypted authenticated endpoint agent communications → normalized evidence inside existing MonitorTHAT / DiagnoseTHAT / Systems Activity Health Studio → ACT V5 visualization. Velociraptor may be a separately permissioned investigator; osquery supplies inventory; Falco for Linux-only runtime; Suricata for observably permitted traffic. Automata must gate any containment or response. Not yet deployed or integrated.

## Operational and privacy gates
Use read-only inventory on FiveMac. Protect existing Hermes/Qwen services on DGX, production NAS and Macs. No root agent installer, firewall modification, credential export, cloud callback or service restart during research. Before pilot prove pinned signed packages, license and maintenance, exact OS architecture, network capture, authentication/access control, backups, retention, restore and clean uninstallation. Prefer a disposable isolated Linux host with synthetic test events. A verified receiver, not a code merge, authorizes rollout.

## Unverified comparisons
- Falcon prevention, offline protection and cross-platform feature coverage: UNKNOWN parity.
- Wazuh/Velociraptor/osquery/Falco/Suricata overall operational cost and resource budget: UNKNOWN.
- Independent audit, professional peer endorsement and ongoing vulnerability response for exact chosen releases: UNKNOWN.
- Local air-gap acceptance and dashboards running on operator infrastructure: NOT TESTED.

## Final decision
**Propose open-source research and a bounded sandbox pilot; hold commercial enrollment and all protected machine installs.**
