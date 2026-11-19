# awesome-gamedev-agent-skills — proposeTHAT intake
Upstream: https://github.com/gamedev-skills/awesome-gamedev-agent-skills

**What:** publisher advertises 79 game-development agent skills, routed by game engine and task, across 12 engines including Unity, Unreal, Godot, Roblox, three.js, Phaser, PixiJS and Bevy. Publisher claims 366 test prompts with 98.7% skill-choice accuracy and 10/12 toolchain checks. These are publisher claims, not our measurements. Apache-2.0 per upstream, exact version/license not yet pinned.

## Existing owner check
- **gameTHAT:** existing stubTHAT cascade for build-game workflow, RailwayTHAT/SequenceTHAT, retained Grand Canvas game component.
- **ROMTHAT:** accepted NES emulator/library authority; do not replace or run untrusted ROMs.
- **SkillTHAT / AI Skills Library:** canonical skill lifecycle, trust, syntax, installs; ingest selected skills only through this owner.
- **ACT V5/Automata Grand Canvas:** persistent game canvas and rails; not a new disconnected game builder shell.
- **stackTHAT / NetworkTHAT / ClusterTHAT:** actual engine/toolchain installs, FiveMac/DGX/custom models; verify on owner hardware before claiming execution.

## Distinct value to evaluate
1. Small cross-engine selector/router rather than loading dozens of unrelated skills.
2. Version-pinned engine recipes and runnable game examples.
3. Coherent art-direction and asset-family workflow.
4. Cross-engine mechanics: character movement, procedural generation, shaders, save systems, level layout, game AI.
5. A stable skill format and upstream validator test suite.

## Exact boundaries
Do not run `npx skills add ...` globally at intake: it can write to agent skill directories. Never duplicate the complete 79-skill pack into the AI Skills Library; preserve attribution and review source licenses. Compare against existing gameTHAT and SkillTHAT first. Do not treat downloaded skills as tested engines, or a CLI install as working ACT V5 game UI. Use local synthetic games/fixtures before opening someone else's project.

## FiveMac / DGX / Cluster
FiveMac M5 Max with 128GB and Apple Metal is a plausible primary GUI build/test node. DGX may help isolated generative art/model workloads when existing protected runtime capacity qualifies. ClusterTHAT may parallelize asset jobs and engine builds; it does not magically combine M5 and GB10 graphics memory or qualify Unity/Unreal/Roblox installations.

## Approval path
Pin exact upstream commit → compare current gameTHAT/SKillTHAT skill catalogue → run read-only upstream validator in isolated checkout → choose two or three non-duplicated skills → test in one legitimately installed engine on FiveMac → compare outputs, broken builds and latency against existing workflow → present via actual owner-qualified ACT V5 receiving.

## Research-only commands
```sh
make check
make test
make status
make go
make stop
```
The first two validate research metadata only. `make go` is HOLD pending verified installation and owner-authorized test.
