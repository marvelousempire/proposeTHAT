# proposeTHAT R&D review — erkamyaman/rust-anything
Review date: 2026-11-19
Source: https://github.com/erkamyaman/rust-anything
Status: RESEARCH; no deployment or physical-machine proof

## What it is
Publisher calls this a piecewise code migration and verification tool. It records current source behavior, profiles slow spots, creates Rust bridge scaffolding, compares recorded behavior against a replacement, benchmarks, and gates adoption. Supports TypeScript/JavaScript, Python, C, Go, Ruby and Java; PHP/C# are preview. It is not an automatic source-to-Rust compiler: a person or coding agent writes the Rust. MIT license is advertised and must be confirmed at the exact pinned commit.

## Why Guide / intent
Can we reuse this to convert selected proven THAT App Studio/Automata/ACT V5 hot paths to Rust without changing user-visible behavior or owner contracts? Does it improve measured latency, memory, dependability, or portability over existing Language Pie and code migration discipline?

## Existing overlap and comparisons
- Language Pie / Rust cluster contract: existing Rust selection and routing.
- Application Anatomy: existing requirement for behavioral parity, readback, and recovery.
- MicroSlice, StubTHAT, SequenceTHAT and SkillTHAT: small replaceable units, ordered execution and governed reusability.
- Automata: approved execution/admission; never hand off arbitrary production service rewrites.
- stackTHAT, MonitorTHAT, NetworkTHAT, ClusterTHAT: actual dependency, hardware/Metal, load, service and target evidence.
- ACT V5 Grand Canvas: present a read-only before/after report and performance receipts, not a second application shell.
- proposeTHAT: one isolated experiment folder, small Makefile, dated decision and receipts.

## Distinct prospective value
1. Automatically record original input/output behavior and exceptions on an isolated copy.
2. Generate compatible replacement bridges while existing callers continue using their original interface.
3. Replay comparison with failure gates, not just test compile.
4. Compare benchmark data so migration happens only where benefits are actually measured.
5. Offer app-level record/replay and eventual Rust-only lift where every dependency and test qualifies.
Publisher's '20x' and '0 mismatches' statements are demo claims, not findings for our fleet. Recorded tests cannot prove unrecorded behavior. Important warning: record/replay executes application code and can repeat writes and network effects; production credentials and live services are out of scope.

## Expert review (provisional, not actual deployed actor decisions)
Super Rick: demand no regressions and measured real performance.
Scrappy-Doo: port one hot function rather than whole apps.
Queen Yeah Right: behavior recording coverage, dependency semantics, and side effects are open risks.
Ace Roundup: recommend ISOLATED TEST, not fleetwide adoption.

## Preferred target
FiveMac Apple Silicon is a plausible test machine for a Rust CLI; verify actual Rust toolchain, disk, build dependencies and owner-approved test harness first. Other machines only on real qualifications; don't claim physical health from GitHub documentation.

## Experiment criteria
- Pin exact upstream revision and verify license/security/privacy.
- Run CLI only in an isolated test workspace with no production credentials.
- Pick one deterministic, side-effect-free operation (e.g. search/filter/slug transformation) from an authorized existing application.
- Capture baseline behavior including edge and Unicode cases, retain a complete reproducible record and test fixtures.
- Port exactly one micro-slice, diff original/port outputs, benchmark apples-to-apples on the target, confirm memory and rollback.
- Fail on mismatch; never automatically replace running code or modify live Hermes or ACT.
- Preserve previous evidence and compare later upstream versions.
- If verified, offer Bone Fast Look inspection (only if real Bone receiver qualifies) or Full ACT V5 read-only study cassette (only on actual receiver proof).

## Status
Spec researched and logged: YES. Source pinned/compiled: NO. Installed: NO. Runtime tested: NO. Performance measured on our machines: NO. ACT Door: NO.

Source observations: https://github.com/erkamyaman/rust-anything and docs.rs/rust-anything; November 19, 2026.
