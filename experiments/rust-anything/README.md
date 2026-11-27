# rust-anything — isolated proposeTHAT experiment

Upstream: https://github.com/erkamyaman/rust-anything

**Goal:** Record original behavior; port one isolated micro-slice to Rust; compare output and performance.

**Existing THAT ecosystem:** Language Pie, SkillTHAT, Automata, SliceTHAT, application-anatomy and ACT V5 Rust.

**Preflight:** Rust toolchain, owner-supported runtime(s) and isolated migration fixture; determine exact dependencies at pinned commit.

## Run safely

```sh
make check
make test
make status
make go
make stop
```

`make check` and `make test` validate this folder and records only. `make go` must refuse until an approved actual host, installed app, owner authorization, and behavior test are connected. `make stop` does not touch shared processes. This repository must never store local models, captures, secrets or private network details.

**Evidence:** owner source/commit and license; equipment and dependency readiness; security review; installation receipt; actual input-output test; performance where meaningful; ACT V5 receiver health; rollback. All unresolved until independently observed.
