# Project N.O.M.A.D. — full source review, 2026-11-19

## Founder intent
Protect a household and trusted private network from internet dependence while keeping knowledge, education, maps and an optional local AI usable. Do not settle for a YouTube demo or expose our existing NAS. The adjacent proposeTHAT mandate is to discover practical needs and repeatable, high-value workflows rather than collect hype.

## Upstream sources and current fact status
- https://github.com/Crosstalk-Solutions/project-nomad — official GitHub project; management UI + Docker services, Apache-2.0 core. Exact release SHA **not yet pinned in this record**.
- https://www.projectnomad.us/install — official requirements explicitly target x86 Linux; virtual machines, ARM and macOS are **not officially supported**.
- https://github.com/Crosstalk-Solutions/project-nomad/blob/main/admin/docs/getting-started.md — Ubuntu 26.04 LTS recommended, 24.04 LTS and Debian 12 also supported; 4GB RAM/5GB app baseline absent local AI with much greater storage for downloaded content.
- https://github.com/Crosstalk-Solutions/project-nomad/blob/main/README.md — Kiwix, Kolibri, ProtoMaps, CyberChef, FlatNotes, local Ollama/OpenAI-compatible options; upstream states no integrated authentication. All content must be downloaded first.

These are upstream documentation claims checked November 19, 2026; not proof of a running installed server, of specific downloaded collections or measured performance.

## Unique value and alternatives
NOMAD coordinates several existing open-source offline applications behind one management surface. Individual Kiwix, Kolibri and ProtoMaps installs, and Internet-in-a-Box, remain alternatives for simpler or ARM deployments. Our value is joining verified offline content to existing authorized Studio skills, original manuals, receipts and local models, with an owner-governed catalog rather than a second universal engine.

## Security and deployment decision
- **Candidate A (prefer for first proof):** dedicated x86 Ubuntu 26.04 LTS Linux host, NOMAD's documented primary platform, Docker daemon used by NOMAD only. Private subnet/VLAN, firewalls, administrator authentication as an independently validated gate, no public port forward.
- **Candidate B (conditional HOLD):** Ubuntu x86 VM on UGREEN DXP6800 Pro. Strong isolation potential, but **NOMAD officially does not support VM installs**; must first prove NAS support, spare RAM/storage, nested container behavior, snapshot/restore and no access to host production Docker socket.
- **DGX Spark:** existing protected model service candidate as a separately qualified OpenAI-compatible endpoint; no change to Qwen/Hermes routing and no claim the adapter works.
- **NAS:** protected archival storage and backups only under approved mounts. Never publish credentials or point NOMAD Docker at the NAS's production socket.
- **Mac/iPad/iPhone:** ordinary private browser clients; auth, LAN DNS and offline behavior must be verified.

## Sources, truth and trust
Content licences belong to each archive/pack, not automatically to NOMAD. No full live internet copy, live traffic, promised emergency medical correctness or unlimited current web search. Require visible source age, download provenance, display of uncertainty and a verified backup/restoration policy.

## Demand discovery (all hypotheses)
Families, teachers, small businesses, field technicians and local community organizations may have recurring outage or privacy needs. No interviews, purchase intent, total addressable market or measured productivity numbers have been obtained. Use Table That to prioritize evidence and reversible pilots. The 14 children retain unique Function/Result, owner, risk and proof gates.

## Required acceptance
Pin release, license and image digests; qualify host, Docker privileges and admin controls; download and validate permitted content; run WAN-off/LAN-on tests from FiveMac; optional local-only AI quality test; independent backup restore; Niece readback; only then consider Studio/Automata receipt and acceptance.

**Source state: RESEARCH. Installed: NO. Running: NO. WAN tested: NO. Production changes: NONE in this packet.**
