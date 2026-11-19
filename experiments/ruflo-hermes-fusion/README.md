# ruflo-hermes-fusion — local-only ecosystem evaluation

Source: https://github.com/ruvnet/ruflo

**Role:** Selective agent swarm, workflow, learning and federation improvements

**Expected result:** Use pinned, qualified Ruflo features through existing Nephew/ClusterTHAT ownership, not another always-on agent fleet

## What we actually have already
Nephew currently pins ruflo 3.25.1; historic attempted full 62MB monorepo vendoring did not build. Compare newer plugin federation, workflows, testgen, agentDB, deepseek-harness without installing ruflo@latest globally.

### Owner hierarchy
Nephew → Automata → ClusterTHAT → SkillTHAT → Ruflo → Hello → AI Skills Library. These are roles for evidence comparison, not permission to install a second engine.

### Unknowns
- Exact pinned runtime behavior not checked live
- Newest upstream plugin APIs/permissions, local-only provider support unverified

### Restrictions
Plugins can overwrite .claude config, add MCP servers, activate cloud providers, scheduled hooks or memory copies; test isolated and disable hosted paths. All execution, LLM inference, screenshots, agent memories, credentials, and private projects remain local. Internet retrieval of public model source requires separate permission and verified hashes. No hosted Claude/GPT/Gemini/OpenRouter inference or remote agents. Neither a skill manifest nor a source checkout is installed runtime evidence.

### Actions
`make check` and `make test` are static research checks. `make go` refuses pending exact owner and live hardware qualification. No production services or ports touched.
