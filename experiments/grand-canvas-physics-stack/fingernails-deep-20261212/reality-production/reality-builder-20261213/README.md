# Reality Builder · December 13

## Reproduce the three studies

The supplied native drape, ball and lamp projects are in Actor/results. Start at frame one to replay motion. The first two projects used the operators preserved in Actor/history/first-operators. The current operator extends them with a tapered shade. Each result contains its own editable project, frame, scene, static GLB, sampled timeline and report. The moving studies include their movies. The green lamp demonstrates the example printed in the book.

Use a disposable copy. The readback script rewrites local result summaries with current test timings. Python 3.11, Blender 4.3.2 on CPU and FFmpeg were used. Tests use the existing outputs. A fresh render needs a new directory.

```sh
cd Actor
python3 -B check_results.py
python3 builder.py build examples/drape.json --out another-drape
python3 movie.py another-drape
cd ..
python3 Bench/fit.py Bench/scan --export fitted-lamp.json
python3 Actor/builder.py check fitted-lamp.json
```

## Interpret the evidence

The two lighting arrangements use eight roughness choices each and two separate references. Fit on the first lighting arrangement. The other stays outside the selection. The recovered roughness was 0.35 with relative image differences of 0.97% and 1.42%. The inputs came from Blender. Supply external captures only after matching the camera, scale, sample and illumination. The [whole experiment report](Evidence/Builder.md) records limits, including the locations in the complete package. The stored local audit and validation relate to the original example packet.

[Check the simulated room data](Evidence/response.json) · [Compare the three stereo strikes](Evidence/Sound-comparison.wav) · [Inspect the 43-frame cloth study](Actor/results/drape/motion.mp4) · [Inspect the ball study](Actor/results/resonator/motion.mp4)

[Original delivery and recovery](https://github.com/marvelousempire/act-v5/blob/2b974cd2fbf6986c2c36295b9a5c36a403416321/runtime/stage/creation-shared/extensions/reality-builder/README.md) · [ACT V5 evidence](https://github.com/marvelousempire/act-v5/blob/2b974cd2fbf6986c2c36295b9a5c36a403416321/runtime/stage/creation-shared/extensions/reality-builder/Source/Evidence/Builder.md) · [Unedited ClipTHAT reply](https://github.com/marvelousempire/act-v5/blob/2b974cd2fbf6986c2c36295b9a5c36a403416321/clipthat/journal/2026-12-13-dream-machine-reality-builder/00-source/assistant-message.md)

## Trace the studies through the book

Use **Tools → Reality Builder → Make** to compare the drape, drop and lamp. **Measure** shows how the surface responds under the second light. [SAH](https://github.com/marvelousempire/systems-activity-health-studio/pull/59) recomputes the stored observations. Copy this directory before running a new experiment so the original evidence remains available.

[Open the combined book](https://chatgpt.com/library?file_id=libfile_fde3_f-2be74a32223881919b36f6cd95fda27c_9b7d4a7cd65c8191883de028376daa4f&account_id=personal) · [Book source and review](https://github.com/marvelousempire/handbookTHAT/pull/77) · [Verbatim ClipTHAT entry](https://github.com/marvelousempire/act-v5/blob/2b974cd2fbf6986c2c36295b9a5c36a403416321/clipthat/journal/2026-12-13-dream-machine-reality-builder/00-source/assistant-message.md)

The [MakeWAY source check](https://github.com/marvelousempire/makeWAY/pull/49) compares all seven local folders without writing to them. The check covers the delivered files and their relationships. Physical testing and activation remain separate.
