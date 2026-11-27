# hermes-cua-driver — local-only ecosystem evaluation

Source: https://github.com/NousResearch/hermes-agent

**Role:** Native app computer control for existing Hermes

**Expected result:** Prove authorized local Mac desktop actions without moving the real cursor or exposing private screen data to remote models

## What we actually have already
Built-in Hermes computer_use already wraps trycua/cua; avoid duplicate MCP. Bounded capability manifest and local model endpoint are key; current installed 0.23.1 should be checked for this feature before any update.

### Owner hierarchy
Hermes/Hello → Nephew → Automata → Drive My Mac → ACT V5 Browser → Approval Engine. These are roles for evidence comparison, not permission to install a second engine.

### Unknowns
- Local Hermes CUA package version and platform permissions unknown
- No actual FiveMac desktop CUA test performed

### Restrictions
Screen and accessibility permissions, logged-in apps, prompt injection and automatic clicks require scoped approvals; never YOLO on live Mac. All execution, LLM inference, screenshots, agent memories, credentials, and private projects remain local. Internet retrieval of public model source requires separate permission and verified hashes. No hosted Claude/GPT/Gemini/OpenRouter inference or remote agents. Neither a skill manifest nor a source checkout is installed runtime evidence.

### Actions
`make check` and `make test` are static research checks. `make go` refuses pending exact owner and live hardware qualification. No production services or ports touched.
