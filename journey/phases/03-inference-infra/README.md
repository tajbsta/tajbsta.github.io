# Phase 3 — AI infrastructure and inference (weeks 11–16)

**Goal:** finish the 30-day infra sprint; close the gaps in Ray, quantization depth and serving trade-offs.
**Ships:** Inference Benchmark Dashboard comparing serving setups on cost, latency and quality.

| Week | Build | Folder | Metric |
| --- | --- | --- | --- |
| 11 | Tokens/sec + memory back-of-envelope calculator | `w11-inference-math/` | |
| 12 | 7–8B model on vLLM, load-tested | `w12-vllm/` | |
| 13 | Same model at 3 precisions | `w13-quantization/` | |
| 14 | Ray Serve, 2 replicas, autoscaling | `w14-ray-serve/` | |
| 15 | Small-model-first router | `w15-routing/` | |
| 16 | Inference Benchmark Dashboard | `w16-dashboard/` | |

## Concepts I can explain

- [ ] Prefill vs decode; why decode is memory-bound
- [ ] KV cache size for a given model and context length
- [ ] PagedAttention and continuous batching
- [ ] GPTQ vs AWQ vs FP8
- [ ] Tensor vs pipeline parallelism

## Results

| Config | TTFT | Tokens/sec | p95 latency | $/1M tokens | Eval score |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## GPU spend log

| Date | Provider | GPU | Hours | Cost |
| --- | --- | --- | --- | --- |
| | | | | |
