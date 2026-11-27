# Inkling 2 Mini native integration

The authorized target is direct MLX and DGX vLLM through ClusterTHAT and Pineal.
The original Ollama trial is historical evidence. Its loaded model was unloaded;
its files and chat are preserved.

Direct MLX-vLM 0.8.1 / MLX 0.32.5 runs the original mixed NVFP4/MXFP8 safetensors
with native DSpark, 8192 context and one sequence. This uses the Metal GPU, with
no GGUF or verified ANE generation. The four-case public comparison, repeated twice,
passed 8/8 per lane. Whole-request medians were 8.721 s Inkling without drafting
versus 2.546 s Qwen, and 6.959 s Inkling with DSpark versus 3.722 s Qwen. Qwen was
faster in both mixes. These small, shared-load measurements do not establish
universal quality or speed.

Persistent service receiving and actual ClusterTHAT/Pineal generation are unfinished:
the candidate Go receiver correctly refuses elevated Mac memory pressure. The DGX
image and public weights are staged; CUDA initialization and architecture/speculator
registration passed, while capacity remains insufficient for a full model load.
No existing Qwen service has been interrupted.

See [native evidence](native-runtime-receipt.json), [historical trial](runtime-receipt.json)
and the [review](review.md). Implementation owners:
[ClusterTHAT PR181](https://gitmore.app/boss/clusterthat/pulls/181),
[Nephew PR4758](https://gitmore.app/averygoodman/nephew/pulls/4758),
[Pineal PR48](https://gitmore.app/averygoodman/cluster-that-pineal/pulls/48).
Source checks do not certify installed or end-to-end service behavior.
