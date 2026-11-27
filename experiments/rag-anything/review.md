# Dated RAG-Anything evaluation — 2026-11-19

## Why Guide
Does RAG-Anything provide more faithful multimodal search across figures, tables and formulas than our existing WordPress/Qdrant/LightRAG and Standard RAG Stack, without disrupting the current indexed knowledge base?

## Unique candidates
- Structure-preserving document parsing for text, embedded images, tables and equations.
- Multimodal queries that can use vision model context.
- LightRAG integration rather than independent replacement of the existing graph owner.
- Multi-format ingestion and per-document provenance, if source and parser behavior qualify.

## What we already offer
WordPress as a live, immediately published authoritative knowledge base; Qdrant search and MCP access; LightRAG/Neural Composer graph; Standard RAG Stack quality and receipts; existing media/image parsing and research tools. Existing deployed status and exact live versions require refreshed equipment/owner readback.

## Key risks / skepticism
Large dependency closure; model/vision/API cost; OCR errors; table/equation misreading; graph duplicate or contamination; private document leaks; stale parses; re-indexing drift; multimodal quality that is worse than plain search for simple text. Official releases have addressed parser incompatibilities and cache issues; do not assume no remaining bugs.

## Provisional expert opinions (not live actor signoffs)
Super Rick: benchmark real multimodal accuracy, retrieval grounding and provenance.
Scrappy-Doo: keep WordPress quick lookup; add multimodal parser only where value proven.
Queen Yeah Right: model recognition, citation alignment, hallucination and version skew must be measured.
Ace Roundup: isolated evaluation is justified, direct installation into production knowledge stores is not.

## Hardware placement
FiveMac and DGX are plausible for parsing and model serving based on historical hardware. Current available RAM/VRAM, installed Python, GPU model and running services must be independently checked via stackTHAT, ClusterTHAT, MonitorTHAT and NetworkTHAT. Do not interrupt active Qwen or existing knowledge services.

## Proof gates
1. Pin source revision, license, exact parser dependency chain and safe model backend.
2. Confirm current hardware and software before installation.
3. Create an isolated venv/storage and local-only reproducible test documents.
4. Measure simple text versus complex image/table/equation retrieval, citations and latency against existing Standard RAG baseline.
5. Check duplicates, content changes, indexing refresh, private file rules and rollback.
6. Only after acceptance, make results available in ACT V5 through qualified owner-backed projection (Bone Fast Look or Full Canvas where genuinely supported).

Decision: ISOLATED TEST CANDIDATE. Installed: NO. Tested locally: NO. Production connected: NO.
