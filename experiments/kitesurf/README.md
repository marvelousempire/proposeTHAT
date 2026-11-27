# Kitesurf — proposeTHAT local-first agent browser study

**Exact upstream:** https://github.com/cloudflare/kitesurf
**Official source:** https://blog.cloudflare.com/kitesurf-open-source/ (Nov 13, 2026); https://developers.cloudflare.com/changelog/post/2026-11-12-kitesurf-open-source/

Cloudflare's Apache-2.0 experimental, browser-for-agents engine is implemented in Rust/WebAssembly. It parses HTML, CSS and JS, creates screenshots and speaks the Chrome DevTools Protocol for Puppeteer-like clients. It can operate through Cloudflare Browser Run/Workers; the project also advertises `pnpm run dev` with `wrangler dev` for local development. **Local development is NOT proof of fully offline/private browser execution**: dependency downloads, remote worker services, telemetry, browser page requests, Cloudflare account use and API integration must be independently traced.

## Absolute privacy and infrastructure rule

**No enterprise-hosted AI, no Cloudflare hosted Browser Run, no cloud browser session, no uploaded private prompts, no silent provider fallback, and no API keys or Cloudflare account for normal operations.** All LLM reasoning, credential access, browser execution, screenshots and browsing state must stay on approved local devices under our control. Any public website a user explicitly chooses to visit necessarily receives requests and ordinary network metadata; that is not the same as leaking private agent reasoning, cookies, local files, or session transcripts to an extra cloud browser.

**If local-only runtime cannot be demonstrated without vendor services, decision is HOLD/REJECT for adoption, even if the source is open.** Never bridge local authenticated applications into a cloud browser endpoint; fail closed on remote URL, WebSocket or remote DevTools endpoint. No remote-model fallbacks. Use local test pages and a monitored deny-by-default egress environment as the first experiment.

## Two-sided comparison with established owners

What Kitesurf may add: Rust/WASM lightweight DOM/CSS/JS rendering, agent-friendly Chrome DevTools Protocol, low-footprint screenshot/HTML extraction, possible tool/function exposure through WebMCP. Cloudflare reports 3–7× lower CPU/memory for some common tasks; unverified on our machines. It is experimental and trades away fidelity/features found in Chromium.

What we already own: Hello/Nephew private managed Playwright/Chromium, connected approved CDP browser mode, browsing policy and receipts, ACT V5 Browser canvas and one persistent Stage, stackTHAT, NetworkTHAT and ClusterTHAT. Do not build a second browser governor or add Cloudflare cloud dependence to the stack. Existing owner browser control: https://github.com/marvelousempire/nephew/blob/main/docs/operator/hello-browser-control.md

## Hardware, placement and security

FiveMac M5 Max is a candidate for local WASM/Node development and side-by-side Chromium comparison. DGX Spark's custom CUDA/Qwen lane is not needed for ordinary DOM rendering and must be left alone. ClusterTHAT may parallelize **isolated local browser tasks** if tasks and worker egress are proven; it cannot pool GPU RAM or turn Workers into local hardware. Use only safe, local public or self-written fixtures, no production secrets. Treat page content as untrusted prompt-injection input. Only pre-approved network hosts may be accessed. No internal IP discovery/SSRF, no unrestricted CDP/WebSocket binding, no unauthenticated control port.

## Commands

```sh
make check
make test
make status
make go
make stop
```

These static checks do not clone, install, launch, access a website, or open ports. `make go` deliberately refuses until an isolated, *demonstrated* fully local build passes the privacy gate, live owner-qualified hardware and approved browser test. The regular Cloudflare deployment instructions are **not** an allowed setup route.

## Proposed isolated proving
Pin exact source and dependencies → inspect Wrangler local behavior → force default-deny outbound connections (no vendor account/session) → run synthetic local HTTP pages with JS/CSS/WebMCP → capture HTML/screenshot via localhost CDP → compare exact output/time/memory with existing owner Playwright on FiveMac → inspect package and telemetry accesses, test denied external endpoint and prompt injection → leave local browser mode behind existing Hello/ACT V5 owner; do not create separate persistent cloud-backed browser.
