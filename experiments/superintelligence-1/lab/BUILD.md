# Rebuild in an authorized Linux Sandbox
The model is **held/rejected for operational routing**. The lab is a repeatable research specimen, not an app or replacement owner. Do not expose a service or feed it private inputs. This producer test used Linux/x86_64; do not assume the same binary works on Mac, NAS or DGX.

Prerequisites: an existing approved container with user/network namespaces, bubblewrap, GNU C++/make, CMake 3.31.6, git, curl, Python 3.12. Verify dependency provenance and sandbox boundaries. Do not disable TLS verification. Stage public assets via trusted fetcher only; never run upstream scripts while network/host secrets are exposed. No global installation.

Arrange a new dedicated lab folder with the provided sandbox.sh, qualify.py, plus build/edge_runner.cpp, src/llama, assets, receipts, tools/cmake/data (CMake distribution). Preserve source pins:
- clone the upstream source at exact runtime commit 05b0251a47c0bfb660ed71246c789eb80cdaadfa, not the moving branch tip.
- fetch official GGUF files at https://huggingface.co/plasmova/Superintelligence-1-GGUF/resolve/4d083ae48965e014b7b140615ef62cb32f1201ad/FILE, compare exact file lengths and SHA256 to receipts/hf-metadata.json and qualify.py. Never download weights to Git.
- pin CMake 3.31.6 distribution, verify it via approved toolchain source.
- verify isolation: `./sandbox.sh sh -c 'test ! -e /home/agent && test ! -e /workspace && test ! -e /etc/passwd && test -z "$(tail -n +2 /proc/net/route)" && grep CapEff /proc/self/status'`. Require capability mask zero; if any isolation check fails, stop and use existing owner sandbox.
- configure/build:
```sh
./sandbox.sh cmake -S /work/src -B /work/build -DCMAKE_BUILD_TYPE=Release -DLLAMA_OPENSSL=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=ON -DLLAMA_BUILD_SERVER=OFF -DGGML_NATIVE=OFF -DGGML_OPENMP=ON -DBUILD_SHARED_LIBS=OFF
./sandbox.sh cmake --build /work/build --config Release --target llama-simple-chat -j 5
./sandbox.sh g++ -O2 -std=c++17 -I/work/src/include -I/work/src/ggml/include /work/build/edge_runner.cpp -o /work/build/edge-runner /work/build/src/libllama.a /work/build/ggml/src/libggml.a -ldl /work/build/ggml/src/libggml-cpu.a /work/build/ggml/src/libggml-base.a -lm -fopenmp -pthread
printf '%s' 'Answer with just the number: what is 7 plus 9?' | ./sandbox.sh /work/build/edge-runner /work/assets/Superintelligence-1-Q4_K_M.gguf none 64
python qualify.py
```
Expected first fixture: 16. Other strict fixtures failed; do not consider green build a quality pass. qualify.py refuses to overwrite its receipt. Rebuild and retest in a clean folder. The owner must adapt only the actual approved native sandbox/runner on FiveMac, never assume Linux flags work on macOS.

Medium comparison: use the same qualify.FIXTURES and qualify.run(q,prompt,"medium",512), record exact same case-insensitive trimmed answer comparisons, with 3 formats. No external API. Teardown scoped processes and temporary directory; retain chosen dated receipts.
