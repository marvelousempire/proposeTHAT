# Physical AI qualification — first executable step
This is a bounded research utility, not a replacement for SAH, CameraTHAT, ClusterTHAT, or their real benchmark and admission owners.

## Run on a qualified host during a safe test window
Requires already-installed Python 3 and trusted FFmpeg/FFprobe with libx264 for fixture creation. No network, installer, live camera, model download, credentials, or production setting is used. Create the synthetic fixture ONCE, then copy those exact bytes via the owner's approved private transfer to each comparison host. Use a fresh private output directory; the script refuses existing paths. Labels are operator supplied, not hardware identity evidence.

```sh
python3 decode_gate.py prepare /private/path/fixture.mp4
python3 decode_gate.py run /private/path/fixture.mp4 --label fivemac --streams 1 --out /private/path/fivemac-1.json
python3 decode_gate.py run /private/path/fixture.mp4 --label fivemac --streams 4 --out /private/path/fivemac-4.json
```

Repeat with dgx-spark on the actual qualified Spark. Run jetson-thor only if a separately authorized physical unit is obtained. Compare exact fixture SHA, FFmpeg build/version, stream count, CPU thread policy, architecture, cold/warm and service posture. The tool deliberately forces software decode, measures elapsed completion and throughput, not realtime latency or dropped frames in actual camera input. No purchase recommendation can be emitted from this measurement alone.

## Next owner-executed gates
1. SAH obtains read-only current host, installed runtime, power, service reservations and approved local benchmark windows. TWO refreshes hardware/software candidates but never auto-installs.
2. CameraTHAT uses its existing admitted native-frame seam on FiveMac, and existing approved CUDA detector adapter on Spark. Compare same labeled recorded fixture and exact model weights/precision, output truth, per-frame p50/p95, frame loss and tracking continuity. A Mac Vision versus different CUDA model comparison must explicitly record the differing algorithms; do not claim identical model.
3. ClusterTHAT schedules protected, separate short single-host runs. Test 30-minute sustained mixed loads only after initial smoke and explicit reservation; separately measure actual browser Send-to-first-useful-text p50/p95, quality and cancellation. Do not sacrifice interactive route or restart protected services.
4. Oh Negative receiving uses existing controls and receipt owner; this review maps the current 24 cinematic declarations, 18 My World features and 6 settings partitions, but a full ACT V5 inheritance check, exact five-file cartridge compiler and native Door reopen remain outstanding. No allocation or registration invented.
5. Purchase remains HOLD until current baseline identifies unmet need, alternatives and total cost, and a separately approved Thor trial passes owner-defined targets and reversibility.

[Sandbox tool receipt](sandbox-tool-test.json) proves only bounded tool execution and refusal checks. No operator hardware was accessed. Canonical Gitea unavailable from this session; no automatic merge, installation or dispatch.
