# Inkling 2 Mini local trial

Advance the existing [weekly-six proposal](https://github.com/marvelousempire/proposeTHAT/blob/6c4aef3ff473fda36083dd849a290b1d84766cbc/intakes/weekly-ai-six-20261123/README.md) into a separate local candidate. Keep [the existing Hermes local-model lineup](https://github.com/marvelousempire/proposeTHAT/tree/6c4aef3ff473fda36083dd849a290b1d84766cbc/experiments/hermes-local-model-lineup) as the comparison study; this is its Inkling-specific receiving record.

Status on November 27: installed and running on FiveMac through Ollama 0.40.18 / MLX. All 1,260 blobs (20,188,097,680 bytes) passed independent SHA-256 checks. Offline arithmetic, six generated-code checks, tool-call formatting and the separate Hermes profile response passed. No default model changed. See the [runtime receipt](runtime-receipt.json). See [review](review.md), [manifest](manifest.json) and [numbered recommendations](recommendations.json).

Canonical Gitea and the fuller GitHub mirror have diverged. This change preserves both histories and adds only this trial to canonical Gitea. It does not claim that the mirror generator or full inventory is present in this thin canonical repository.

`make check` validates source metadata. Runtime commands remain held until real experiment adapters exist; this Makefile is not an installer or a replacement model owner.

## Repeat the trial safely

Purpose: try a new local coding candidate while retaining the active Hermes model. Trigger: explicit approval of this named candidate. Inputs: publisher-pinned checkpoint, checked runtime archive and actual machine capacity. Owners: proposeTHAT records the trial; Hermes owns the profile; Ollama serves the model.

Keep the runtime, model cache and receipts in a dedicated local directory. Prove the macOS sandbox denies a private-home read and an outside write before running the candidate. Permit upstream downloads only during acquisition; switch the inference process to the tested loopback-only profile before submitting prompts. An isolated folder alone is not the sandbox.

Use the existing Hermes profile command with `--no-credentials --no-skills --no-alias`, then configure only that newly created profile for the local endpoint with an empty fallback list. Do not change the sticky default. A raw `HERMES_HOME` pointing at an unregistered empty directory failed dependency-environment resolution on this installed Hermes; the normal profile command retained the installed dependency runtime.

Ollama's tensor download uses many blobs. On this runtime, `OLLAMA_MAX_TRANSFER_STREAMS=64` reaches its source-declared default total-download concurrency; a larger number is not evidence of more active transfers. Large partial blobs can resume, but small partial blobs may restart. Preserve the cache and inspect real progress; do not infer transfer speed from advertised bandwidth.

Output and verification: completed blob integrity checks, actual offline API responses, independently checked coding output and a Hermes response. Neither successful metadata validation nor a profile/launcher file proves those results. Stop only the dedicated trial service for recovery; keep cache and receipts, and leave the default Hermes configuration untouched.

Teaching review: existing proposeTHAT skill and private/local-first rule remain current; no new skill or governing rule is needed. This paragraph adds the runtime-specific guideline and maintenance handbook detail at the experiment owner. Cross-machine benchmarks, default promotion and ACT/native UI adoption retain separate proof boundaries.

## Use the installed trial

On the receiving FiveMac, open **Chat with Inkling 2.command** on the Desktop. It starts the existing Hermes CLI in the separate `inkling2` profile and trial workspace. The dedicated loopback service is configured to start at login and unload idle model memory after five minutes; a reboot has not been tested.

The equivalent owner command is `hermes -p inkling2 chat`. Profile configuration names the exact local model, `http://127.0.0.1:18480/v1`, and no fallback. Normal default Hermes work remains on its prior model. Stop only the trial LaunchAgent to suspend it; retain the profile, model cache and receipts for recovery.

The observed warm Python sample generated 204 tokens in 7.55 seconds (27.03 tokens/s). This short sample does not establish superiority over Qwen. Vision, long context and broader agent workflows remain untested.
