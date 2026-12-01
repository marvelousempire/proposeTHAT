# proposeTHAT Research and Proving Engine v2

**New source capability · November 19, 2026.** No claim of installed application, live host scans or production service modifications.

## What is built
- One reusable, versioned [13-section record schema](../schemas/research-record.v2.schema.json).
- Python standard-library [deterministic auditor](../engine/validate_research.py) with hard stops for unsupported running, benchmark, promotion, and distributed inference claims.
- One [Qwen3.8 worked record](../records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json) grounded in dated YouSirJuan/NetworkTHAT hardware facts, explicit live unknowns and five topology options.
- Negative-path regression tests in `tests/test_research_v2.py`.

## Canonical 13 sections, always in this order

1. Identity — exact source, revision, license, previous reviews.
2. Function / Result — role and required observable benefit.
3. Ecosystem — existing real owners, known behavior and gaps.
4. Uniqueness — what outside technology has that we lack, and what we have that it lacks.
5. Hardware — physical identity versus configured runtime versus live observation; all machines and storage transports.
6. Stack — dependency closure, actual model runtime, format and trainability.
7. Cluster — compare single-host FiveMac, single-host DGX, parallel, pipeline and genuine distributed-model alternatives.
8. Performance — same-workload measured baseline/candidate with units, times and source receipts.
9. Risk / Privacy — install authority, data egress, protected service preservation and rollback.
10. Experiment — individual folder, reproducible tests and output.
11. Decision — explicit hold/research/test/adopt/adapt/reuse/reject and acceptance.
12. Presentation — Bone Fast Look or Full Grand Canvas only when owner receiver proves work.
13. Receipts — source, installed, running, tests, benchmarks and production changes as separate exact facts.

The JSON schema is the contract. The standard-library auditor implements the critical safety checks; it is not yet a full JSON Schema Draft 2020-12 engine. Owners needing full schema validation must use an accepted SchemaTHAT reader or install `jsonschema` only through their approved toolchain.

## How the comparison works

A *proposal* can list all physical machines and candidate topologies, but cannot select an unverified host, add 128+128 GB into one fictional GPU, or claim a benchmark from file size. ClusterTHAT owns runtime worker nomination, NetworkTHAT/YouSirJuan owns identity and transport, MonitorTHAT owns health, stackTHAT owns dependency and model-capability truth, Automata admits effects, and ACT V5 presents only qualified outcomes. Preserve production Hermes/Qwen, existing APIs/Doors, source and permissions.

FiveMac documented: 16-inch MacBook Pro M5 Max, 18 CPU/40 GPU cores, 128GB unified memory, 8TB internal SSD, HyperDrive Next TB5, Samsung 990 Pro external NVMe. DGX Spark documented: GB10, 20 CPU, 128GB unified memory, internal 4TB-class NVMe, built-in 10GbE to DXP6800 Pro. An M5-only or vLLM-only older setup description cannot override an actual current owner receipt. Transport ceiling, interface negotiated rate, mount and measured transfer are different fields. The DGX USB-C ports are not Thunderbolt. NAS and dock attachment cannot be counted as live mounted storage without a probe.

## Commands

```sh
make check
make test
make cluster
make audit-experiments
make report  # once only, refuses overwrite
```

These never download a model, probe a machine, open a port, modify a service, install an app, or call an external API. They validate declared source facts and evidence boundaries.

## What remains unfinished

1. Connect exact live read-only YouSirJuan/NetworkTHAT, ClusterTHAT, MonitorTHAT and stackTHAT evidence through existing owner-approved adapters, preserving timestamps and equipment configurations.
2. Source for an offline, escaped self-contained HTML research report exists; qualify actual output against the owner acceptance, then connect ACT V5 Bone/Grand Canvas only upon receiver proof. Independent SchemaTHAT acceptance is still open.
3. Pin real model and installed reference revisions; isolate a genuine Q4/Q5 test without changing Hermes defaults.
4. Compare real single-worker, parallel, pipeline and where viable cross-vendor distributed inference on identical workloads, including network and storage bottlenecks.
5. Integrate with proposeTHAT intake, SkillTHAT lifecycle and user-visible Studio/ACT presentation; verify actual Mac operation and recovery.

**Source merge is not installed runtime proof.**

## Uniform intake updates

`engine/new_record.py` converts any existing experiment v1 manifest into a schema-complete HOLD state, and the existing seven folders have been recorded as individual `records/*.v2.json` files. This guarantees a consistent *record shape*, not equal research depth or live execution. `engine/render_report.py` is an escaped, fully self-contained HTML presentation, respecting system dark/light mode, mobile fit and Reduced Motion. It does not execute untrusted source and is not yet an accepted running ACT receiver.

[Read-only FiveMac/DGX host snapshot handoff](HOST-AND-CLUSTER-READBACK.md) provides an owner-safe next step. Further source validators need actual CI/local Python receipt and the accepted host-source readback before status can be upgraded beyond SOURCE BUILT.

## Container-first delivery extension

The [owner handbook](../handbook/00-INDEX.md) adds individual environment plans, approval-bound OCI lifecycle, independent runtime gates and backlog audit. Research records and runtime receipts remain distinct.
