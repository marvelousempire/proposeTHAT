# Source review — 2026-12-21

## Provenance
[AtomicChat GGUF listing](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF), [reviewed file tree](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/726ee5fe760f14ab5cc2e28851e680cf5bdf96a9), [base](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B), [standard comparator](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF).
Apache-2.0 displayed; exact license/usage policy and SHA256SUMS at immutable revision still need independent verification; retrieval of those exact pinned pages did not succeed. Publisher calls it a 30B class model; hub metadata shows 28B. Reduced refusal behavior is an experimental modification, not an intelligence gain or authority.

## Fit
Publisher disk sizes: Q4_K_M 16.94 GB, Q5_K_M 19.81 GB, Q6_K 22.87 GB, Q8_0 29.61 GB; vision projector 3.85 GB. Vendor throughput was measured on H100 PCIe, not owner targets. Compact variants are deferred because of lower agreement and greater uncertainty. Optional DFlash-2 draft needs separate compatibility and quality proof. Neither target has fresh readback; no implied shared RAM.

Existing work: [Nephew model-intake integrity](https://github.com/marvelousempire/nephew/blob/main/docs/operator/model-intake-integrity.md), [storage registry](https://github.com/marvelousempire/nephew/blob/main/data/model-storage-registry.json), [placement SOP](https://github.com/marvelousempire/nephew/blob/main/docs/sop/evaluate-system-before-delegate.md).

## Evidence and Hold
Operator supplied image and approved a controlled trial in conversation on 2026-12-21. No approval of default-route change or global installation. Direct Git clone could not authenticate; source snapshot via connector passed baseline inventory-check. Available Linux environment has 9.7 GiB RAM, 16 GB free disk, no detected llama-server/nvidia-smi; secure runtime and physical target access not proven. Full artifact hashes and actual execution remain HOLD. No external downloads, private mounts, production routes or cloud fallback.
