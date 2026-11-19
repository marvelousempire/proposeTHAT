# proposeTHAT

**Purpose:** Private-first research and development workspace for evaluating outside technology against the complete THAT ecosystem, keeping each experiment isolated, reproducible, and independently provable.

**Research workflow:** [SkillTHAT Technology Research, Comparison & Proving PR #44](https://github.com/marvelousempire/skillTHAT/pull/44) and [AI Skills Library PR #165](https://github.com/marvelousempire/ai-skills-library/pull/165). Both source-specification pull requests were merged on 2026-11-19; that does not mean an executable integration has been installed.

## Repository layout

- `experiments/<slug>/` — one self-contained folder per external project or study.
- `templates/experiment/` — starter folder and standard Make targets.
- `reviews/` — dated independent comparison records and prior-review links (no secrets).
- `inventory/` — source-bound references to stackTHAT, MonitorTHAT, NetworkTHAT, ClusterTHAT and Automata; no invented live state.
- `receipts/` — redacted or non-sensitive verification records. Private operational data and models remain local.

ResearchTHAT investigates, ClassifyTHAT classifies, ExtractTHAT and DNAThat identify reusable structures, SkillTHAT governs the method, stackTHAT inventories actual qualified resources, Automata coordinates authorized actions, and ACT V5 Grand Canvas presents verified outcomes. MakeTHAT and SequenceTHAT assemble eligible micro-slices. Super Rick, Scrappy-Doo, Queen Yeah Right, Ace Roundup and existing Briefcase reviewer slots are evidence-bearing roles, not assumed deployed agents.

## Standard experiment operations

From inside an experiment directory:

```sh
make help
make check
make go
make test
make status
make stop
```

The template starts in **HOLD** for start/test/status/stop until actual owner-specific scripts are supplied and approved. Never infer installation or a healthy service from a source file or a green metadata check. `make stop` must stop only resources owned by that experiment. Doors and ports are allocated through existing registries, never guessed; no automatic public exposure.

## Create the first experiment

Copy `templates/experiment/` to `experiments/<slug>/`, set the pinned upstream source and license, fill `review.md` and `manifest.json`, and implement real authorized scripts. Avoid copying gigabytes of models or private data into Git.

Repository initialization does not install third-party software, provision machines, connect ACT V5 or prove a running experiment.

## First real study

[experiments/lemo-opuscar](experiments/lemo-opuscar/) contains the dated upstream-source comparison and offline research-record tests. Film rendering, source checkout, and owner-admitted installation have not occurred. [Studio census policy](https://github.com/marvelousempire/that-app-studio/blob/main/data/studio-app-census-policy.json) now declares proposeTHAT as a source-stage THAT App Studio app; live catalog refresh and receiver installation still need a target-owner run.

## Research and Proving Engine v2 — November 19

[Full engine method, hardware authority and remaining runtime gates](docs/RESEARCH-AND-PROVING-ENGINE-V2.md) · [13-section typed schema](schemas/research-record.v2.schema.json) · [Qwen3.8 model evidence example](records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json).

The original general R&D contract now has a **real source auditor, 13-section machine-readable reports, five single/cluster topology alternatives, and a dependency-free HTML report renderer**. The human report separates source, install, running, benchmark and application proof. The reusable teaching is in [AI Skills Library](https://github.com/marvelousempire/ai-skills-library/blob/main/skills/research/technology-research-comparison-proving/SKILL.md).

```sh
make check
make test
make cluster
make report          # creates a new static report once, refuses overwrite
```

A passing source test is not live Fleet/ClusterTHAT placement, a deployed proposal app, or an installed ACT V5 renderer. Next: approved read-only owner probes, independently measured model/hardware evidence, source-bound benching and actual receiving.

## Uniform v2 records for every current experiment

All indexed discoveries now have a [same-schema record](records/) without pretending to have been installed. `python3 -m engine.new_record experiments/<slug>/manifest.json --output records/<slug>.v2.json` creates a new record for future intakes; the tool refuses overwrite. `engine/schema_check.py` checks the documented field vocabulary and `engine/validate_research.py` enforces safety and evidence semantics. The self-contained `engine/render_report.py` provides a reusable, CSS-only, responsive, dark/light-aware report with all thirteen sections.

Read [no-effects fleet snapshot handoff](docs/HOST-AND-CLUSTER-READBACK.md). Its output stays private and the collector does not grant worker identity, confirm host health or replace ClusterTHAT nominations.

<!-- PROPOSETHAT-INVENTORY:START -->
## Living inventory — generated from source folders

**19 experiments** across 6 categories. Entries are based on actual folder manifests and matching 13-section records, not a manually curated shortlist.

Source records do **not** prove installation, performance, ACT V5 delivery or physical machine readiness.

| Category | Experiment | Source | Decision | Installed | Tested |
| --- | --- | --- | --- | --- | --- |
| Communications | [meshtastic raven](experiments/meshtastic-raven/) · [record](records/meshtastic-raven.v2.json) | [upstream](https://github.com/meshtastic/firmware) | RESEARCH | Unverified | Unverified |
| Design & media | [artcraft adobe suite](experiments/artcraft-adobe-suite/) · [record](records/artcraft-adobe-suite.v2.json) | [upstream](https://github.com/storytold/photocraft) | RESEARCH | Unverified | Unverified |
| Design & media | [comfyui photoshoot](experiments/comfyui-photoshoot/) · [record](records/comfyui-photoshoot.v2.json) | [upstream](https://github.com/ralksta/ComfyUI-Photoshoot) | HOLD | Unverified | Unverified |
| Design & media | [kokonutui](experiments/kokonutui/) · [record](records/kokonutui.v2.json) | [upstream](https://github.com/kokonut-labs/kokonutui) | RESEARCH | Unverified | Unverified |
| Games | [awesome gamedev agent skills](experiments/awesome-gamedev-agent-skills/) · [record](records/awesome-gamedev-agent-skills.v2.json) | [upstream](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | HOLD | Unverified | Unverified |
| Models | [hermes local model lineup](experiments/hermes-local-model-lineup/) · [record](records/hermes-local-model-lineup.v2.json) | [upstream](https://github.com/unslothai/unsloth) | RESEARCH | Unverified | Unverified |
| Models | [penclaw glm 5 3 offensive cyber](experiments/penclaw-glm-5-3-offensive-cyber/) · [record](records/penclaw-glm-5-3-offensive-cyber.v2.json) | [upstream](https://huggingface.co/audnai/penclaw-GLM-5.3-abliterated-for-offensive-cyber) | HOLD | Unverified | Unverified |
| Models | [qwen3 8 27b ultimate heretic agi neo](experiments/qwen3-8-27b-ultimate-heretic-agi-neo/) · [record](records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json) | [upstream](https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF) | HOLD | Unverified | Unverified |
| Models | [qwenputer](experiments/qwenputer/) · [record](records/qwenputer.v2.json) | [upstream](https://github.com/divagr18/qwenputer) | RESEARCH | Unverified | Unverified |
| Security | [pentest agent suite claude](experiments/pentest-agent-suite-claude/) · [record](records/pentest-agent-suite-claude.v2.json) | [upstream](https://github.com/H-mmer/pentest-agents) | HOLD | Unverified | Unverified |
| Tools & applications | [agent reach](experiments/agent-reach/) · [record](records/agent-reach.v2.json) | [upstream](https://github.com/Panniantong/Agent-Reach) | HOLD | Unverified | Unverified |
| Tools & applications | [hermes cua driver](experiments/hermes-cua-driver/) · [record](records/hermes-cua-driver.v2.json) | [upstream](https://github.com/NousResearch/hermes-agent) | RESEARCH | Unverified | Unverified |
| Tools & applications | [kitesurf](experiments/kitesurf/) · [record](records/kitesurf.v2.json) | [upstream](https://github.com/cloudflare/kitesurf) | HOLD | Unverified | Unverified |
| Tools & applications | [lemo opuscar](experiments/lemo-opuscar/) · [record](records/lemo-opuscar.v2.json) | [upstream](https://github.com/lemomo-ai/lemo-opuscar) | HOLD | Unverified | Unverified |
| Tools & applications | [omarchy](experiments/omarchy/) · [record](records/omarchy.v2.json) | [upstream](https://github.com/omacom/omarchy) | RESEARCH | Unverified | Unverified |
| Tools & applications | [rag anything](experiments/rag-anything/) · [record](records/rag-anything.v2.json) | [upstream](https://github.com/HKUDS/RAG-Anything) | HOLD | Unverified | Unverified |
| Tools & applications | [reverse engineer anything rea](experiments/reverse-engineer-anything-rea/) · [record](records/reverse-engineer-anything-rea.v2.json) | [upstream](https://github.com/morluto/rea) | RESEARCH | Unverified | Unverified |
| Tools & applications | [ruflo hermes fusion](experiments/ruflo-hermes-fusion/) · [record](records/ruflo-hermes-fusion.v2.json) | [upstream](https://github.com/ruvnet/ruflo) | RESEARCH | Unverified | Unverified |
| Tools & applications | [rust anything](experiments/rust-anything/) · [record](records/rust-anything.v2.json) | [upstream](https://github.com/erkamyaman/rust-anything) | HOLD | Unverified | Unverified |

[Machine-readable inventory](inventory/experiments.json) · [Research method](docs/RESEARCH-AND-PROVING-ENGINE-V2.md)

This section is maintained by `python3 tools/build_inventory.py --write`. Do not edit its rows by hand. `--check` fails on missing files, missing v2 records or out-of-date output.
<!-- PROPOSETHAT-INVENTORY:END -->
