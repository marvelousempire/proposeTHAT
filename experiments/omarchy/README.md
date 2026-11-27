# Omarchy — Arch/Hyprland agent-first Linux
Primary source: https://github.com/omacom/omarchy
Installer: https://github.com/omacom/omarchy-iso
Product/site: https://omarchy.org/

**Decision: STUDY selective UI/agent workflow; DO NOT install on the production FiveMac or custom DGX Spark.**

Omarchy is a complete, opinionated Arch Linux / Hyprland desktop with tiling window management, themes, developer tooling and agent-friendly environment/skills. The current official site advertises 4.5.0 with preliminary ARM64 support for **DGX Spark and NVIDIA N1X**. It advertises native Omarchy M installation only for **M1/M2/M3 and Neo**; current **M5 Max** is not an advertised supported native installation target. A Mac VM or web demo is a safer first look.

## Critical installation hazard
The upstream `omarchy-iso` README says the installer writes a compressed Btrfs filesystem image using `zstdcat | dd` to the selected installation destination. This is a **system/disk replacement operation**, not a normal package install. Omarchy cannot be installed into a production CUDA/Ubuntu-based DGX Spark without risking its custom kernel, CUDA/vLLM/GB10 configuration, protected Qwen/Hermes services, filesystem and networking. Do not fetch/run the install script, boot the installer or write an ISO to a user's disk during this experiment.

## What can be reused without replacing the OS
- Agent-first device management, diagnostic hooks, crash-to-agent handoff, skills and plugin catalog.
- Consistent keyboard-focused UI, tiling, accessible focus/command launcher and theme system.
- Developer toolchain choices, provisioning patterns and dry-run/inventory philosophy.
- Genuine read-only demo exploration and isolated desktop settings tests.

## Cross-ecosystem comparison
Our stack already provides Automata front/back architecture, ACT V5 Stage and rails, Hello/Hermes/OpenClaw, SkillTHAT, MakeTHAT, stackTHAT, NetworkTHAT/YouSirJuan/ClusterTHAT, private Gitea and customized Metal/CUDA inference. Omarchy contributes an opinionated integrated Linux *desktop* experience, but no direct evidence that it improves our Qwen inference, cross-machine pooling, privacy or hardware utilization. A desktop installer is not a ClusterTHAT improvement.

## Test strategy
Read source/release pinned docs; compare actual installed custom DGX OS and Mac runtime; use official hosted demo or a disposable VM/spare machine, respecting independent VM support; test keyboard navigation, agent diagnostics, plugin boundaries and theme configuration on synthetic fixtures; compare to ACT V5 without copying its entire shell. Keep production machines untouched.

## Research-only commands
```sh
make check
make test
make status
make go
make stop
```
`make go` refuses deliberately. No package installation, VM provisioning, disk writes or host probes are performed.
