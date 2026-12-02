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

## Reading list

| Week | Resource | Type | Why it matters |
| --- | --- | --- | --- |
| 11 | [Transformer Inference Arithmetic](https://kipp.ly/blog/transformer-inference-arithmetic/) (kipply) | Article | FLOPs, memory bandwidth and KV cache from first principles: the basis for the calculator |
| 11 | [How to Scale Your Model](https://jax-ml.github.io/scaling-book/), Part 1 (rooflines) and Part 7 (inference) | Free book | Roofline thinking. The examples use TPUs, but the reasoning carries over to GPUs |
| 11 | [FlashAttention](https://arxiv.org/abs/2205.14135) | Paper | Why attention is IO-bound and how kernels fix it |
| 12 | [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180) | Paper | The idea behind vLLM and continuous batching |
| 12 | [vLLM docs](https://docs.vllm.ai) | Docs | Serving, engine arguments, prefix caching, metrics |
| 12 | [Fast Inference via Speculative Decoding](https://arxiv.org/abs/2211.17192) | Paper | How draft models cut latency without changing outputs |
| 13 | [GPTQ](https://arxiv.org/abs/2210.17323) and [AWQ](https://arxiv.org/abs/2306.00978) | Papers | The two weight-quantization methods being compared |
| 14 | [Ray Serve docs](https://docs.ray.io/en/latest/serve/index.html) | Docs | Replicas, autoscaling, model composition |
| 14 | How to Scale Your Model, Part 5 (parallelism) | Free book | Tensor vs pipeline vs data parallelism, with the cost of each |
| 15 | [Stanford CS336](https://cs336.stanford.edu) (systems and inference lectures) | Course | Deeper systems grounding, if time allows |

## Check yourself

- Work out the KV cache size for an 8B model at 8k context and batch 16. Show the arithmetic.
- Why is decoding memory-bound while prefill is compute-bound?
- When does continuous batching help, and what does it cost in time to first token?
- At what monthly volume does self-hosting beat an API for this workload?

## Common pitfalls

- Benchmarking only at batch size 1, which hides what serving engines are good at.
- Reporting throughput without latency percentiles (p50, p95).
- Leaving rented GPUs running: script teardown from day one.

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
