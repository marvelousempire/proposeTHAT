# Research review — 2026-11-29
## 01 Source
https://github.com/Hashem-Al-Ghaili/xray-mirror README identifies a single index.html webcam anatomy demonstration, MIT code and separately licensed BodyParts3D models. Exact revision and code dependencies not yet verified.
## 02 Function
Simulated skull, brain and muscle overlay. Not imaging, diagnosis or measurement of internal anatomy.
## 03 Extraction
Inspect capture, landmarks, pose mapping, mesh alignment, rendering, compositing, and asset packaging separately; actual algorithms remain unknown pending source audit.
## 04 Existing owners
CameraTHAT capture; TrackThat tracking; Avery Goodman Eye geometry/rendering; Grand Canvas presentation; O Negative compact experiment; verify contracts before wiring.
## 05 Privacy
Explicit camera consent, visible capture indicator, stop releases camera, no recording or upload by default, no identity inference. Audit network requests and vendor scripts; vendor locally with licenses.
## 06 License
MIT notice for code; retain BodyParts3D attribution and applicable share-alike obligations for adapted assets; audit all additional dependencies.
## 07 Fleet
FiveMac first, then OneMac/TwoMac/BigMac browser capability trials; DGX only if measured need for heavier compute; NAS stores approved assets, not live camera frames.
## 08 Trial
Pin upstream commit and checksums; isolated local browser secure context; use consented or synthetic footage; inspect network requests offline; record startup, FPS, latency, CPU/GPU/memory, tracking loss and recovery.
## 09 Alternatives
Compare upstream unchanged with existing CameraTHAT/Eye pipelines and a minimal extracted renderer on identical footage; no assumed performance advantage.
## 10 Integration
Pineal measures resource use; ClusterTHAT nominates compatible hosts; local capture/render stays together unless evidence favors split. O Negative receives a small self-contained surface; Grand Canvas receives same function via owner adapter.
## 11 Gates
No camera before consent; no external requests after local asset preparation; stable overlay and graceful loss; explicit simulation label; stop releases resources. Thresholds agreed before testing; failures recorded.
## 12 Hermes handoff
Read canonical skill, pin source, audit dependencies and licenses, create isolated adapters using standard Make targets, run local acceptance only with authorization, generate v2 record and official index via canonical generator, report evidence and PR. Do not claim installed from metadata.
## 13 Decision
HOLD: technology extraction recommended; source audit, owner integration, canonical v2 record and generated inventory pending. No local execution or deployment.

## 14 Dated source receiving update — 2026-11-30
Original pinned HTML/LICENSE/README received at matching Git blob hashes. Embedded geometry, fit calculations, WebGL shaders, layer controls, head and hand synthetic pose, face/hand MediaPipe landmarks (GPU then CPU fallback), local settings, and 3D renderer inspected. Original loads Three.js 0.160.0, MediaPipe Tasks Vision 0.10.14 plus WASM and two Google-hosted models. Original camera starts before dependency loads and lacks explicit stop/failure release. Offline synthetic edition removes all live tracker/camera initialization and query-controlled import, vendors exact Three.js r160 and preserves original mesh bytes and attribution; external connections and camera access denied by static policy and server headers. Read source-lock.json and verify_demo.py. JS syntax parsed without execution; actual browser/render/camera/container acceptance pending. Base image is a candidate published digest, not qualified cached image. Keep original separate and never open unmodified source with camera.
