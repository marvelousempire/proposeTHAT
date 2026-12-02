# 06 — Source validation receipt

**Date:** December 2, 2026. **Scope:** proposal preparation and source composition.

The Home Assistant preparation passed the repository checks and the actual Oh
Negative source compiler. All thirteen emitted payloads were independently
compared with their declared source files and matched byte for byte. These are
prepared contracts; the Home Assistant adapter and mounted instrument still
need implementation and receiver testing.

## Source used

| Item | Exact source or result |
| --- | --- |
| ProposeTHAT starting revision | `bfa6630c864c8308c7efa81fdae340219694cbf9`, the existing Home Assistant draft branch. |
| Oh Negative source | [`marvelousempire/oh-negative-node@1d2cbb80942b20a0698efee3aaf248068740ad7c`](https://github.com/marvelousempire/oh-negative-node/tree/1d2cbb80942b20a0698efee3aaf248068740ad7c). |
| Canonical freshness | Gitea read returned a request-limit error. This receipt uses the pinned GitHub mirror and leaves canonical receiving unverified. |
| Owner binary build | `cargo build --offline --locked`, using existing Rust 1.96.1; debug binary, unchanged owner code. |
| Imported build source | 59 files: all 53 server files and six compile-time assets. Every imported file matched the owner's Git blob hash. This was a sufficient source import, not a full repository checkout. |
| Binary SHA-256 | `932e7677a066800034f9ef6bca4be2c33c578ed4dc138a13d117706a5a3f385a` |

The [compiler source import manifest](evidence/compiler-source-import.json)
records exact source paths and hashes. The build occurred in an isolated
workspace; the server was not started and no listener or device connection was
opened by these commands. The binary hash identifies this local build, not a
portable claim that every compiler/toolchain will emit identical binaries.

## Checks observed

| Check | Result | What it establishes |
| --- | --- | --- |
| `make preparation-check` | PASS | 12 definitions, 14 references, 8 recommendations, 7 capability groups and 24 donor declarations agree; source-only states retained. |
| `make check` | Exit 0 | Living inventory and existing research records validate, along with the new preparation packet. |
| `make test` | Exit 0; 80 research/source tests and 13 routing tests pass | Existing behavior and the new defaults/checker pass their regression suite. |
| `make acceptance` | Exit 0; 3 tests pass | The existing temporary-workspace inventory acceptance gate passes. These three tests are also included in the 80-test suite. |
| Actual `check-cartridge` | Exit 0; `Matched` | The owner accepts all 13 source nodes; source files remain unchanged. |
| Actual `compile-cartridge` | Exit 0; `Matched` | The owner composes 13 payloads, totalling 39,978 bytes, plus its assembly receipt. |
| Independent output comparison | 13 of 13 payloads identical | Every emitted payload matches its declared source; no additional payload is present. |
| Identical compile retry | Exit 0; output modification times unchanged | The owner's existing repeat/readback path preserves completed output. |

The full source suite contains 21 new tests: three for future record defaults
and eighteen for preparation coverage, source identity, relationships and
unsupported-claim rejection. They do not exercise a live Home Assistant engine.
The [repository check record](evidence/repository-checks.json) preserves command
exit codes and test counts. The official inventory remains at 42 experiments
and 220 recommendations; this staged intake has not been admitted into it.

## Owner receipt and independent comparison

The unmodified [owner assembly receipt](evidence/assembly.generated.json) says:

```json
{
  "schema": "oh-negative.cartridge-assembly/v1",
  "decision": "Matched",
  "root": "home-assistant.preparation",
  "effect": "source-composition-only"
}
```

Root qualification SHA-256:
`bcec2ba4f022c48a1de75bbf93840f837011bea49e8c35413d92bfdc8657ae56`.

Assembly receipt SHA-256:
`e813936410ee07cc3b6fdb0061144b4fcd7056d8adca48a62c81f26295c72024`.

The [independent comparison record](evidence/source-composition-proof.json)
contains hashes of all 65 source-anatomy files and the byte comparison for each
output. The root `preparation.json` and twelve `slice.json` files are the thirteen
payloads. README meaning, node declarations, Makefiles and build instructions
are included in the owner's qualification hashes. The compiler does not execute
those Makefiles.

This evidence is outside the source-anatomy folder so it does not alter the
qualified package or become an undeclared child. Edits to the qualified source
require a new compilation and receipt. Integrity hashes are evidence of bytes,
not signed attestations or proof of application behavior.

## Reproduce with the existing owner

Use the exact owner source revision above and an accepted local Rust toolchain
to build `server/Cargo.toml` offline. From this repository:

```sh
make check
make test
make acceptance
make -C intakes/home-assistant-20261201/oh-negative compile \
  OH_NEGATIVE_BIN=/absolute/owner/server/target/debug/o-negative-node \
  OUT=/absolute/new/output
```

For each root/child `node.json`, compare its named source file with the declared
target under the new output folder. Confirm thirteen payloads plus
`cartridge/assembly.generated.json`. The output directory must be absent on the
first build; changed source needs a new destination. An identical completed
build may be checked again through the owner's existing readback path.

## Remaining work

Canonical source receiving, exact executable adapter interfaces, registered
delivery, Oh Negative instrument/settings receiving, supported ACT V5 receiving,
Home Assistant installation, virtual/physical tests and Five-Star acceptance
remain unverified. The packet assigns no device permissions or frequency slots.
Continue through the [existing trial and acceptance plan](03-trial-and-acceptance.md).
