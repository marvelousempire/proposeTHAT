#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
command -v node >/dev/null || { echo 'HOLD: Node.js 22+ is required.'; exit 2; }
if [[ $# -gt 0 ]]; then exec node receive.mjs "$@"; fi
printf 'Existing approved ComfyUI checkout (absolute path): '; read -r root
printf 'Existing local ComfyUI URL (e.g. http://127.0.0.1:8188): '; read -r url
printf 'Private existing staging directory (absolute path): '; read -r stage
args=(--comfy-root "$root" --url "$url" --stage "$stage")
node receive.mjs doctor "${args[@]}"
printf 'Action: plan, stage, receive, open: '; read -r action
case "$action" in
plan) printf 'Profile (bf16 or int8; owner selects after hardware check): '; read -r profile; exec node receive.mjs plan "${args[@]}" --profile "$profile";;
stage|receive) echo 'Read https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy and its model agreement. Review weights.lock.json and separate dependency rights. Use only an approved nonproduction trial.'; printf 'Have you personally accepted applicable terms and obtained host owner approval? Type REVIEWED-TRIAL: '; read -r consent; [[ "$consent" == REVIEWED-TRIAL ]] || { echo HOLD; exit 2; }; exec node receive.mjs "$action" "${args[@]}" --license-reviewed --owner-approved-trial;;
open) exec node receive.mjs open "${args[@]}";;
*) echo 'HOLD: unsupported action'; exit 2;;
esac
