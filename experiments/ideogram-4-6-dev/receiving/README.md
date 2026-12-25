# Ideogram 4.6 Dev — ComfyUI receiving candidate

HOLD: independent owner admission, official Service Pack registration, model license, download, hardware and real inference are separate gates. This helper does not install or update ComfyUI, start/stop shared services, accept terms, publish a server, send private images, or replace the existing owner. It stages the official native workflow and verifies the publisher's model-file SHA256. No private inputs until offline/network and moderation policy have been independently qualified. Hosted Hive moderation is not part of this trial; no public or unsupervised access.

## Open and receive

1. In your existing approved ComfyUI host, confirm the exact checkout and loopback URL with the owner; choose a separate private existing stage directory. Node 22+ and authenticated official `hf` CLI required. Use the ComfyUI model page to personally review and accept terms, including separate dependency rights: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy. No token goes in a command or receipt. Get host admission from ClusterTHAT/Pineal; no automatic hardware placement.
2. Double-click `Receive-Ideogram.command` (or run `bash Receive-Ideogram.command`). `doctor` checks the actual local node list. Missing nodes? Return to the ComfyUI owner for a qualified update; do not update a shared installation automatically.
3. Choose `plan`, select `bf16` or `int8` only after host review. The plan fetches public publisher metadata and records the exact model revision, sizes and SHA256 for the four files. Inspect `weights.lock.json`. No weights downloaded.
4. Run the same launcher, choose `stage` and explicitly acknowledge the license and owner-approved nonproduction trial. Downloads are pinned and checked. Interrupted staging can resume; altered files refuse. Stage remains separate from ComfyUI.
5. Run `receive` after reviewing the stage. Files are added only to approved models subdirectories; matching files are retained and mismatches refuse. No existing files are overwritten, no service restarted. Cross-volume copies use an exclusive temporary file. The receipt records the actual file placement, not runtime success. Preserve staging and received files if the process fails; rerun after owner inspection.
6. Choose `open` to open the existing local ComfyUI. Import `workflows/image_ideogram_4_6_text_to_image.json` and `workflows/image_ideogram_4_6_image_edit.json` from stage. Refresh the model list through the existing UI. Use only synthetic material, select a 1024-sized output, test generation and edit, then check unchanged protected pixels, lettering, repeated edits, failure and return. Independent reviewer must verify visual result and no-egress before private use. Do not distribute weights or expose API. No actual model execution is asserted by this package.

## Test the helper

`node test.mjs` (no downloads or hardware access). `bash -n Receive-Ideogram.command`. Official workflow templates pinned by commit and Git blob hash; no custom nodes or unrelated installer. Upstream code: https://github.com/ideogram-oss/ideogram4.6/tree/8d4685de27e2ba222dee8c757842c923f4cbb67d.

Return: `receive` leaves earlier accepted files alone and preserves a receipt. There is no automatic deletion; owner reviews receipt before removing only newly added model links. Actual Canonical Resolver, Oh Negative button, owner Service Pack gate and independent runtime receipt remain HOLD. No new app or screen; screen-fit acceptance belongs to the existing ComfyUI/Oh Negative receiving path.
