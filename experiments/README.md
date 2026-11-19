# proposeTHAT experiment index (2026-11-19)

Each discovery gets a separate directory with `README.md`, `manifest.json`, `review.md`, and a `Makefile`. A read-only research test is not an application installation or a live end-to-end test.

| Experiment | Owner | Prepared | Installed and verified here |
| --- | --- | --- | --- |
| [lemo-opuscar](lemo-opuscar/) | lemomo-ai/lemo-opuscar | research and selector fixture | no |
| [pentest-agent-suite-claude](pentest-agent-suite-claude/) | H-mmer/pentest-agents | experiment stub | no |
| [rust-anything](rust-anything/) | erkamyaman/rust-anything | experiment stub | no |
| [comfyui-photoshoot](comfyui-photoshoot/) | ralksta/ComfyUI-Photoshoot | experiment stub and read-only host preflight, reviewed opt-in installation script | no |
| [agent-reach](agent-reach/) | Panniantong/Agent-Reach | existing-fork research and verification stub | no new runtime verified |
| [rag-anything](rag-anything/) | HKUDS/RAG-Anything | multimodal research comparison and isolated stub | no |
| [qwen3-8-27b-ultimate-heretic-agi-neo](qwen3-8-27b-ultimate-heretic-agi-neo/) | DavidAU on Hugging Face | model research and quantization-aware hardware comparison | no |
| [penclaw-glm-5-3-offensive-cyber](penclaw-glm-5-3-offensive-cyber/) | audnai on Hugging Face | exact repository disabled; static source-HOLD | no |

| [artcraft-adobe-suite](artcraft-adobe-suite/) | storytold (seven Rust creative apps) | source-grounded seven-app study, one v2 record | no |
| [reverse-engineer-anything-rea](reverse-engineer-anything-rea/) | morluto/rea | independent lawful REA tool research and v2 record | no |

| [meshtastic-raven](meshtastic-raven/) | Meshtastic / Raven FCS | Raven's existing five-node radio pilot review and RF-safe v2 record | no physical radio proof |

| [omarchy](omarchy/) | omacom/omarchy + omarchy-iso | agent-first Linux analysis; destructive installer explicitly blocked | no |
| [awesome-gamedev-agent-skills](awesome-gamedev-agent-skills/) | gamedev-skills/awesome-gamedev-agent-skills | selective gameTHAT/SkillTHAT skills research | no |

| [qwenputer](qwenputer/) | divagr18/qwenputer | local-only model with compiled in-weight RISC-V CPU; standardized v2 record | no |
| [kitesurf](kitesurf/) | cloudflare/kitesurf | hosted-browser route prohibited; isolated local-only browser study | no |

| [hermes-cua-driver](hermes-cua-driver/) | NousResearch/Hermes Agent + Cua Driver | existing built-in computer-use integration research | no |
| [ruflo-hermes-fusion](ruflo-hermes-fusion/) | ruvnet/ruflo | selective pin/agent-workflow local-federation comparison | no new install |
| [hermes-local-model-lineup](hermes-local-model-lineup/) | Unsloth + Qwen, DeepSeek, Mistral and local runtimes | trainable/inference model placement study | no new install |

**Shared process:** preserve source and exact upstream revision → compare stackTHAT current owners and hardware → qualified isolated installation → original behavior test and receipt → optional ACT V5 Bone Fast Look or Grand Canvas receiving. Unknown evidence always HOLDs. No arbitrary network security tests or disruption to shared model/ComfyUI services.

For Photoshoot, from its folder run `python3 scripts/preflight.py --comfy-root /exact/path/to/ComfyUI` to inspect a real checkout. It never changes the machine. The separately approved `scripts/install-reviewed.sh` requires an actual reviewed 40-character Git commit, the operator's target path, and `PROPOSETHAT_INSTALL_APPROVED=YES`. Installation is not a render test and does not restart ComfyUI. The user's preferences/models remain at the actual ComfyUI owner.

| [kokonutui](kokonutui/) | kokonut-labs/kokonutui | private, selective React motion/UI research; v2 comparison | no |
