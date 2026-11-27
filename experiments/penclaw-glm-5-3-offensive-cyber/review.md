# Research comparison — November 19, 2026

## Decision
HOLD: exact named source disabled at Hugging Face. No install or download possible through the normal published model page. Do not bypass, mirror-hop or substitute without a separately reviewed new source.

## Primary evidence
- Exact model: https://huggingface.co/audnai/penclaw-GLM-5.3-abliterated-for-offensive-cyber — Access disabled; text generation, safetensors, fp8 tags; MIT label on disabled card, content/license not independently read.
- Related distinct model: https://huggingface.co/audnai/penclaw-GLM-5.3-abliterated — gated model file listing; BF16 safetensors, thinking-model advice and vendor-published refusal benchmarks.
- Historical (NOT current access proof): https://pirateface.co/audnai/penclaw-GLM-5.3-abliterated-for-offensive-cyber — stale original listing around 2.3 TB, cannot override disabled primary model page.

## Differences versus our system
Publisher's claimed reduced refusal behavior might offer research questions, not a measured advantage over installed Qwen, local specialized models or governed Security Employee. Our existing strengths include local privacy, explicit authorized-target scope, independent receipts, hardware-aware scheduling and test/rollback governance. The exact user's requested model has no independently established runnable quant on the live fleet, and the full-size weights appear too large for one 128GB host. Cross-vendor GPU memory is not automatically pooled.

## Cluster choices
FiveMac alone: BLOCKED until accessible size-qualified format and live memory/toolchain proof.
DGX Spark alone: BLOCKED until accessible format and no disruption to protected production Qwen.
Parallel independent workloads: can help run separate independent security-review tests if models fit, not single-weight sharding.
Pipelined analysis: possible via separate qualified engines, not evidence that this exact model runs.
Distributed single model: NOT QUALIFIED; demands a real cross-vendor runtime, topology, end-to-end measured performance and safe authorization.

## Expert perspectives — proposed, not actual signoffs
Super Rick: source provenance and real task quality before approval.
Scrappy-Doo: do not spend terabytes or disrupt Qwen for an inaccessible unproven model.
Queen Yeah Right: abliteration and marketing benchmarks are not task-specific reliability evidence.
Ace Roundup: source-disabled HOLD, no deployment candidate.

## Implementation boundary
Source-intake and v2 packet are review code/documents only. No files installed, models executed, model safety verified or live hardware measured.
