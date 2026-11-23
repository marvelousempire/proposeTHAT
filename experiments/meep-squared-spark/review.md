# Research review

- Date: 2026-11-23 (America/New_York)
- Source: https://forums.developer.nvidia.com/t/lora-fine-tuning-on-dgx-spark-2-2-2-9x-faster-than-unsloth-at-the-same-loss-on-gemma-4-and-qwen-3-5-plus-35b-moe-and-multi-gpu-apache-2-0/387379 (alex.martinez.c, 29 October 2026); https://pypi.org/project/meepsquared/ ; https://github.com/thinkube/meepsquared
- Why Guide: Evaluate whether Meep Squared belongs in the fleet dual-track training doctrine or is a Spark-only side quest.
- Declaration of intent: Record the author's GB10 claims, compare them with the official NVIDIA Unsloth playbook, and recommend a doctrinal place. No install or training in this filing.
- Existing stackTHAT matches: official NVIDIA DGX Spark Unsloth playbook (nvcr.io/nvidia/pytorch:25.11-py3, pinned pip, test_unsloth.py 60 steps) is the intended stable Spark track. Meep Squared is a separate LoRA/QLoRA engine on Transformers, PEFT and TRL.
- Super Rick / Scrappy-Doo / Queen Yeah Right / Ace Roundup: pending (no quality review requested this filing)
- Decision: HOLD — recommended place is a Spark-only side quest, not a co-equal doctrine track
- Actual install/test: not performed

The filing ask dated the forum post 30 October 2026; the post itself is 29 October 2026. Author-claimed figures (not fleet-measured): 2.2× vs Unsloth on Gemma 4 E4B (24.7 vs 54.4 min) and 2.9× on Qwen 3.5 9B (35.5 vs 101.4 min) at essentially the same held-out loss; on Llama 3.1 8B, 1,633 vs 1,662 tok/s (tied / slightly behind). Unsloth pin in that comparison is 2026.10.7 with checkpointing off. Package version on PyPI this filing: 0.1.0, Apache-2.0.

Meep Squared does not belong in dual-track doctrine as a stable Spark path. It is CUDA/GB10 only, tied with Unsloth on the Llama 3.1 8B control, young (0.1.0), and pending a rematch when Unsloth accepts Transformers 5.20. Official Unsloth + the 25.11 playbook stays the default. See handbook/unsloth-finetune-recipe.md in boss/clusterthat.
