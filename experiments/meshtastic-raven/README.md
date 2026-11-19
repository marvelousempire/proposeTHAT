# Meshtastic → Raven, existing-owner integration study

Upstream firmware: https://github.com/meshtastic/firmware
Python client/API: https://github.com/meshtastic/python
Official docs: https://meshtastic.org/docs/

**Raven already planned this.** Inspect `marvelousempire/raven-fcs:docs/USA-SOUTHEAST-HARDWARE-PILOT.md` and `docs/DECENTRALIZED-PUBLISHING-AND-MESH-HANDBOOK.md` first. Raven retains product identity, object state, message custody, receipt semantics, encryption design and ACT V5 presence. Meshtastic is a candidate **low-bandwidth physical mesh transport only**, not a replacement messaging identity or secure Matrix/Signal-style envelope.

## Unique value versus what Raven already offers
- Real off-grid short-message exchange over LoRa radios without a cellular/internet service.
- Multi-hop relay through field devices, with practical power/sleep behavior and limited-range/airtime tradeoffs.
- Supported serial/Bluetooth client APIs and optional MQTT gateway integration.
- Raven already has a simulated five-node mesh and an explicitly documented **five Heltec WiFi LoRa 32 V3 HF board** pilot with role IDs and a fail-closed RF/transmit gate. We must adopt that existing design, not add a second radio plan.

## What Meshtastic does not do for us
It cannot directly carry full voice calls, video, large files or ordinary broadband IP messaging at Raven's current quality. It does not become a WireGuard tunnel on the radio chip. Meshtastic's encryption is not equivalent to Signal; packet headers are visible and lack forward secrecy. Private channel keys, direct-message identity, captured node revocation, safe gateway operation and encrypted MQTT handling require threat modeling. Public MQTT bridge is optional and must NOT be switched on for private Raven data by default.

## Actual equipment preflight
Raven's existing November 11 candidate is five identical Heltec V3 HF SX1262 units (915 MHz US region) with a separate Mac/Linux USB gateway. Current board ownership, FCC ID, antennas, radio parameters, battery, physical placement and gateway machine were not verified by this review. Flipper's internal CC1101 is not a LoRa radio; its optional SX1262 expansion is not evidence of a real Meshtastic node.

## Safe test progression
1. Reuse Raven's exact board role IDs and existing regulatory requirements.
2. Compare Meshtastic protocol/message size, delivery and fragmentation with Raven's envelope and durability semantics **offline** using synthetic packets.
3. Validate using the existing Raven five-node simulator and independent receipt checks; this is not radio transmission.
4. Only after physical authorization/receipts, audition actual hardware in the approved region. Keep `transmit_gate.enabled=false` until every owner regulatory condition passes.
5. Measure actual outdoor range, loss, battery, mesh route, duplicates, congestion, expiration, security revocation, recovery and gateway identity.
6. Only after approved real owner output, mount Raven's radio status as a separate contextual instrument in the existing ACT V5 stage; do not fabricate radio connectivity.

```sh
make check
make test
make status
make go
make stop
```

`make check/test` validate **only** source records and safeguards. No user devices scanned, contacted, flashed, paired or transmitted by these commands.
