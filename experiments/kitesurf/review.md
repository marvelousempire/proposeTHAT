# Kitesurf evaluation · 2026-11-19

## Identity and function/result
Cloudflare kitesurf is a stateless agent browser engine, **not** a human-facing full Chromium replacement. It was opened under Apache-2.0 on November 13, 2026. It uses Cloudflare Workers/Dynamic Workers in its standard deployment and reports a local `wrangler dev` route.

Expected role: lightweight local browser operation for Hello/ResearchTHAT/proposeTHAT; expected result: correct locally rendered HTML, JS, page state and screenshots, with no additional outside AI, cloud browser or leaked private content.

## Two-way uniqueness
Cloudflare candidate: compact Rust/WASM HTML/CSS/JS engine, CDP compatibility, low-footprint agent page processing and WebMCP; 3–7× efficiency claims are publisher benchmarks.
Our actual owners: Nephew/Hello managed local Chromium/Playwright, approved browser door, private receipt/injection policy, ACT V5 persistent Browser canvas and local model orchestration. Reuse original browser owner, don't duplicate. Cloudflare's Workers scalability is **not** useful if it violates local-only policy.

## Hard privacy refusal
Cloudflare Browser Run/Workers in cloud, third-party browser instances, remote CDP control, outside inference APIs, cloud fallback, vendor account requirement and transmission of private prompts/cookies/project data are prohibited. Merely using `pnpm run dev` is not a sufficient privacy proof. Audit source, build, dependencies, DNS/network egress, browser control endpoints and runtime data stores under an isolated local fixture before considering placement. Explicitly allowed user-requested public web browsing is separate from hidden exfiltration to an enterprise service.

## Hardware and cluster
FiveMac M5 Max (18 CPU, 40 GPU cores, 128 GB unified memory) is logical local experiment host; actual Node/Wrangler/Rust compatibility, installed browser and memory need live owner readback. Spark GPU contributes nothing obvious to DOM parsing; preserve protected Qwen/Hermes. Multi-machine sessions only if isolated tasks, latency, privacy and network ownership are verified.

## Decision
Research candidate, no adoption until independent no-cloud/no-egress test and local CDP behavior are proven. If Kitesurf truly requires Cloudflare Dynamic Workers for all useful operation, HOLD/REJECT as private runtime and extract only legally reusable parser/renderer concepts.

## Status
Source found yes; pinned commit no; dependencies audited no; installed no; local offline run no; data-egress guarantee no; ACT V5 receiving no.

## Source evidence
https://github.com/cloudflare/kitesurf
https://blog.cloudflare.com/kitesurf-open-source/
https://developers.cloudflare.com/changelog/post/2026-11-12-kitesurf-open-source/
https://github.com/marvelousempire/nephew/blob/main/docs/operator/hello-browser-control.md
