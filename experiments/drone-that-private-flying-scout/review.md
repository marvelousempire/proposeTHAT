# Drone That — sourced concept review

**Date:** 2026-11-19. **Origin:** Imagine That merged PR #9 and Issue #10. This is a founder-conceived project, not a third-party product that has been independently installed.

## Pros
- Crazyflie open firmware and documented deck ecosystem offer a lower-risk first prototyping route than jailbreaking a closed vendor drone.
- Snapmaker 2.0's stock 3D printer/CNC/laser can fabricate supported noncritical fixtures and dock parts after a real calibration.
- Existing Macs, DGX and NAS may handle compute and storage off-board, subject to actual connectivity and permissions.

## Against / unresolved
- Indoor camera payload, guard clearance, range/positioning and actual docking compatibility are model-specific and not presently verified.
- Propellers, batteries, charger, emergency controls, performance, physical accessory inventory and repair state have not been observed.
- A Ring-like autonomous docking/patrol system is not a starter-kit feature; simulated flight does not prove physical flight.
- Current vendor pricing, stock, camera licensing, firmware revisions and parts safety require fresh review.

## Candidate comparison
1. Bitcraze Crazyflie 2.1+ / Brushless: first supervised indoor prototype; buy only one after compatibility and payload checks.
2. PX4 / ArduPilot plus Pixhawk: larger custom/outdoor platform for later investigation; not presumed suitable for living-room flight.
3. Proprietary Ring-style camera or jailbroken retail drone: cloud/firmware dependency risk; not baseline.

## Privacy / safety
Local radio and video with no required cloud account. No recording in private spaces without consent, no unsupervised patrol, no fabricated load-bearing propellers or improvised battery charging. Onboard stabilizer and manual stop remain independent from DGX/Nephew. Check applicable flight regulations for outdoor use.

## Acceptance truth
Imagine That **documentation PR #9 merged**; receiving issue #10 tracks physical proof. Nothing in this research record claims an order, working Snapmaker, installed software, tested radio, active DGX inference, NAS video storage or flight.
