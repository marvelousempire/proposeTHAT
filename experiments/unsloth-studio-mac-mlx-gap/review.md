# Research review

- Date: 2026-11-23 (America/New_York)
- Source: https://unsloth.ai/docs/new/studio/install ; https://unsloth.ai/docs/get-started/install/mac ; https://github.com/unslothai/unsloth/pull/5265
- Why Guide: Resolve whether Unsloth Studio on Mac still limits training (chat and Data Recipes only, MLX training "coming soon"), or whether script-level Unsloth MLX remains the only proven FiveMac path.
- Declaration of intent: Compare the filing ask with current public docs and the merged Studio MLX training PR. Do not install the cask or start Studio on FiveMac in this filing.
- Existing stackTHAT matches: intended stable Mac training path is script-level official Unsloth MLX (`FastLanguageModel` + `MLXTrainer`). Studio/Desktop (`brew install --cask unsloth`, UI on port 8888) is a separate product surface.
- Super Rick / Scrappy-Doo / Queen Yeah Right / Ace Roundup: pending (no quality review requested this filing)
- Decision: HOLD — public "coming soon" wording is stale; FiveMac UI training is still unproven; script-level training stays the operational default
- Actual install/test: not performed

Verified this filing: `brew install --cask unsloth` and `unsloth studio -p 8888` / `http://127.0.0.1:8888` are the official install and launch commands. Current Mac and Studio docs say the user can start training, and unsloth PR #5265 (merged 2026-05-06) adds a Studio MLX training tab and clears a hard-coded Mac chat-only flag when MLX is present.

The filing ask's "coming soon / chat and Data Recipes only" wording is therefore stale against today's public docs. That is not the same as a FiveMac receipt. Until someone launches Studio on FiveMac, starts an MLX training job, and exports an adapter, real Mac training stays script-level. See handbook/unsloth-finetune-recipe.md in boss/clusterthat.
