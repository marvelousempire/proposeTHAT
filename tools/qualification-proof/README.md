# Verify proposal build evidence

The November27 Hermes run executed the real proposal tests and wheel build, then authored a summary with a nonexistent wheel and invented hash. This read-only Go command refuses qualification from prose alone.

Build with `go test ./... && go build -o qualification-proof .`. Run `qualification-proof --root /absolute/private/evidence --manifest proof.json`. The v1 manifest names relative artifact paths and SHA256 values, exact terminal-command digests with expected exits and independently exported tool traces, and saved owner readbacks with the expected ID and explicit no-trade/no-score authority.

It verifies actual files, actual matching tool command/result pairs and typed saved readbacks. Missing files, mismatched hashes/IDs, absent or failed commands, empty readbacks, unsafe authority and path/symlink escapes refuse. Repeated inspection writes nothing. Correct the owning evidence or restore original artifacts before rechecking; never weaken the manifest to accept a false claim. Preserve rejected reports for audit.

This is local evidence consistency, not signed attestation, live-service health, research completion, production adoption or release permission. Source tests and installed artifact/runtime witnesses remain separate. Automata source registration carries the real Go implementation language; no UI button or execution authority is created.
