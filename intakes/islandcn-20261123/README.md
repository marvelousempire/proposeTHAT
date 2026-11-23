# ProposeTHAT intake — islandcn / Dynamic Island style React component
Date: 2026-11-23
Stage: RESEARCH / PROPOSED, NOT APPROVED FOR INSTALLATION

## Identity and source
- Official upstream: https://github.com/opencoredev/islandcn
- Project: islandcn, MIT licensed TypeScript / React + shadcn editable source component
- Website: https://islandcn.dev
- Source release and exact commit: PIN DURING APPROVED SANDBOX INTAKE, no arbitrary latest installer
- Agent skill: upstream skills/islandcn; inspect before incorporating into SkillTHAT

## Verifiable functionality
Four modes: idle, compact, split and expanded. Activity state stack, spring transitions, timers, now-playing, upload, recording, incoming call, ETA, nearby transfer and battery. Includes accessible reduced-motion controls and activity labels. Its core shadcn install command is documented as `npx shadcn@latest add https://islandcn.dev/r/island-core.json`, but DO NOT RUN until approved and dependency behavior inspected. Source comparison recordings omitted from upstream repo, one related test skipped.

## Current owner comparison
- ACT V5 Grand Canvas owns whole-screen layout, stable canvas and contextual rail transitions. The island is a *small secondary activity display*, not a new canvas, embedded page or substitute navigation.
- CameraTHAT/SeeTHAT/HearTHAT, SaidTHAT, UploadTHAT, SequenceTHAT and HELLO/Nephew/Niece own underlying activities. UI events must originate in their existing event/state contracts.
- Super Fast Look governs styling/motion and Apple-style corner/physics guidelines, with appropriate accessibility.
- StackTHAT and SkillTHAT decide reuse and installation; ProposeTHAT records research; Automata controls protected runtime changes.
- Do not assume every existing module is React. Compare actual ACT V5 rendered host and possible React/vanilla adapter before choosing implementation. No port unless owners prove it needed.
- Related upstream https://github.com/designxdevelop/islandcn-vanilla is independently maintained and may help non-React compatibility; verify provenance/license separately.

## Separately testable proposed recommendations
- islandcn-r01: Display actual CameraTHAT and SaidTHAT progress without interrupting Grand Canvas; measured events only; fail when fake data or wrong app state.
- islandcn-r02: Split two live owner-approved activities with readable labels and no overlapping rails.
- islandcn-r03: Reduce-motion, keyboard, screen-reader and narrow iPhone viewport acceptance.
- islandcn-r04: Compare source spring motion and native Grand Canvas geometry under Super Fast Look without Apple trademarks/assets.
- islandcn-r05: Provide optional SkillTHAT-compatible agent setup after inspect/diff, not a global command that modifies agent config.

## Safety and delivery
This message is a research discovery, not an installation approval. Do not fetch/run upstream installers, mutate ACT V5, or distribute Apple branding in response. When approved, run canonical ProposeTHAT v1.3 approval-to-acceptance flow automatically: inspect Gitea/local and existing tools first; pin SHA and license; prove a real sandbox (Starter Box directory does not qualify); stage safe source and tests; compare installed stack; run Language Pie on any new custom workload; deliver owner PRs, local acceptance and rollback receipts; keep Paid In Full open until actual integration works. Do not claim a documented integration is installed.

## Source
https://github.com/opencoredev/islandcn — project README and MIT license, verified via public repository search 2026-11-23.
