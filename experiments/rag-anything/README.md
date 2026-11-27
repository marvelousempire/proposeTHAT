# RAG-Anything — proposeTHAT isolated experiment

Upstream: https://github.com/HKUDS/RAG-Anything (MIT; source and license must be pinned and independently verified).

**Role to test:** multimodal document indexing and retrieval for PDFs, Office files, images, tables and equations. Not a wholesale replacement for WordPress, Qdrant, LightRAG or Standard RAG Stack. Avoid creating a second knowledge authority or ingesting private user files into unapproved models/providers.

**Fit to existing owners:** Standard RAG Stack, Nephew WordPress Knowledge OS, existing LightRAG/Obsidian integrations, Qdrant and researchTHAT. Potential consumers: StudyTHAT, IngredientTHAT, researchTHAT, ACT V5 read-only results cassette. Resolve the actual current installed ownership and runtime before any connection.

**Current release caution:** official v1.4.4 notes MinerU 3.4.1+ and <4 for Python 3.10–3.13. Python 3.14 should use a Docling path if compatible. MinerU 4 is not drop-in compatible with the 3.x CLI. Verify actual package metadata at pinned revision before installing. Model/VLM, OCR, Office conversion and APIs can add substantial dependencies, cost and privacy implications.

## Commands

```sh
make check
make test
make status
make go
make stop
```

These only verify the research packet. `make go` refuses until a genuine installation adapter and target/machine authorization are in place. There is no model download, pip install, ingestion, new service or port opened by these commands.

**First legitimate acceptance experiment:** one non-sensitive generated PDF with a table, image and equation; compare answers and citations through existing Standard RAG Stack versus isolated RAG-Anything, record retrieval quality, resource use, indexing latency and any parsing failures. Then prove a local model + vision capability; no synthetic fixture is accepted as a real retrieval benchmark. Do not use network-dependent test data without approval.
