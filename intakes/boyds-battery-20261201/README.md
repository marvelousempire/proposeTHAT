# Boyd's Battery — staged research intake

This package is a **staged candidate**; it is not yet in the generated living inventory. No active inventory files were hand edited. Source base: e57b99f022e08ea849d6c6bb0073c816d6a853b7. Initial catalog and code search yielded no Boyd entry. Check again in the actual canonical owner checkout before receiving (Gitea when configured). The proposal treats the historical J.C. Boyd medallion as the subject.

- [Candidate research](candidate/experiments/boyds-battery/README.md)
- [13-section candidate record](candidate/records/boyds-battery.v2.json)
- [Six recommendation children](candidate/experiments/boyds-battery/recommendations.json)

## Receiving steps (authorized clean local checkout only)

The owner may integrate after reviewing current source, confirming no duplicate and using a clean review branch. From repository root, run the following in Bash. The canonical inventory generator, not a manually written index, must produce the official entries. No installation or service start is involved.

```bash
set -eu
[ -z "$(git status --porcelain)" ] || { echo 'HOLD: dirty checkout'; exit 1; }
[ ! -e experiments/boyds-battery ] && [ ! -e records/boyds-battery.v2.json ] || { echo 'HOLD: candidate already exists; reconcile first'; exit 1; }
cp -R intakes/boyds-battery-20261201/candidate/experiments/boyds-battery experiments/
cp intakes/boyds-battery-20261201/candidate/records/boyds-battery.v2.json records/
python3 engine/validate_research.py records/boyds-battery.v2.json
make -C experiments/boyds-battery check
make inventory
make inventory-check
make check
make test
git status --short
```

Do not merge if any command fails. Inspect actual generated changes and issue source-test receipts; use normal review and merge without force push. Record independent owner qualification before promoting any child. Physical research is separately held; do not run make go/test as if they were physical adapters, and never test a device on people or animals. The current candidate has no runtime adapters. Source generation, runtime acceptance and actual lab results are separate gates.
