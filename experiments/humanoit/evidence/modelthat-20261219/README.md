# Scoped owner workbench and native engine evidence — 2026-12-19

Owner: `marvelousempire/that-app-studio` commit `d47fd45e02997e4e30227758798cc9be9876137a`. [Original ModelTHAT](https://github.com/marvelousempire/that-app-studio/tree/d47fd45e02997e4e30227758798cc9be9876137a/modelthat). All 139 ModelTHAT blobs and 5 direct owner dependencies retrieved and individually verified with Git blob SHA-1; [exact manifest](source-blobs.json). No modifications to those originals. The isolated scratch namespace intentionally omits Studio's engine/__init__.py (which initializes the full platform). No live Studio, Gitea, native device or production host was connected.

Commands used for actual scoped proof:
- `python3 -m modelthat build --output build/modelthat`: exit 0, 42 slices, 216 typed parameter definitions, 18 phases, 48 output hashes. IR hash 4ad3c14580445ec7fc2d76b2ed91e637c06ab8f4630c8cfc7186cfeaee74a310. Second build to a fresh directory: exact compiler receipt and file tree match. See [compiler output](modelthat-build.log).
- Initial original-suite readback lacked shared engine imports and script; 12 errors due to partial acquisition. Recovered the five exact direct dependencies (no stub source added) and reran in a namespace-isolated source extract. [Initial output](modelthat-tests-incomplete.log).
- `python3 -m unittest discover -s modelthat/tests -v`: 121 tests, 0 failures or errors, 8.976s. [Scoped original test output](modelthat-tests-scoped.log). Local/fixture tests, not live engine or character proof.
- `node --test modelthat/desktop/security.test.mjs`: 3 pass. [Desktop log](modelthat-node.log).
- Environment Python 3.12.16, Pillow 13.0.0 (owner pin 12.3.0; no dependency changed), Node 24.24.0; PHP unavailable. Full Studio/bootstrap, pinned-version rerun, PHP and actual native UI tests outstanding.
- Existing Blender 4.3.2 in **this Linux x86_64 execution environment**, real Cycles engine selected, CPU path, exit 0. [Native engine probe](blender-native-probe.log). No mesh loaded or rendered, no GPU benchmark or hardware claim for FiveMac/DGX. No synthetic human/asset substituted.

Disposition: **source and engine-selection proof only; human production HOLD**, owner adapter, private source/model receipt, native runtime, photographic and physical proof absent. `person_proof=false` and `production_claim=false`. No Humanoit startup. No asset/weights/private photo transfers. Operator acceptance cannot be machine-granted.
