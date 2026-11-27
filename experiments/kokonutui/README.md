# Kokonut UI — design and interaction research intake

Screenshot supplied by operator: Instagram Reel showing `kokonut-labs/kokonutui`, captioned "UI and Motion". The image establishes the intended source identity, not the installed version, exact package dependencies or fitness for ACT V5.

**Primary source:** https://github.com/kokonut-labs/kokonutui
**Docs:** https://kokonutui.com/docs
**License:** MIT in upstream LICENSE. Pin the exact commit and verify individual source and dependency terms before importing.

## What it does
Kokonut UI is an open-source React component registry built with Tailwind CSS v4, shadcn/ui and Motion. It includes 100+ components; the current site advertises 116. Categories: AI, cards, inputs, buttons, navigation, media, texts and backgrounds. Its agents setup offers shadcn MCP and commands that alter the project, install dependencies and can add agent rules. **Don't run registry setup or install commands against an owner repository during research.**

## Two-way whole-ecosystem comparison
- **Kokonut advantage to test:** AI-specific user controls (tool approval, diffs, context meters, loading/steps, citations, model selection), micro-interactions (magnet/hold/slide), drawers, marking menu, media timeline widgets and prebuilt Motion treatments.
- **Our established strengths:** persistent ACT V5/Automata Stage, contextual rails and Return; Chromatophore and Morph Law for consistent organic visual behavior; Super Fast Look for self-contained HTML/CSS, Bone Fast Look and our existing component owners; SkillTHAT/RULETHAT for policy; private inference and verified owner-bound actions.
- **Overlap:** React/animation and reusable controls; swapping in every Kokonut component wholesale could duplicate primitives and break canvas identity/Apple touch physics.
- **Best first samples:** AI Tool Approval, AI State Loading, AI Context Meter, Marking Menu, Synced Transcript. Evaluate exact props, dependencies, mobile gestures, accessible keyboard/voice and reduced-motion before adopting any.
- **Ownership:** ACT V5 maintains screen/rails; MakeTHAT/stackTHAT own eligible components and dependency decisions; SkillTHAT/AI Skills Library owns reusable skills; approved owner chooses an isolated component, not a new design authority.

## Privacy and deployment requirements
No external LLM/hosted agent, third-party telemetry of prompts, sessions or screenshots, cloud-runtime dependency, remote MCP process, external CDP or default CDN. Browser visits to deliberately chosen public websites are a separate, user-authorized action. Inspect bundle and network requests. Lock dependencies and serve assets locally. Run isolated React fixture before any owner application install. A React component doesn't require calling Claude simply because its docs mention agent installation.

## Commands
```sh
make check
make test
make status
make go
make stop
```
`check` and `test` only validate research records; `go` is HOLD until source pin, license, effects review, owner-approved local sandbox and actual component test.
