# comfyui-photoshoot — isolated proposeTHAT experiment

Upstream: https://github.com/ralksta/ComfyUI-Photoshoot

**Goal:** Photo series, pose/expression, lighting, wardrobe, prompts, contact-sheet and consistent subject studies.

**Existing THAT ecosystem:** CameraTHAT, MakeTHAT, ComfyUI, ACT V5 Camera/Creative, Cabinet Kitchen; existing installed ComfyUI/model status unknown.

**Preflight:** ComfyUI installed target, Python >=3.10; image models are optional to plugin installation but required for actual image generation.

## Run safely

```sh
make check
make test
make status
make go
make stop
```

`make check` and `make test` validate this folder and records only. `make go` must refuse until an approved actual host, installed app, owner authorization, and behavior test are connected. `make stop` does not touch shared processes. This repository must never store local models, captures, secrets or private network details.

**Evidence:** owner source/commit and license; equipment and dependency readiness; security review; installation receipt; actual input-output test; performance where meaningful; ACT V5 receiver health; rollback. All unresolved until independently observed.
