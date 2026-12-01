# Dated review — 2026-11-29

## Why

Request t73u asked that Cray-1 vector mask and chaining be filed as a ProposeTHAT experiment, with the official 13 sections, verbatim historical facts, proposed mappings pending an Aces audit, HOLD for any code change, and RESEARCH for handbook cross-reference.

## Existing results discovered

The t72u historical-simd-vector-mapping chapters already record Cray-1 facts from that earlier request (8 vector registers × 64 elements × 64-bit, VL, VM, chaining, 12.5 ns, ~160 MFLOPS peak chained) and proposed mappings labeled SCRIBE-PROPOSED — PENDING ACES AUDIT. Those chapters are documentation only and are not merged. This folder is the formal ProposeTHAT record for the Cray-1 portion, and it uses the t73u fact list verbatim (including 7-bit VL, Merge, Test/set, chain slot = functional unit latency + 2, and MIN via LESS-THAN + MERGE, which were not all in t72u).

## Distinct value

A living-inventory experiment folder, a v2 13-section record that can pass the official validator, and a single place to point at from the handbook chapters.

## Compare with THAT ecosystem

FrequencyNodePanel, Oh Negative, the ternary kernel, Presidential Q Cards, DetermineTHAT, TWO, Pineal, and ClusterTHAT are cited from the t72u survey. Proposed mappings are not treated as implemented fact.

## Required proof

1. The v2 record and this folder pass `engine/validate_research.py` and `make inventory-check`.
2. An Aces audit of the four proposed mappings remains outstanding.
3. No code change, install, or dispatch is performed.

**Decision:** HOLD for any code change. RESEARCH for handbook cross-reference. human_acceptance pending. Not approved.
