# proposeTHAT

**Purpose:** Private-first research and development workspace for evaluating outside technology against the complete THAT ecosystem, keeping each experiment isolated, reproducible, and independently provable.

**Research workflow:** [SkillTHAT Technology Research, Comparison & Proving PR #44](https://github.com/marvelousempire/skillTHAT/pull/44) and [AI Skills Library PR #165](https://github.com/marvelousempire/ai-skills-library/pull/165). Both are pending review; their existence does not mean an executable integration has been installed.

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

## Drafted experiments (2026-11-23)

These folders were added by ClusterThat against this thin Gitea copy of proposeTHAT. They follow the fuller GitHub `marvelousempire/proposeTHAT` experiment template (Makefile + recommendations.json as well as README, manifest, and review). They are HOLD: not installed, not tested. A later import of GitHub `main` should carry or replay them; do not force-push this work away.

| Slug | Decision (HOLD) |
|---|---|
| [experiments/mlx-tune-0-6-0](experiments/mlx-tune-0-6-0/) | FiveMac bleeding bake-off; not the stable Unsloth MLX track |
| [experiments/meep-squared-spark](experiments/meep-squared-spark/) | Spark-only side quest; not dual-track doctrine |
| [experiments/unsloth-studio-mac-mlx-gap](experiments/unsloth-studio-mac-mlx-gap/) | Public "coming soon" wording is stale; FiveMac UI training still unproven |

Parent fleet recipe: https://gitmore.app/boss/clusterthat (handbook/unsloth-finetune-recipe.md, filed the same day).


## Inkling 2 Mini local trial (2026-11-27)

[Inkling 2 Mini](experiments/inkling-2-mini/) advances the existing weekly-six proposal into an authorized FiveMac trial. The direct MLX candidate passed bounded arithmetic, grounded JSON, code and tool-format comparisons against Qwen. Persistent ClusterTHAT/Pineal receiving and DGX inference remain held by capacity; see its current native receipt.
