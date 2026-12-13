# Native room cloth commissioning repair

The original room and Blender's own cloth engine are retained. The accepted numerical experiment uses one window controller and one prescribed WIND field for the curtain and loose paper. The brass object remains the original separate gravity/contact reference; its rigid-body WIND weight is explicitly zero. This is an operational native experiment, not calibrated cloth, measured wind, CFD, two-way air coupling, or full physical reality qualification.

## What failed and what changed

The original spring damping of 8 and bending damping of 2 caused upward curtain collapse even at zero wind. In an independent native-cloth test with no collisions or wind, the defect reproduced. Reducing spring damping to 0.05 and bending damping to 0.01 kept the hanging curtain stable. Raising solver steps alone did not repair the original configuration. The small vertex masses are supported by this Blender build and were read back; no silent mass clamp explained the defect.

The 0.6-unit field produced only about 6.6 mm of curtain motion. A declared 20-unit field gives visible, bounded motion. These are Blender field units, not metres per second. At this setting the global field also pushed the brass rigid body off its table. That unintended coupling was rejected and retained. The final setup explicitly limits this field's commissioning scope to curtain and paper; it does not invent a physical wind model for the brass sphere.

The source now records pin movement, rest-edge ratios, vertex speed and signed vertex-to-collider distance every frame. Numerical gates reject excessive distortion, pin movement, penetration, closed-window drift, upward curtain collapse and a displaced brass reference. All failed or superseded outputs remain available; ASSESSMENT.json files flag rejected runs without changing their original receipts.

## Final source and runs

Only the application file `app/owner/room-studio/commission-window.py` was changed for this repair.

- Final program SHA256: `ed3d75a5f341fe59a0b6d7230abc4b274691f2f126185845e6570db5f30c06ca`.
- Original room SHA256: `8f3b4b9fe3f9e81993903a347b83c123ce560aa26dd2b66c7b056dab88962576`.
- Exact control: `cloth-final-zero/` — 240 frames, quality 12, field strength 0.
- Exact driven run: `cloth-final-20/` — 240 frames, quality 12, field strength 20.
- Both numerical sanity receipts: PASS. Both preserve 656 nonmoving source objects. The original brass object remains present and operates through its own native rigid body.
- Full hashes and sizes: `final-files.json` in this folder.

Both runs use the same final source, masses, original room, initial mesh, gravity, camera, window animation and solver settings. Only the native field-strength input differs.

## Measured result

| Check | Observed result |
| --- | --- |
| Zero-wind curtain drift | At most 0.011 mm over 240 frames |
| Driven curtain displacement from rest | Peak 205.2 mm |
| Driven curtain response relative to matched zero-wind run | Peak 205.2 mm; 202.8 mm at frame 121 |
| Curtain after closing | 31.6 mm displacement remains at frame 240 and is relaxing; complete settling is not claimed |
| Curtain edge-length ratios | 0.9967 to 1.0032 of original rest length |
| Maximum curtain pin movement | 0.000246 mm |
| Paper displacement from rest | Peak 13.4 mm, including ordinary settling |
| Paper response relative to matched zero-wind run | Peak 8.01 mm; 5.47 mm at frame 121 |
| Measured external-collider penetration | Zero for tested vertices in both final runs |
| Brass after settling | Remains at its original table position, about (0.31, -0.73, 0.645) metres |

The contact check samples vertices against evaluated static collider surfaces. It is not continuous collision proof, self-intersection proof or measured material accuracy. Stiffness, damping and masses remain explicitly declared experiment inputs.

## Saved native project and independent recomputation

`cloth-final-20/Window-Commissioning.blend` is the native result. Its window controller is selected and its opening fraction and field-strength properties are inspectable. Both genuinely drive the original hinge/force field.

The project stores 240 frames of **unbaked** cloth cache in the .blend. A fresh Blender 4.3.2 process reopened this saved file without invoking the construction script. It then deliberately invalidated both cloth caches, verified each had zero frames, restored the exact quality-12 setting and recomputed all 240 consecutive frames. The result was compared against all 81 retained output samples. Maximum vertex difference was **0.852 micrometres**, within rounding of the six-decimal exported coordinates, and the shared-field driver error was zero. The actual recomputation took about 25.68 seconds on this Linux CPU environment.

See `cloth-final-20-replay/receipt.json`, the adjacent log, and `replay-native.py`. Arbitrary-frame scrubbing is not qualified. For reliable recomputation, evaluate every frame from 1 in order. This is not a Mac or DGX execution claim.

## Reproduce

From `app/owner/room-studio`, use a fresh output directory:

```sh
blender -b Personal-Reality-Room.blend -t 4 --python-exit-code 1 \
  --python commission-window.py -- \
  --out /absolute/new-run --wind-strength 20 --quality 12 --no-render
```

Omit `--no-render` and specify render frames only after numerical sanity passes. The script saves its exact source beside its outputs and refuses to overwrite an earlier run. Existing failed runs and human acceptance states remain untouched.
