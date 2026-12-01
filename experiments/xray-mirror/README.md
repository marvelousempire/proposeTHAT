# X-Ray Mirror — staged research

Decision: HOLD pending source pin, asset audit and offline camera acceptance. See [review](review.md), [manifest](manifest.json), [recommendations](recommendations.json). CameraTHAT owns capture; proposed TrackThat alignment and Avery Goodman Eye rendering interfaces require owner verification. No runtime installed.

## Received source and offline demo (2026-11-30)
`upstream/` contains byte-exact original files; do not run from there. `container/site/` contains a separate camera-free synthetic edition, with local Three.js, attribution and exact embedded anatomy. `make demo-source-check` verifies it without executing it. See `source-lock.json`. `make go` tests only approved static service, not the browser or camera. Live tracker assets, provider and browser acceptance remain HOLD.

## Single-command source receiving
From the approved ProposeTHAT checkout, `bash experiments/xray-mirror/receive-demo.sh --prepare` (or from inside the experiment `bash receive-demo.sh --prepare`) verifies the exact source, stages only audited demo files in a private folder and prints approval-bound hashes. It does not launch a provider. After independent owner qualification and private approval, `bash experiments/xray-mirror/receive-demo.sh --run` performs the isolated static smoke and cleanup. Never forge approval or treat smoke as browser/camera proof. Existing changed private context or plan causes HOLD rather than overwrite.
