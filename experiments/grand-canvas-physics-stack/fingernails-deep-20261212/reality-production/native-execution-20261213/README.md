# Actual machinery operated — December 13, 2026

This dated continuation records real work under the original DREAM MACHINE reality-production plan. The original room, original ONE Studio and existing MakeWAY factory remain the owners. These are actual native engine results; the complete reality system is still under construction.

## What now exists

| Work | Actual outcome | Evidence |
| --- | --- | --- |
| Original room | Recovered editable Blender source and original room application; layout, abyss, maps and existing controls preserved | [Preservation record](Preservation/source-preservation.json) |
| Avery | Original engineering GLB rendered by Blender 4.3.2/Cycles CPU at 1280×720, 128 samples; separate Blender readback | [Avery source and actual image, PR19](https://github.com/marvelousempire/action-figure-avery-goodman/pull/19) |
| Professional asset | Original CC0 SheenChair with textures/license received; actual Cycles image and native project read back | [Asset source](Professional-Asset/source-receipt.json), [import audit](Professional-Asset/import-audit.json) |
| Native window | Real hinged glass, native cloth curtain and paper, one prescribed force linked to window opening, native light and contact | [Actual run](Room/native-render-receipt.json) |
| Gravity | One-metre vacuum drop executed by Blender's original rigid-body machinery; four declared comparisons pass | [Reference and measured result](Gravity/receipt.json) |
| ONE Studio | Existing Evidence page receives completed native Avery, gravity and window runs, records them, measures images and exports actual projects | [Receiver source and verification](ONE-Studio/README.md) |
| MakeWAY + makeTHAT | Original factory source cohort now includes makeTHAT and missing production owners while preserving original pins and build roles | [MakeWAY PR48](https://github.com/marvelousempire/makeWAY/pull/48) |
| Full Fat Book | Original composer and reader extended with Part 25 and five sequential work cards; earlier 133 chapter objects preserved | See complete delivery and its preservation report |

The final raw room renders are 1280×800 at 128 samples. A ten-second recording contains41 actual native rendered samples, held between samples. It is an offline render of computed motion; it does not establish a real-time interactive engine. The OIDN section below records separately operated image cleanup and retains the raw inputs.

## What the window proves

The opening control is one native scene owner. It rotates the hinged pane and sets a prescribed force field used by both the curtain and loose paper. All 240 time steps are recorded. Closing the pane removes that input; cloth momentum continues to settle.

Matched zero-force and driven runs use the same source, geometry, masses, time steps and camera. The maximum pointwise separation between driven and zero-force runs is about20.52 cm for the curtain and 8.01 mm for the paper. Declared numerical sanity checks pass: attachment drift, edge-length change, sampled collision distance, closed-start drift, curtain bounds and the separate brass gravity specimen staying on the table. An independent Blender process reopened the saved project, cleared the unbaked cloth caches and recomputed the sequence. Its positions agreed within 0.852 micrometres against 81 exported samples rounded to six decimal places. That comparison is a numerical replay check, not a physical measurement.

These checks address a real defect: an earlier cloth setup collapsed even without wind. Raising quality alone did not repair it. The original solver's damping setup was corrected and both zero/driven cases repeated. Another rejected run allowed the global field to affect the brass specimen; its wind weight is now explicitly zero. [Repair and rejected evidence](Room/PHYSICS-REPAIR.md) remain visible.

The native field strength is a Blender input, not metres per second. No fluid solver computes room airflow. Material values are declared experimental inputs, not measured cloth specimens. Sampled vertex checks do not prove continuous collision or full self-contact correctness. Dust, temperature, humidity, spatial sound and Avery dynamics are not commissioned by this run.

## A bounded physical reference

The vacuum drop uses gravity 9.80665 m/s², one metre of fall, 240 samples per second and five solver substeps. The analytic contact time is 0.451601 s; the first near-contact sample is 0.454167 s, a 0.568% difference with one-frame sampling uncertainty. The gravity-extrapolated inbound-speed comparison differs by 0.0923%. It uses finite differences before contact and gravity extrapolation; it is not a directly observed instantaneous impact speed. Penetration and settled-height checks also pass.

This is useful evidence for that bounded gravity/contact specimen. It does not qualify real restitution, cloth, airflow, material constants or a whole room. The original plan's broader convergence and reference work remains open.

## Original owner receiving

ONE Studio has an additive native-result receiver in its existing Evidence page. All 17 original embedded owner scripts remain unchanged. It validates actual file hashes and cross-file relationships, can record results in the original journal, sends the selected PNG to the original pixel reader and downloads each native project byte-for-byte. It also recomputes the gravity comparisons from the 481 actual samples and the curtain/paper control differences from recorded native geometry.

The browser receives completed results. It does not launch Blender, acquire a remote device, attest to independent SAH measurements or grant founder acceptance. The professional chair remains a separately received production specimen rather than an admitted fourth receiver kind. Current tests and exact entry hashes are in [the delivery receipt](ONE-Studio/delivery-receipt.json).

SAH producer records use the original upstream benchmark schema. They contain actual process elapsed times and source/result fingerprints. They have been schema-checked but not ingested or independently measured by a running SAH installation. One run does not establish a performance ranking. No language winner is assigned from an unrelated microbenchmark.

The original MakeWAY factory retains all 26 prior owner pins and 12 build roles. Four missing source owners bring the cohort to 30; makeTHAT owns creation jobs/results/review, ModelThat owns modeling recipes, 3DTHAT remains the mill and StackTHAT remains composition. The updated factory tests pass. Full manufacturing correctly holds because the complete source cohort and Rust toolchain are not received here. Source reconciliation is not a fabricated build.

## Reproduce the bounded native room run

The complete delivery contains the exact original `Personal-Reality-Room.blend`, these operators, native projects and all raw results. The recorded run used Blender 4.3.2. From the unpacked complete kit root, first enter `Native/Room`, which contains both the unchanged original room and the operator. A different Blender build requires its own receiving evidence:

```bash
cd Native/Room
blender -b Personal-Reality-Room.blend --threads 4 --python-exit-code 1 --python commission-window.py -- --out new-window-run --wind-strength 20 --quality 12 --width 1280 --samples 128 --render-frames 1,120, 240
```

For the control, use a new output directory with `--wind-strength 0 --no-render`. Never overwrite earlier evidence. Saved cloth caches are unbaked: recompute consecutive frames from 1 before rendering a later frame. Arbitrary native scrubbing is not qualified. The recorded Linux command and exact runtime are attached; Mac/DGX behavior must be witnessed separately.

The original source files and native results are preserved, so a failed candidate can be detached without replacing room identity, map controls or personal notes. No second room runtime, asset catalog, installer, scheduler or numbered Avery edition is introduced.


## Actual image cleanup through original OIDN machinery

The received official Intel Open Image Denoise CPU build was extracted into an isolated folder and operated. The exact upstream artifact is from commit `068e16958ed41a39f82ecd266a6353aa251352c4`, workflow run 47389147414, artifact 15868878464. Its executable reports version 2.5.2. This is an upstream CI candidate; the separately discovered stable 2.5.1 release was not the downloaded binary. Four selected upstream self-test cases passed 162 assertions; this is a bounded CPU check, not the complete upstream test matrix.

The actual original program processed all **three 1280×800 stills** and **41 native 640×400 motion samples**. Total native denoiser process time was 4.15 seconds for the stills and 11.94 seconds for the motion samples. Input conversion roundtripped every source RGB byte exactly; alpha was retained. Actual loaded native libraries, source and output hashes, process logs, floating-point outputs and independent readback are preserved.

**Actual open-window frame after OIDN:**

![Original native room render after original OIDN CPU denoising](Media/window-120-oidn.png)

**The exact raw Cycles input remains available:**

![Unchanged raw Cycles input](Media/window-120-raw.png)

This route uses the program's documented RT filter with CPU, high quality, LDR and sRGB options. It processes the already displayed native image after Blender's AgX transform. No albedo or normal guide was available or invented. Colour-only denoising can smooth real detail and introduce bias; a less noisy image is not a photometric-accuracy measurement. Scene-linear rendering with genuine guide passes remains a separate production improvement.

The native geometry, material settings, window force, recorded motion and original raw images remain unchanged. Per-image filtering does not establish temporal denoising quality. The new ten-second film holds actual processed samples between timestamps, contains no invented intermediate motion and has no audio. It is not a target-device real-time performance demonstration.

[Dependency source](OIDN/source-receiving.json) · [Actual still operations](OIDN/window-hero/receipt.json) · [Actual motion operations](OIDN/window-motion/receipt.json) · [Video timing](OIDN/window-motion/video-receipt.json).

## Actual professional asset specimen

![Original received SheenChair Mango specimen rendered in Cycles](Media/SheenChair-Mango-Cycles.png)

The original CC0 model by Eric Chadwick for Wayfair was received from the pinned Khronos sample source with its original textures, material variants and license. This specimen demonstrates professional-asset receiving and native rendering. It has not replaced the room's furniture. Blender's material translation and the unmatched reference lighting remain explicit limits; no calibrated optical or mechanical material claim follows from this picture.

The rendered Mango specimen is visibly paler than the source reference under unmatched lighting. The unused Peacock variant includes an explicitly nonphysical metalness workaround in its source. Blender retains the baked occlusion texture for re-export but does not apply it to this shading route. [The actual visual review](Professional-Asset/visual-review.json) keeps appearance acceptance open.

## What remains

The next target-dependent work is to receive the exact composition through the existing installed owners on the actual Mac/DGX, run the original factory, and have SAH capture those runs. There is no authenticated target execution route available in this workspace. Canonical Gitea receiving is also unverified. Source pull requests are open review branches, not merged or installed releases.

Continue professional room assets and measured optical/physical materials, true shared airflow and its reference cases, spatial audio, thermal/moisture/particle behavior, Avery hair/tissue/contact, real ACT/Oh Negative presentation, live Breadboard replacement, persistence and founder experience. [The 18-card progress ledger](execution-progress.json) distinguishes every completed subset from its remaining acceptance work. Formal whole-room levels 3–7 remain unearned.

The user authorized execution in this conversation. The generated MakeWAY order remains an unchanged historical planning artifact; this observation records the subsequent authorized work. Its old authorization and next-step labels must not be mistaken for the current outcome authorization or for proof of an Automata dispatch.
