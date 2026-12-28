# God’s Eye View — bounded local delivery for DREAM MACHINE

This is a source-pinned, local-only receiving route, not a fork or replica of the application. ProposeTHAT owns preparation and process lifecycle; ACT V5 owns the menu button and retains Dream Machine work when the original application opens in a separate tab. No provider credentials, private camera access, LAN serving or paid services are provisioned.

## Receive once, then launch

On the SAME computer and user account as the ACT V5 Stage server, with Git, Python 3, Node.js 24.14+ within the 24 series, and npm available:

```sh
cd /path/to/proposeTHAT
make -C experiments/gods-eye-view prepare
```

This fetches precisely upstream commit `3aed61757e80a655368c152d8ae733fc8374c068`, checks the dependency lock, installs locked dependencies without install scripts, runs the original setup doctor and registers the exact owner program at `~/.local/share/act-v5/product-owners/gods-eye-view/owner.py`. Source, process receipt, logs and user-configured provider settings stay private under `~/.local/share/proposethat/gods-eye-view/`. The direct test/repair commands are `make start`, `make status`, and `make stop` in this experiment folder.

After the matching ACT V5 candidate is received, open DREAM MACHINE → Menu → God’s Eye View. The button sends a bodyless, same-origin local request, starts the pinned owner on 127.0.0.1:4173 if needed, and opens the original browser app. Repeated clicks reuse the running owner. Closing the tab retains ACT V5 work; to stop the service explicitly run `make stop`. Changed source, missing receive, occupied port and failed startup refuse instead of claiming success.

The original author’s code is MIT; bundled/live data has separate terms. See the pinned original LICENSE, DATA_SOURCES.md, SECURITY.md and README. Data can be incomplete, simulated or delayed. Do not use for navigation, safety-critical decisions, or tracking people. Provider keys are deliberately not inherited from ACT. Use keyless mode first; review costs and data terms separately before enabling provider keys.

## Evidence boundaries

The owner record’s installed/tested fields describe actual target receiving, not the existence of a source candidate. Sandbox runtime proof and local Mac acceptance are reported separately. No automatic GitHub workflow. No native redesign, cloud deployment or claim that the entire Five Star service pack has been requalified. Keep the previous release and revert the ACT menu addition if needed; the owner can be stopped without deleting its private source, configuration or logs.
