# 01 — Source, evidence and alternatives

Research date 2026-12-01. Upstream documentation inspected; no checkout, dependency audit, image pull, installation, test or production effect.

| Source | What the source establishes | Boundary |
|---|---|---|
| https://github.com/home-assistant/core/releases/tag/2026.11.3 | Stable release dated November 23, short commit 92da9f1 | Resolve full SHA and per-platform image digest before trial |
| https://github.com/home-assistant/core/blob/dev/LICENSE.md | Core Apache-2.0 | Audit separate components and hardware terms before redistribution |
| https://www.home-assistant.io/installation/ | HA OS recommended, Container available; Container lacks managed apps | Device-specific integration may require another service |
| https://www.home-assistant.io/installation/macos/ | macOS HA OS VM path; minimum 2 GB/2 vCPU | Measure actual capacity and network; no installed claim |
| https://developers.home-assistant.io/docs/api/rest/ | Authenticated request/read interface | Apply least privilege; do not give models raw credentials |
| https://developers.home-assistant.io/docs/api/websocket/ | Live event/state interface | Reconcile on reconnect, unknown is not false |
| https://www.home-assistant.io/voice_control/ | Assist supports local voice | Never infer existing Hello integration |
| https://www.home-assistant.io/integrations/ollama/ | Local AI conversation candidate | Existing MLX/vLLM/Hermes routes require explicit adapter evidence; no second model host by default |
| https://www.home-assistant.io/integrations/matter/ | Local Matter controller; managed app recommended on HA OS | Thread/radio setup requires proof |
| https://www.home-assistant.io/integrations/zha/ | Zigbee coordinator integration | Verify radio and device model |

Alternatives: keep Apple Home alone for simple supported devices; direct protocol/ESPHome integration for isolated inventions; MQTT as a lightweight message bus; Home Assistant as consolidated integration and state engine. Do not conflate protocol and orchestrator. Compare on exactly the same sensor event, device capability, offline test, recovery, effort and data egress. Do not replace working controls until independent result acceptance.

Proposed placement: FiveMac source/VM teaching and isolated container development; Raspberry Pi 4/5 with HA OS as preferred always-on controller candidate after availability, power, storage and network are confirmed. NAS candidate only after current runtime and isolation proof, with encrypted private backups proposed separately. DGX Spark only for independently admitted optional local vision/AI workloads, not essential control. OneMac/TwoMac/BigMac may be clients or recovery candidates after fresh inventory. No cluster redundancy claimed; one authoritative controller for physical effects. No GPU needed for basic Home Assistant.
