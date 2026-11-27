# proposeTHAT — Grand Canvas physics ecosystem review (2026-11-20)

**Decision: ADAPT existing ACT V5 motion + TEST Rapier 3D first; RESEARCH NASA Trick and NVIDIA Newton/Isaac Lab separately.** This is a source-based preliminary proposal, not an installed benchmark, FiveMac proof, or complete stackTHAT inventory audit.

## Verified internal evidence
- ACT V5 `handbook/23-physics-behavior-doctrine.md`: spring response, damping, concentric corners and rubber-band physics; doctrine, not character physics.
- ACT V5 `handbook/38-interaction-sensing-materials-and-physics.md`: material surfaces, haptics, skin/rubber/sand/water and NASA virtual-texture inspiration; explicitly distinguishes unproved slices.
- ACT V5 `runtime/web/physics-calculations.mjs`: real source for bounded motion calculations with kinetic/potential energy, velocity and settling samples, calling a compiled motion kernel. Do not claim full rig simulation.
- ACT V5 `runtime/motion/src/physical.rs`, `runtime/physical-motion.v1.json`: existing physical-motion source.
- stackTHAT `data/named-stacks.v1.json`: 3D world/visual-positioning candidate `nephew-one-3d-vps` with 16 components, status source-candidate/not-installed. Full stack capability catalog not yet content-audited.
- proposeTHAT `docs/RESEARCH-AND-PROVING-ENGINE-V2.md`: 13-section source/evidence/benchmark/hardware comparison protocol.

## External candidates (primary public sources)
1. **Rapier 3D** (https://rapier.rs/docs/) — Apache-2.0, Rust core, JavaScript/WebAssembly bindings, rigid bodies, joints, contacts, sensors, optional deterministic operation. **Best initial Grand Canvas in-browser joint simulation candidate**; compare actual frame timing, determinism and integration with existing ACT motion.
2. **Jolt Physics** (https://github.com/jrouwe/JoltPhysics) — MIT; C++ with browser ports, strong rigid-body and joint alternative. Test if Rapier misses performance or constraints.
3. **NASA Trick** (https://github.com/nasa/trick) — NASA open-source simulation *framework* for simulation execution, scheduling, data recording, model integration. NASA Open Source Agreement 1.3 requires license review. **Not a drop-in browser game physics engine**. Research whether it was the founder's earlier NASA project; do not assert identity.
4. **NVIDIA Newton / Isaac Lab** (https://docs.nvidia.com/isaaclab/isaac-lab/installation) — potential advanced GPU training and robotics simulation on DGX Spark with ARM64/CUDA constraints; test compatibility first. Isaac Sim full renderer has substantially heavier hardware requirements than headless Newton and may not be suitable for FiveMac or current Spark installation.
5. **Three.js** (https://threejs.org/manual/pages/physics.html) — visualization and browser presentation; physics supplied by Rapier/Jolt/etc., not Three.js alone.

## Hardware plan
- **FiveMac (M5 Max, 128 GB unified memory)**: proposed local Grand Canvas render, interaction, browser WebAssembly Rapier, Blender-style authoring where supported; measure, don't presume frame rate.
- **DGX Spark (GB10, 128 GB unified memory)**: proposed headless parallel simulations or Isaac Lab/Newton experimentation only after exact ARM64/CUDA/driver support and live device receipt; do not assume RTX Isaac Sim workstation support.
- **UGREEN NAS**: proposed versioned assets, physics recordings and provenance; network mount and throughput require live checks.
- **ClusterTHAT / NetworkTHAT / MonitorTHAT**: worker orchestration, transport and health only if existing owner contracts prove actual operation.

## Founder use case and acceptance
Build one Avery Goodman Eye-enabled elbow joint. Load Rig & Rail part geometry and ConnectTHAT connector references (missing data remain unresolved), assign IngredientTHAT/RecipeTHAT virtual material, apply gravity, hinge, spring/damper, collision and contact sensor. Present interactive controls in ACT V5 Grand Canvas and record reproducible input/output traces. Distinguish visual/fictional material properties from measured real-world properties. Run same test on FiveMac and optionally Spark; report p50/p95 step time, render FPS, energy drift, constraint error, reproducibility and export success.

## Next work / status
This proposal is **RESEARCH / TEST** only. No candidate installed, no source merged to ACT V5, no FiveMac runtime acceptance, no performance benchmark, no NASA project identification proven. Follow proposeTHAT's 13-section v2 record schema and test/receipt gates before promoting any engine. Do not replace the existing ACT V5 UI motion kernel with character dynamics; integrate as a separate simulation layer.
