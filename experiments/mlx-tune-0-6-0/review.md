# Research review

- Date: 2026-11-23 (America/New_York)
- Source: https://pypi.org/project/mlx-tune/0.6.0/ ; https://github.com/ARahim3/mlx-tune ; https://arahim3.github.io/mlx-tune/
- Why Guide: Evaluate whether unofficial mlx-tune 0.6.0 belongs beside official Unsloth MLX on FiveMac, or stays a bleeding-only bake-off.
- Declaration of intent: Compare the one-import Unsloth-compatible API (`from mlx_tune import FastLanguageModel, SFTTrainer`) with official Unsloth `FastLanguageModel` + `MLXTrainer` on the same short FiveMac LoRA job. No install or training in this filing.
- Existing stackTHAT matches: official Unsloth MLX (unsloth-zoo PR #620, May 2026; unsloth PR #6462, July 2026) now covers the original "Unsloth does not run on Mac" gap that mlx-tune was built to fill. Remaining possible match: TTS/STT/OCR/JEPA surfaces and GGUF/safetensors/Ollama export as advertised by mlx-tune.
- Super Rick / Scrappy-Doo / Queen Yeah Right / Ace Roundup: pending (no quality review requested this filing)
- Decision: HOLD
- Actual install/test: not performed

mlx-tune 0.6.0 is real, unofficial, Apache-2.0, and authored from the ARahim3 project (PyPI author field: "MLX-Tune Contributors"). The author's own documentation says it is not a replacement for Unsloth. Official Unsloth MLX is therefore the intended stable Mac track. mlx-tune remains a FiveMac bleeding investigation until a side-by-side receipt exists. See handbook/unsloth-finetune-recipe.md in boss/clusterthat.
