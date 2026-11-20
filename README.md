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

## Portable skill — runs outside ChatGPT

The [canonical proposeTHAT Research Inventory skill](https://github.com/marvelousempire/ai-skills-library/blob/main/skills/research/proposethat-research-inventory/SKILL.md) lives in the AI Skills Library. The [proposeTHAT compatibility copy](skills/proposethat-research-inventory/SKILL.md) is a standalone, local-first `SKILL.md` for existing compatible agent skill loaders. It teaches Hermes, Nephew One, Niece One and other *approved* consumers to research and file new discoveries, preserve every meaningful recommendation, regenerate the dual index, perform source tests, and emit truthful receipts. **No ChatGPT API, hosted browser, or enterprise model is required by the skill.** This is a committed source artifact, not a verified installed skill.

To validate the exact accepted local checkout (Gitea canonical when applicable): `make accept-local`. This runs guarded source tests and saves its receipt privately; it does not start a model or install agent skills. The original AI Skills Library research method and SkillTHAT lifecycle remain authoritative.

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

**24 experiments** across 6 categories. Entries are based on actual folder manifests and matching 13-section records, not a manually curated shortlist.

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
| Tools & applications | [brain2qwerty](experiments/brain2qwerty/) · [record](records/brain2qwerty.v2.json) | [upstream](https://github.com/facebookresearch/brain2qwerty) | HOLD | Unverified | Unverified |
| Tools & applications | [drone that private flying scout](experiments/drone-that-private-flying-scout/) · [record](records/drone-that-private-flying-scout.v2.json) | [upstream](https://github.com/marvelousempire/imaginethat/tree/main/programs/2026-11-16-drone-that-private-scout) | RESEARCH | Unverified | Unverified |
| Tools & applications | [gods eye view](experiments/gods-eye-view/) · [record](records/gods-eye-view.v2.json) | [upstream](https://github.com/bilawalsidhu/gods-eye-view) | HOLD | Unverified | Unverified |
| Tools & applications | [heretic](experiments/heretic/) · [record](records/heretic.v2.json) | [upstream](https://github.com/p-e-w/heretic) | HOLD | Unverified | Unverified |
| Tools & applications | [hermes cua driver](experiments/hermes-cua-driver/) · [record](records/hermes-cua-driver.v2.json) | [upstream](https://github.com/NousResearch/hermes-agent) | RESEARCH | Unverified | Unverified |
| Tools & applications | [kitesurf](experiments/kitesurf/) · [record](records/kitesurf.v2.json) | [upstream](https://github.com/cloudflare/kitesurf) | HOLD | Unverified | Unverified |
| Tools & applications | [lemo opuscar](experiments/lemo-opuscar/) · [record](records/lemo-opuscar.v2.json) | [upstream](https://github.com/lemomo-ai/lemo-opuscar) | HOLD | Unverified | Unverified |
| Tools & applications | [omarchy](experiments/omarchy/) · [record](records/omarchy.v2.json) | [upstream](https://github.com/omacom/omarchy) | RESEARCH | Unverified | Unverified |
| Tools & applications | [project nomad offline knowledge](experiments/project-nomad-offline-knowledge/) · [record](records/project-nomad-offline-knowledge.v2.json) | [upstream](https://github.com/Crosstalk-Solutions/project-nomad) | RESEARCH | Unverified | Unverified |
| Tools & applications | [rag anything](experiments/rag-anything/) · [record](records/rag-anything.v2.json) | [upstream](https://github.com/HKUDS/RAG-Anything) | HOLD | Unverified | Unverified |
| Tools & applications | [reverse engineer anything rea](experiments/reverse-engineer-anything-rea/) · [record](records/reverse-engineer-anything-rea.v2.json) | [upstream](https://github.com/morluto/rea) | RESEARCH | Unverified | Unverified |
| Tools & applications | [ruflo hermes fusion](experiments/ruflo-hermes-fusion/) · [record](records/ruflo-hermes-fusion.v2.json) | [upstream](https://github.com/ruvnet/ruflo) | RESEARCH | Unverified | Unverified |
| Tools & applications | [rust anything](experiments/rust-anything/) · [record](records/rust-anything.v2.json) | [upstream](https://github.com/erkamyaman/rust-anything) | HOLD | Unverified | Unverified |

[Machine-readable inventory](inventory/experiments.json) · [Research method](docs/RESEARCH-AND-PROVING-ENGINE-V2.md)

This section is maintained by `python3 tools/build_inventory.py --write`. Do not edit its rows by hand. `--check` fails on missing files, missing v2 records or out-of-date output.
<!-- PROPOSETHAT-INVENTORY:END -->

<!-- PROPOSETHAT-RECOMMENDATIONS:START -->
## Living capability and recommendation index

**97 tracked recommendations** linked to **24 experiment folders**. These are proposed opportunities, not installed or tested features.

Each child has its own original research link, intended THAT owners, FUNCTION/RESULT responsibility, status and next verification step. Full descriptions and source provenance are in the parent `recommendations.json`.

| Parent experiment | Recommendation | Intended owners | State | Next proof |
| --- | --- | --- | --- | --- |
| [agent-reach](experiments/agent-reach/) | [Public-source channel router](experiments/agent-reach/recommendations.json) · `agent-reach-r01` | ResearchTHAT, proposeTHAT, Hello Avery Goodman | PROPOSED / unverified | Test a public GitHub page with a local reader |
| [agent-reach](experiments/agent-reach/) | [Backend health and fallback](experiments/agent-reach/recommendations.json) · `agent-reach-r02` | NetworkTHAT, MonitorTHAT, Nephew One | PROPOSED / unverified | Simulate channel outage without cookies |
| [agent-reach](experiments/agent-reach/) | [Provenance and intake receipts](experiments/agent-reach/recommendations.json) · `agent-reach-r03` | ResearchTHAT, Historia, proposeTHAT | PROPOSED / unverified | Compare receipts against original public source |
| [artcraft-adobe-suite](experiments/artcraft-adobe-suite/) | [PhotoCraft raster editor techniques](experiments/artcraft-adobe-suite/recommendations.json) · `artcraft-adobe-suite-r01` | Creative Canvas, CameraTHAT, MakeTHAT | PROPOSED / unverified | Test an original harmless image roundtrip |
| [artcraft-adobe-suite](experiments/artcraft-adobe-suite/) | [VectorCraft paths and shape editor](experiments/artcraft-adobe-suite/recommendations.json) · `artcraft-adobe-suite-r02` | ACT V5 Creative, SVGTHAT, Chromatophore | PROPOSED / unverified | Test a source-controlled SVG |
| [artcraft-adobe-suite](experiments/artcraft-adobe-suite/) | [FilmCraft timeline primitives](experiments/artcraft-adobe-suite/recommendations.json) · `artcraft-adobe-suite-r03` | SequenceTHAT, VideoTHAT, ACT V5 | PROPOSED / unverified | Run isolated editable timeline fixture |
| [artcraft-adobe-suite](experiments/artcraft-adobe-suite/) | [EffectCraft compositor graph](experiments/artcraft-adobe-suite/recommendations.json) · `artcraft-adobe-suite-r04` | MakeTHAT, ACT V5, Chromatophore | PROPOSED / unverified | Render one deterministic compositing scene |
| [artcraft-adobe-suite](experiments/artcraft-adobe-suite/) | [DesignCraft layout and print](experiments/artcraft-adobe-suite/recommendations.json) · `artcraft-adobe-suite-r05` | Super Fast Look, HandbookTHAT, ACT V5 | PROPOSED / unverified | Reproduce controlled multi-page layout |
| [artcraft-adobe-suite](experiments/artcraft-adobe-suite/) | [PdfCraft document actions](experiments/artcraft-adobe-suite/recommendations.json) · `artcraft-adobe-suite-r06` | DocumentTHAT, HandbookTHAT, ACT V5 | PROPOSED / unverified | Roundtrip synthetic PDF |
| [artcraft-adobe-suite](experiments/artcraft-adobe-suite/) | [Craft Anything clean-room method](experiments/artcraft-adobe-suite/recommendations.json) · `artcraft-adobe-suite-r07` | ExtractTHAT, StubTHAT, SkillTHAT | PROPOSED / unverified | Use only self-authored sample program |
| [artcraft-adobe-suite](experiments/artcraft-adobe-suite/) | [Other ArtCraft family projects](experiments/artcraft-adobe-suite/recommendations.json) · `artcraft-adobe-suite-r08` | gameTHAT, Creative Canvas, MakeTHAT | PROPOSED / unverified | Pin each child revision and scope separately |
| [awesome-gamedev-agent-skills](experiments/awesome-gamedev-agent-skills/) | [Selective game-engine skill router](experiments/awesome-gamedev-agent-skills/recommendations.json) · `awesome-gamedev-agent-skills-r01` | gameTHAT, SkillTHAT, Nephew One | PROPOSED / unverified | Compare routing on local engine tasks |
| [awesome-gamedev-agent-skills](experiments/awesome-gamedev-agent-skills/) | [Cross-engine build acceptance](experiments/awesome-gamedev-agent-skills/recommendations.json) · `awesome-gamedev-agent-skills-r02` | gameTHAT, ROMTHAT, ACT V5 | PROPOSED / unverified | Test one local engine sample |
| [awesome-gamedev-agent-skills](experiments/awesome-gamedev-agent-skills/) | [Consistent art and asset workflow](experiments/awesome-gamedev-agent-skills/recommendations.json) · `awesome-gamedev-agent-skills-r03` | gameTHAT, Creative Canvas, MakeTHAT | PROPOSED / unverified | Run a controlled simple game asset workflow |
| [brain2qwerty](experiments/brain2qwerty/) | [Research reproducibility and apparatus review](experiments/brain2qwerty/recommendations.json) · `brain2qwerty-r01` | ResearchTHAT, StudyTHAT, AI Skills Library | PROPOSED / unverified | Verify source license, owner overlap, actual requirements and run bounded approved local test |
| [brain2qwerty](experiments/brain2qwerty/) | [Mind-reading claim and privacy review](experiments/brain2qwerty/recommendations.json) · `brain2qwerty-r02` | ResearchTHAT, StudyTHAT, AI Skills Library | PROPOSED / unverified | Verify source license, owner overlap, actual requirements and run bounded approved local test |
| [comfyui-photoshoot](experiments/comfyui-photoshoot/) | [Repeatable photoshoot session presets](experiments/comfyui-photoshoot/recommendations.json) · `comfyui-photoshoot-r01` | CameraTHAT, Creative Canvas, MakeTHAT | PROPOSED / unverified | Render identical-session variations locally |
| [comfyui-photoshoot](experiments/comfyui-photoshoot/) | [Contact sheet and batch review](experiments/comfyui-photoshoot/recommendations.json) · `comfyui-photoshoot-r02` | ACT V5 Creative, RecapTHAT, TableTHAT | PROPOSED / unverified | Inspect one synthetic batch and provenance |
| [comfyui-photoshoot](experiments/comfyui-photoshoot/) | [ComfyUI cassette integration](experiments/comfyui-photoshoot/recommendations.json) · `comfyui-photoshoot-r03` | CameraTHAT, Automata, ACT V5 | PROPOSED / unverified | Prove ComfyUI path and one approved workflow |
| [drone-that-private-flying-scout](experiments/drone-that-private-flying-scout/) | [Compatible Crazyflie starter platform](experiments/drone-that-private-flying-scout/recommendations.json) · `drone-that-private-flying-scout-r01` | Drone That, Table That, ResearchTHAT | PROPOSED / unverified | Check exact Bitcraze kit and deck support, current vendor stock, price and documentation |
| [drone-that-private-flying-scout](experiments/drone-that-private-flying-scout/) | [Snapmaker 2.0 restoration and fixtures](experiments/drone-that-private-flying-scout/recommendations.json) · `drone-that-private-flying-scout-r02` | Snapmaker, MakeTHAT, Drone That | PROPOSED / unverified | Physically identify Snapmaker model, diagnose repair status, print and measure a calibration part |
| [drone-that-private-flying-scout](experiments/drone-that-private-flying-scout/) | [Protected radio and first supervised flight](experiments/drone-that-private-flying-scout/recommendations.json) · `drone-that-private-flying-scout-r03` | Drone That, FiveMac, Automata | PROPOSED / unverified | Prove local telemetry with motors off, then supervised hover, land and stop in a controlled area |
| [drone-that-private-flying-scout](experiments/drone-that-private-flying-scout/) | [Private camera and video handling](experiments/drone-that-private-flying-scout/recommendations.json) · `drone-that-private-flying-scout-r04` | CameraTHAT, Drone That, Private Spot | PROPOSED / unverified | Verify exact deck, weight, power and transmission; receive one locally captured frame with consent |
| [drone-that-private-flying-scout](experiments/drone-that-private-flying-scout/) | [DGX and NAS processing pipeline](experiments/drone-that-private-flying-scout/recommendations.json) · `drone-that-private-flying-scout-r05` | ClusterTHAT, NetworkTHAT, DGX Spark, UGREEN NAS | PROPOSED / unverified | Use a synthetic clip to prove local DGX processing and NAS save/retrieve before live drone capture |
| [drone-that-private-flying-scout](experiments/drone-that-private-flying-scout/) | [Nephew and Automata mission authorization](experiments/drone-that-private-flying-scout/recommendations.json) · `drone-that-private-flying-scout-r06` | Nephew One, Automata, Niece One | PROPOSED / unverified | Run mock mission approval/refusal; show no bypass of onboard safety controls |
| [drone-that-private-flying-scout](experiments/drone-that-private-flying-scout/) | [Navigation and safe docking research](experiments/drone-that-private-flying-scout/recommendations.json) · `drone-that-private-flying-scout-r07` | Drone That, MakeTHAT, Automata | PROPOSED / unverified | Measure positioning error in protected area and test an approved dock without unsafe exposed contacts |
| [drone-that-private-flying-scout](experiments/drone-that-private-flying-scout/) | [Table That and cross-repository acceptance record](experiments/drone-that-private-flying-scout/recommendations.json) · `drone-that-private-flying-scout-r08` | Table That, Imagine That, proposeTHAT, That App Studio | PROPOSED / unverified | Verify full catalog links and tests, then add owner-side physical gate receipts without overwriting history |
| [gods-eye-view](experiments/gods-eye-view/) | [World-watch canvas fit](experiments/gods-eye-view/recommendations.json) · `gods-eye-view-r01` | ACT V5 Grand Canvas, CameraTHAT, MonitorTHAT | PROPOSED / unverified | Verify source license, owner overlap, actual requirements and run bounded approved local test |
| [gods-eye-view](experiments/gods-eye-view/) | [Public-feed freshness and privacy audit](experiments/gods-eye-view/recommendations.json) · `gods-eye-view-r02` | ACT V5 Grand Canvas, CameraTHAT, MonitorTHAT | PROPOSED / unverified | Verify source license, owner overlap, actual requirements and run bounded approved local test |
| [gods-eye-view](experiments/gods-eye-view/) | [Reuse of globe and timeline MicroSlices](experiments/gods-eye-view/recommendations.json) · `gods-eye-view-r03` | ACT V5 Grand Canvas, CameraTHAT, MonitorTHAT | PROPOSED / unverified | Verify source license, owner overlap, actual requirements and run bounded approved local test |
| [heretic](experiments/heretic/) | [Original-versus-modified model benchmark](experiments/heretic/recommendations.json) · `heretic-r01` | Hello Avery Goodman, ClusterTHAT, NetworkTHAT | PROPOSED / unverified | Verify source license, owner overlap, actual requirements and run bounded approved local test |
| [heretic](experiments/heretic/) | [Reliability and behavior regression review](experiments/heretic/recommendations.json) · `heretic-r02` | Hello Avery Goodman, ClusterTHAT, NetworkTHAT | PROPOSED / unverified | Verify source license, owner overlap, actual requirements and run bounded approved local test |
| [heretic](experiments/heretic/) | [Isolated hardware fit and rollback](experiments/heretic/recommendations.json) · `heretic-r03` | Hello Avery Goodman, ClusterTHAT, NetworkTHAT | PROPOSED / unverified | Verify source license, owner overlap, actual requirements and run bounded approved local test |
| [hermes-cua-driver](experiments/hermes-cua-driver/) | [Existing Hermes native computer use](experiments/hermes-cua-driver/recommendations.json) · `hermes-cua-driver-r01` | Hermes, Hello Avery Goodman, Drive My Mac | PROPOSED / unverified | Run read-only doctor on FiveMac |
| [hermes-cua-driver](experiments/hermes-cua-driver/) | [Scoped native desktop actions](experiments/hermes-cua-driver/recommendations.json) · `hermes-cua-driver-r02` | Automata, Approval Engine, ACT V5 | PROPOSED / unverified | Test disposable local application |
| [hermes-cua-driver](experiments/hermes-cua-driver/) | [Computer-use safety and recovery](experiments/hermes-cua-driver/recommendations.json) · `hermes-cua-driver-r03` | Nephew One, Niece One, SkillTHAT | PROPOSED / unverified | Run safe refusal and abort test |
| [hermes-local-model-lineup](experiments/hermes-local-model-lineup/) | [Local Qwen baseline and challenger league](experiments/hermes-local-model-lineup/recommendations.json) · `hermes-local-model-lineup-r01` | Hermes, ModelTHAT, ClusterTHAT | PROPOSED / unverified | Run same-task locally on eligible engines |
| [hermes-local-model-lineup](experiments/hermes-local-model-lineup/) | [Unsloth LoRA QLoRA training lane](experiments/hermes-local-model-lineup/recommendations.json) · `hermes-local-model-lineup-r02` | ModelTHAT, SkillTHAT, DGX Spark | PROPOSED / unverified | Verify one supported small model training pass |
| [hermes-local-model-lineup](experiments/hermes-local-model-lineup/) | [Mac MLX and GGUF options](experiments/hermes-local-model-lineup/recommendations.json) · `hermes-local-model-lineup-r03` | FiveMac, stackTHAT, NetworkTHAT | PROPOSED / unverified | Measure tokens per second, quality and memory |
| [hermes-local-model-lineup](experiments/hermes-local-model-lineup/) | [Local privacy model routing](experiments/hermes-local-model-lineup/recommendations.json) · `hermes-local-model-lineup-r04` | Hello Avery Goodman, Automata, Hermes | PROPOSED / unverified | Verify deny-by-default egress |
| [kitesurf](experiments/kitesurf/) | [Local-only agent browser experiment](experiments/kitesurf/recommendations.json) · `kitesurf-r01` | Hello Avery Goodman, ACT V5 Browser, Nephew One | PROPOSED / unverified | Prove no cloud Workers or private egress |
| [kitesurf](experiments/kitesurf/) | [CDP and page observation](experiments/kitesurf/recommendations.json) · `kitesurf-r02` | Hello Browser, ResearchTHAT, proposeTHAT | PROPOSED / unverified | Compare an original local test page |
| [kitesurf](experiments/kitesurf/) | [Prompt-injection and remote control guard](experiments/kitesurf/recommendations.json) · `kitesurf-r03` | Approval Engine, SkillTHAT, Automata | PROPOSED / unverified | Exercise controlled refusal fixtures |
| [kokonutui](experiments/kokonutui/) | [AI Tool Approval](experiments/kokonutui/recommendations.json) · `kokonutui-r01` | Hello Avery Goodman, Nephew One, Automata, Approval Engine | PROPOSED / unverified | Test a real approved local action and refusal |
| [kokonutui](experiments/kokonutui/) | [AI State Loading](experiments/kokonutui/recommendations.json) · `kokonutui-r02` | ACT V5, Grand Canvas, Niece One | PROPOSED / unverified | Compare live progress states to owner receipts |
| [kokonutui](experiments/kokonutui/) | [AI Context Meter](experiments/kokonutui/recommendations.json) · `kokonutui-r03` | Hermes, ModelTHAT, ACT V5 | PROPOSED / unverified | Bind a real local model usage receipt |
| [kokonutui](experiments/kokonutui/) | [Marking Menu](experiments/kokonutui/recommendations.json) · `kokonutui-r04` | Grand Canvas, Chromatophore, ACT V5 | PROPOSED / unverified | Test five-finger and touch/keyboard focus |
| [kokonutui](experiments/kokonutui/) | [Synced Transcript](experiments/kokonutui/recommendations.json) · `kokonutui-r05` | SaidTHAT, CameraTHAT, ACT V5 | PROPOSED / unverified | Test real locally transcribed sample |
| [kokonutui](experiments/kokonutui/) | [AI Diff Review](experiments/kokonutui/recommendations.json) · `kokonutui-r06` | Nephew One, SkillTHAT, Automata | PROPOSED / unverified | Compare a synthetic verified diff |
| [kokonutui](experiments/kokonutui/) | [AI Inline Citations](experiments/kokonutui/recommendations.json) · `kokonutui-r07` | ResearchTHAT, RecapTHAT, ACT V5 | PROPOSED / unverified | Test link-back to original source |
| [lemo-opuscar](experiments/lemo-opuscar/) | [Cinematic style library](experiments/lemo-opuscar/recommendations.json) · `lemo-opuscar-r01` | Super Fast Look, ACT V5 Creative, MakeTHAT | PROPOSED / unverified | Test a small original film style against existing CSS/GSAP/FFmpeg |
| [lemo-opuscar](experiments/lemo-opuscar/) | [Storyboard and film-direction method](experiments/lemo-opuscar/recommendations.json) · `lemo-opuscar-r02` | SequenceTHAT, VideoTHAT, ResearchTHAT | PROPOSED / unverified | Compare one storyboard's inputs and output against existing owner |
| [lemo-opuscar](experiments/lemo-opuscar/) | [Source-to-video rendering pipeline](experiments/lemo-opuscar/recommendations.json) · `lemo-opuscar-r03` | VideoTHAT, Automata, FiveMac | PROPOSED / unverified | Render a small synthetic clip offline and inspect quality, size and timing |
| [lemo-opuscar](experiments/lemo-opuscar/) | [Offline frame-by-frame creative audition](experiments/lemo-opuscar/recommendations.json) · `lemo-opuscar-r04` | ACT V5 Creative, Super Fast Look, VideoTHAT, MakeTHAT, SequenceTHAT, Automata | PROPOSED / unverified | On qualified FiveMac, produce a 3–5 second synthetic local clip with the approved current FFmpeg/video owner, extract timed frame thumbnails, compare one Lemo style against current owned tools, verify hashes and retain source-only privacy receipts |
| [meshtastic-raven](experiments/meshtastic-raven/) | [Offline LoRa message transport](experiments/meshtastic-raven/recommendations.json) · `meshtastic-raven-r01` | Raven, NetworkTHAT, Automata | PROPOSED / unverified | Prove packet delivery on two owned radios |
| [meshtastic-raven](experiments/meshtastic-raven/) | [Five-node relay recovery](experiments/meshtastic-raven/recommendations.json) · `meshtastic-raven-r02` | Raven, ClusterTHAT, MonitorTHAT | PROPOSED / unverified | Test relay loss and return on verified nodes |
| [meshtastic-raven](experiments/meshtastic-raven/) | [Phone and Mac radio cassette](experiments/meshtastic-raven/recommendations.json) · `meshtastic-raven-r03` | Raven, ACT V5, CameraTHAT | PROPOSED / unverified | Verify local permission and status |
| [meshtastic-raven](experiments/meshtastic-raven/) | [Radio security and identity separation](experiments/meshtastic-raven/recommendations.json) · `meshtastic-raven-r04` | Raven, Approval Engine, SkillTHAT | PROPOSED / unverified | Threat-model forwarding, headers and key rotation |
| [omarchy](experiments/omarchy/) | [Keyboard-driven launcher and window focus](experiments/omarchy/recommendations.json) · `omarchy-r01` | ACT V5, Automata, Chromatophore | PROPOSED / unverified | Test local disposable UI prototype |
| [omarchy](experiments/omarchy/) | [Agent-readable desktop diagnostics](experiments/omarchy/recommendations.json) · `omarchy-r02` | Hello Avery Goodman, Nephew One, MonitorTHAT | PROPOSED / unverified | Compare local diagnostic receipts |
| [omarchy](experiments/omarchy/) | [Theme and command palette patterns](experiments/omarchy/recommendations.json) · `omarchy-r03` | Chromatophore, ACT V5, SkillTHAT | PROPOSED / unverified | Test reduced-motion and keyboard behavior |
| [omarchy](experiments/omarchy/) | [Non-destructive host evaluation](experiments/omarchy/recommendations.json) · `omarchy-r04` | NetworkTHAT, ClusterTHAT, Automata | PROPOSED / unverified | Inspect supported virtual demo only |
| [penclaw-glm-5-3-offensive-cyber](experiments/penclaw-glm-5-3-offensive-cyber/) | [Exact model access and provenance watch](experiments/penclaw-glm-5-3-offensive-cyber/recommendations.json) · `penclaw-glm-5-3-offensive-cyber-r01` | ModelTHAT, secureTHAT, proposeTHAT | PROPOSED / unverified | Recheck official source availability without bypass |
| [penclaw-glm-5-3-offensive-cyber](experiments/penclaw-glm-5-3-offensive-cyber/) | [Safe defensive model comparison](experiments/penclaw-glm-5-3-offensive-cyber/recommendations.json) · `penclaw-glm-5-3-offensive-cyber-r02` | secureTHAT, Daybreak Defense Factory, Hermes | PROPOSED / unverified | Design isolated harmless defensive benchmark |
| [pentest-agent-suite-claude](experiments/pentest-agent-suite-claude/) | [Defensive specialist-agent catalog](experiments/pentest-agent-suite-claude/recommendations.json) · `pentest-agent-suite-claude-r01` | secureTHAT, Daybreak Defense Factory, Nephew One | PROPOSED / unverified | Review agent permissions in an owned test lab |
| [pentest-agent-suite-claude](experiments/pentest-agent-suite-claude/) | [Security workflow and test receipts](experiments/pentest-agent-suite-claude/recommendations.json) · `pentest-agent-suite-claude-r02` | secureTHAT, Automata, SkillTHAT | PROPOSED / unverified | Run read-only synthetic findings comparison |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Offline family knowledge shelf](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r01` | Pocket Spot, ResearchTHAT, Kiwix | PROPOSED / unverified | WAN-disconnect and retrieve exact versioned ZIM article with timestamp |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Offline classroom in a box](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r02` | StudyTHAT, Kolibri, That App Studio | PROPOSED / unverified | Test a complete lesson, quiz, learner progress and restore offline |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Field-service manuals and maps](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r03` | Atlas That, NetworkTHAT, Pocket Spot | PROPOSED / unverified | Survey a technician and time retrieval of a pinned manual/map |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Private cited AI answering](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r04` | ClusterTHAT, DGX Spark, Nephew One | PROPOSED / unverified | Prove adapter authorization, retrieval quality, citation provenance and no cloud egress |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Secure x86 deployment boundary](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r05` | NetworkTHAT, BuildTHAT, MonitorTHAT | PROPOSED / unverified | Inspect pinned installer and Docker socket permissions; test disposable supported x86 host then optional NAS VM compatibility |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Protected offline library recovery](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r06` | UGREEN NAS, GitMore, MonitorTHAT | PROPOSED / unverified | Restore snapshots in a disposable host and compare file hashes and content opening |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Authenticated LAN-only browsing](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r07` | Briefcase, NetworkTHAT, Approval Engine | PROPOSED / unverified | Test access control/firewall/no public ports with network traces |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Offline studio manuals and skill index](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r08` | handbookTHAT, AI Skills Library, proposeTHAT | PROPOSED / unverified | Air-gap read one pinned skill and handbook page with source hash |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Truth and freshness labels](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r09` | Architecture of Truth, ResearchTHAT, Determine That | PROPOSED / unverified | Seed stale and accurate sources; check 10 reference responses for correct freshness/uncertainty labels |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Reviewed update and rollback window](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r10` | ScheduleThat, MonitorTHAT, Automata | PROPOSED / unverified | Simulate download corruption and verify automatic refusal; no unapproved external sync |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Measured outage rehearsal](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r11` | NetworkTHAT, ClusterTHAT, Paid In Full | PROPOSED / unverified | Unplug upstream WAN only on authorized test VLAN; document user-visible results and rollback |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Small-organization reference packs](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r12` | Ready Play Venture Mode, Pocket Spot, StudyTHAT | PROPOSED / unverified | Interview potential user; verify licenses and run bounded pilot without patient data or treatment claims |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Accessible multilingual learning](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r13` | StudyTHAT, ExplainThat, Niece One | PROPOSED / unverified | Verify local rights, rendering, accessibility and learner feedback |
| [project-nomad-offline-knowledge](experiments/project-nomad-offline-knowledge/) | [Offline THAT capability catalog](experiments/project-nomad-offline-knowledge/recommendations.json) · `project-nomad-offline-knowledge-r14` | That App Studio, skillTHAT, proposeTHAT | PROPOSED / unverified | Build read-only export and check keyword/relationship search offline |
| [qwen3-8-27b-ultimate-heretic-agi-neo](experiments/qwen3-8-27b-ultimate-heretic-agi-neo/) | [Q4 versus Q5 local benchmark](experiments/qwen3-8-27b-ultimate-heretic-agi-neo/recommendations.json) · `qwen3-8-27b-ultimate-heretic-agi-neo-r01` | FiveMac, Hermes, ModelTHAT | PROPOSED / unverified | Measure same prompts locally with memory and time receipts |
| [qwen3-8-27b-ultimate-heretic-agi-neo](experiments/qwen3-8-27b-ultimate-heretic-agi-neo/) | [Tool-calling and reasoning challenge](experiments/qwen3-8-27b-ultimate-heretic-agi-neo/recommendations.json) · `qwen3-8-27b-ultimate-heretic-agi-neo-r02` | Hermes, Nephew One, Automata | PROPOSED / unverified | Run owned 24-tool schema evaluation |
| [qwen3-8-27b-ultimate-heretic-agi-neo](experiments/qwen3-8-27b-ultimate-heretic-agi-neo/) | [Training checkpoint eligibility](experiments/qwen3-8-27b-ultimate-heretic-agi-neo/recommendations.json) · `qwen3-8-27b-ultimate-heretic-agi-neo-r03` | ModelTHAT, SkillTHAT, Unsloth | PROPOSED / unverified | Verify actual source checkpoint and LoRA compatibility |
| [qwenputer](experiments/qwenputer/) | [RISC-V computer inside model](experiments/qwenputer/recommendations.json) · `qwenputer-r01` | Language Pie, Optimus Instant Baby, Automata | PROPOSED / unverified | Compare arithmetic to native deterministic code |
| [qwenputer](experiments/qwenputer/) | [In-weight memory and filesystem concepts](experiments/qwenputer/recommendations.json) · `qwenputer-r02` | Historia, ModelTHAT, Nephew One | PROPOSED / unverified | Test controlled persistence/expiry |
| [qwenputer](experiments/qwenputer/) | [QwenFX internal coding workflow](experiments/qwenputer/recommendations.json) · `qwenputer-r03` | Hermes, SkillTHAT, Nephew One | PROPOSED / unverified | Audit isolated source and executable effects |
| [rag-anything](experiments/rag-anything/) | [Diagram and image-aware retrieval](experiments/rag-anything/recommendations.json) · `rag-anything-r01` | ResearchTHAT, StudyTHAT, Standard RAG Stack | PROPOSED / unverified | Compare figure questions against existing RAG |
| [rag-anything](experiments/rag-anything/) | [Table and equation preservation](experiments/rag-anything/recommendations.json) · `rag-anything-r02` | IngredientTHAT, TableTHAT, StudyTHAT | PROPOSED / unverified | Benchmark an original synthetic PDF |
| [rag-anything](experiments/rag-anything/) | [LightRAG-compatible multimodal parser](experiments/rag-anything/recommendations.json) · `rag-anything-r03` | LightRAG, WordPress Knowledge OS, Qdrant | PROPOSED / unverified | Inspect index and deduplication behavior |
| [reverse-engineer-anything-rea](experiments/reverse-engineer-anything-rea/) | [Authorized binary behavior study](experiments/reverse-engineer-anything-rea/recommendations.json) · `reverse-engineer-anything-rea-r01` | ExtractTHAT, DNAThat, SkillTHAT | PROPOSED / unverified | Analyze self-written executable only |
| [reverse-engineer-anything-rea](experiments/reverse-engineer-anything-rea/) | [Agent-assisted compatibility research](experiments/reverse-engineer-anything-rea/recommendations.json) · `reverse-engineer-anything-rea-r02` | Automata, StubTHAT, proposeTHAT | PROPOSED / unverified | Audit source and test consent boundaries |
| [ruflo-hermes-fusion](experiments/ruflo-hermes-fusion/) | [Pinned Ruflo integration](experiments/ruflo-hermes-fusion/recommendations.json) · `ruflo-hermes-fusion-r01` | Nephew One, Automata, SkillTHAT | PROPOSED / unverified | Compare exact installed and pinned runtime |
| [ruflo-hermes-fusion](experiments/ruflo-hermes-fusion/) | [Selective multi-agent federation](experiments/ruflo-hermes-fusion/recommendations.json) · `ruflo-hermes-fusion-r02` | ClusterTHAT, Hello Avery Goodman, Automata | PROPOSED / unverified | Test isolated independent jobs |
| [ruflo-hermes-fusion](experiments/ruflo-hermes-fusion/) | [Test generation and workflow modules](experiments/ruflo-hermes-fusion/recommendations.json) · `ruflo-hermes-fusion-r03` | SkillTHAT, Nephew One, Niece One | PROPOSED / unverified | Run synthetic test workflow without global config |
| [rust-anything](experiments/rust-anything/) | [Behavior capture and replay](experiments/rust-anything/recommendations.json) · `rust-anything-r01` | SliceTHAT, StubTHAT, SkillTHAT | PROPOSED / unverified | Record deterministic input and edge cases |
| [rust-anything](experiments/rust-anything/) | [Rust micro-slice compatibility bridges](experiments/rust-anything/recommendations.json) · `rust-anything-r02` | Language Pie, Automata, ACT V5 | PROPOSED / unverified | Compile one isolated port and compare outputs |
| [rust-anything](experiments/rust-anything/) | [Before-and-after benchmarks](experiments/rust-anything/recommendations.json) · `rust-anything-r03` | MonitorTHAT, ClusterTHAT, proposeTHAT | PROPOSED / unverified | Measure memory and latency on exact qualified machine |

[Machine-readable recommendations](inventory/recommendations.json) · [Full discovery inventory](inventory/experiments.json)

Generated from all `experiments/*/recommendations.json`; do not manually edit index rows. A missing or unlinked child makes inventory verification fail.
<!-- PROPOSETHAT-RECOMMENDATIONS:END -->
