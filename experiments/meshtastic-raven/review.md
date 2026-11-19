# Meshtastic and Raven — two-way research, 2026-11-19

## Existing source
Raven source `marvelousempire/raven-fcs:docs/USA-SOUTHEAST-HARDWARE-PILOT.md` already recommends a five-node Heltec V3 HF pilot and explicitly identifies Meshtastic as hardware/transport audition, with transmit gate disabled. `README.md` reports Raven's actual Web/Matrix/native communications progress and a simulated five-node mesh, but explicitly says physical mesh is not commissioned. Nephew's Flipper Zero hardware guide also mentions separate compatible Meshtastic radios, not stock CC1101.

## Upstream sources
- https://meshtastic.org/docs/getting-started/ — real LoRa, off-grid.
- https://meshtastic.org/docs/hardware/devices/ — verified supported boards/SX126x recommendations.
- https://meshtastic.org/docs/overview/encryption/ — encrypted payloads and limitations; no forward secrecy; visible headers; firmware/version variation.
- https://meshtastic.org/docs/software/apple/user/mqtt/ — optional internet bridge, encryption pitfalls.
- https://github.com/meshtastic/python — Python client/CLI/API.

## Two-sided uniqueness
Meshtastic adds working upstream radio firmware, multi-hop transport, node client support, community ecosystem and MQTT bridging possibilities. Raven adds family identity, mailbox semantics, security custody, signed receipts, test-credit/Board contracts, preserved ACT V5 Stage and approved owner operations. A live Meshtastic device is not proof Raven's private family message was received/read, and Raven's simulated radio is not proof of over-the-air radio transmission.

## Hardware and cluster allocation
Proposed field radios are independent ESP32/LoRa devices; they are not compute nodes for ClusterTHAT model sharding. FiveMac can be a candidate USB/BLE gateway after hardware and permissions are verified. DGX Spark can help process permitted offline diagnostics/queued results, but should not become an unapproved gateway, radio transmitter or public MQTT broker. DXP/NAS stores encrypted receipts through existing owner; no bandwidth guarantee from the 10GbE network for low-bitrate LoRa.

## Security and legal
Existing regional pilot identifies U.S. 902–928 MHz Part 15 and requires exact FCC ID, grant, antenna/radio parameter receipts. Hardware legality and operation are not established by a generic US915 menu option. Use authorized owned equipment only. Never turn on RF transmission or public MQTT until existing Raven radio owner qualification is completed. Do not call the channel encryption 'Signal-equivalent'; avoid location broadcast unless explicitly wanted and reviewed.

## Decision and honest status
**REUSE RAVEN'S EXISTING HARDWARE PILOT; AUDITION MESHTASTIC AS ONE TRANSPORT ADAPTER.** Existing simulated five-node mesh is source-described; real boards purchased/installed/flashed/transmitting and Raven-to-radio-to-Raven verified messaging remain unproved. Next: owner API compatibility study and an offline synthetic queue-envelope test.
