# AI Engineering Syllabus (2026–27)

Started: Dec 2, 2026 · 26 weeks · ~10–12 hours/week

## Starting point

This plan builds on hands-on work across ML, RAG and agent frameworks, and goes deeper on three areas that matter most for production AI systems: evals, reliability and inference infrastructure.

| Area | Work so far | Focus in this plan |
| --- | --- | --- |
| Foundations | Python, linear algebra, calculus, probability, classical ML, deep learning, transformers | Transformer internals from scratch (attention, KV cache) |
| Stats and Bayesian | Bayesian modeling, reliability analysis, Poisson model for soccer prediction | Apply it to eval statistics (confidence intervals, A/B on prompts) |
| LLM apps and RAG | Adaptive RAG with HyDE, BM25 hybrid and cross-encoder re-ranking; investment research tool; learning companion app | RAG evaluation, retrieval metrics, long-context vs RAG trade-offs |
| Agent frameworks | LangGraph StateGraph, CrewAI, multi-agent designs; course agent, content automation pipelines | Durable execution, tool design, MCP, failure handling, cost control |
| Claude API | Messages API, system-prompt memory injection | Tool use, streaming, prompt caching, batch, extended thinking, Agent SDK |
| AI infra | GPU basics, vLLM, FastAPI inference servers, quantization experiments | Batching, paged attention, Ray, serving trade-offs; the Inference Benchmark Dashboard |
| Evals | Studied the evals specialization | Error analysis, LLM judges, eval statistics, CI gates |
| Production / LLMOps | Flask and React apps, SQLite | Tracing, observability, CI for prompts, guardrails, deployment |

Every phase ends in one shipped artifact with numbers attached, so the result is a few finished, measured systems rather than many demos.

## What to prioritize

Stop adding frameworks and go deep on evals, reliability and inference. Over 26 weeks, finish with one flagship agent in production, an eval harness worth showing, and the Inference Benchmark Dashboard done.

Why this order:

- **Evals are the scarcest skill.** Many people can build an agent; few can prove it works, measure regressions and explain variance. A Bayesian and reliability background is a real edge here for measuring LLM systems with honest error bars.
- **Frameworks churn, primitives don't.** LangGraph and CrewAI will change. Tool calling, context management, state machines, retries and structured outputs carry over to any framework. Build a small agent loop with no framework first.
- **Agents are now mostly a context and tooling problem.** Today's frontier models are capable enough that most failures come from bad tools, bloated context or missing feedback loops, not from the model. MCP, tool design and context engineering are worth more than prompt tricks.
- **Infra knowledge separates engineers from integrators.** Knowing why latency, throughput and cost behave the way they do (batching, KV cache, quantization) is what turns an integrator into an engineer.
- **Ship fewer things, finished.** One deployed, monitored, evaluated system beats five half-built demos in a portfolio review.

Guiding rules:

1. Every phase ends with a shipped artifact, a short write-up, and a metric.
2. Build it bare first (raw API), then with a framework, then compare.
3. Measure before you optimize: no change without an eval run.
4. Reuse existing projects as test beds instead of starting new ones.
5. Spend about 70% building, 20% reading primary sources, 10% writing in public.

```mermaid
flowchart TD
    P1["1 · Agentic AI engineering<br/>Weeks 1–6<br/>Ships: Course agent v2 with MCP tools"] --> P2
    P2["2 · Evals and reliability<br/>Weeks 7–10 · biggest payoff<br/>Ships: Eval harness + eval report"] --> P3
    P3["3 · AI infra and inference<br/>Weeks 11–16<br/>Ships: Inference Benchmark Dashboard"] --> P4
    P4["4 · Post-training<br/>Weeks 17–20<br/>Ships: Fine-tuned model beating a prompted baseline"] --> P5
    P5["5 · LLMOps + capstone<br/>Weeks 21–26<br/>Ships: Flagship live with tracing, CI evals, guardrails"]
    style P2 stroke-width:3px
```

## Phase 1 — Agentic AI engineering (weeks 1–6)

Goal: understand agents from the loop up, then make the course agent production-grade. Shipped artifact: the course agent v2, with tools exposed over MCP and a failure-handling story.

| Week | Topic | Build |
| --- | --- | --- |
| 1 | The agent loop with no framework: tool calling, stop conditions, structured outputs, streaming | A ~200-line agent on the raw Claude API with 3 tools and a max-step guard |
| 2 | Context engineering: prompt caching, context compaction, memory (short-term, episodic, files), extended thinking budgets | Add caching and a memory file to the bare agent; log token cost per run |
| 3 | Tool design and MCP: writing good tool descriptions, error messages the model can act on, MCP servers and clients | Wrap the course content and quiz bank as an MCP server |
| 4 | Orchestration patterns: workflows vs agents, routing, orchestrator-workers, evaluator-optimizer, when multi-agent is worth it | Rebuild the course agent in LangGraph with a human-in-the-loop checkpoint |
| 5 | Reliability: retries, timeouts, idempotent tools, durable state, guardrails, cost and step budgets | Add checkpointing and resume to the course agent; inject failures and fix them |
| 6 | Agent SDKs and computer/browser use; compare LangGraph, CrewAI and the Claude Agent SDK on one task | Write-up: same task in 3 stacks, with lines of code, cost, latency and success rate |

Key concepts to explain out loud: ReAct, plan-and-execute, reflection, tool-choice forcing, parallel tool calls, why multi-agent systems often lose to a single well-tooled agent.

## Phase 2 — Evals and reliability (weeks 7–10)

Goal: become the person who can prove an AI system works. Shipped artifact: an open-source eval harness, plus an eval report on the course agent.

| Week | Topic | Build |
| --- | --- | --- |
| 7 | Error analysis first: read traces, do open coding, build a failure taxonomy, write the eval dataset from real failures | Collect 100 course-agent traces; label failure modes in a spreadsheet |
| 8 | Grader types: code-based checks, LLM-as-judge (rubrics, pairwise, calibration against human labels), RAG metrics (faithfulness, context recall) | Judge prompts aligned with my own labels; report agreement (Cohen's kappa) |
| 9 | Statistics for evals: confidence intervals, bootstrap, pass@k vs pass^k, variance across seeds, Bayesian A/B for prompt changes | Eval runner that reports means with intervals and flags non-significant "wins" |
| 10 | Agent evals and CI: trajectory evals, tool-call correctness, sandboxed tasks, regression gates in CI, online monitoring | GitHub Action that blocks a merge when the eval score drops |

Tools to try: Inspect (UK AISI), promptfoo, Braintrust or LangSmith, Ragas. Learn one deeply rather than all of them shallowly.

Write-up idea: "Your prompt A/B test is probably noise", a post on eval variance with real numbers from the harness.

## Phase 3 — AI infrastructure and inference (weeks 11–16)

Goal: finish the 30-day infra sprint and close the gaps from its critique (Ray, quantization depth, serving trade-offs). Shipped artifact: the Inference Benchmark Dashboard, comparing serving stacks on cost, latency and quality.

| Week | Topic | Build |
| --- | --- | --- |
| 11 | Transformer inference internals: prefill vs decode, KV cache, why decode is memory-bound, FLOPs and bandwidth math | Back-of-envelope calculator: tokens/sec and memory for a given model and GPU |
| 12 | Serving engines: vLLM (paged attention, continuous batching), SGLang, TensorRT-LLM, llama.cpp; prefix caching, speculative decoding | Serve a 7–8B open model on a rented GPU with vLLM; load-test it |
| 13 | Quantization in depth: INT8/INT4, GPTQ, AWQ, FP8, GGUF; measuring the quality drop with the Phase 2 harness | Same model at 3 precisions: latency, memory and eval score side by side |
| 14 | Distributed and scaling: tensor vs pipeline parallelism, Ray Serve, autoscaling, GPU scheduling on Kubernetes (basics) | Ray Serve deployment with 2 replicas and an autoscaling policy |
| 15 | Cost engineering: API vs self-hosted break-even, model routing (small model first, escalate), caching layers, batch APIs | Router that sends easy requests to a small model; measure cost saved vs quality lost |
| 16 | Capstone | Inference Benchmark Dashboard: TTFT, tokens/sec, p95 latency, $/1M tokens and eval score per configuration |

Keep GPU spend low: rent by the hour on Modal, RunPod or Lambda, and script the setup so it can be torn down.

## Phase 4 — Post-training and model customization (weeks 17–20)

Goal: know when fine-tuning beats prompting and RAG, and be able to do it cheaply. Shipped artifact: a fine-tuned small model that beats a prompted baseline on one narrow task, as measured by the harness.

| Week | Topic | Build |
| --- | --- | --- |
| 17 | When to fine-tune (and when not to); synthetic data generation and filtering; data quality over quantity | Build a 2–5k example dataset by distilling a frontier model on one course-agent task |
| 18 | SFT with LoRA/QLoRA using Hugging Face TRL or Unsloth; overfitting, eval splits, hyperparameters that matter | Fine-tune a 1–8B model; compare to the prompted baseline |
| 19 | Preference tuning: DPO and its variants; reward models in concept | DPO pass on judged pairs; check whether it helps or hurts |
| 20 | RL for LLMs: RLHF vs RL from verifiable rewards (GRPO), why reasoning models work, reward hacking | Small GRPO run on a verifiable task (for example, math or soccer-score prediction format) |

The aim isn't to become a research scientist: reason clearly about cost, data and evals, and run one experiment end to end.

## Phase 5 — Production LLMOps, security and capstone (weeks 21–26)

Goal: run an AI system the way a company would. Shipped artifact: one flagship system deployed with tracing, evals in CI, guardrails and a cost dashboard.

| Week | Topic | Build |
| --- | --- | --- |
| 21 | Observability: OpenTelemetry for LLMs, tracing tool calls, Langfuse or LangSmith, logging prompts and costs | Full tracing on the flagship system |
| 22 | Security: prompt injection (direct and indirect), tool permissioning, data exfiltration, sandboxing code execution, PII handling | Red-team my own agent; fix the top 3 issues and document them |
| 23 | Deployment: containers, queues for long-running agents, rate limits, fallbacks across providers, feature flags for prompts | Docker + a task queue; provider fallback on errors |
| 24–26 | Capstone: harden and launch the flagship | Public demo, README with architecture diagram, eval report, cost per task, a postmortem of one real incident |

Flagship pick: the **course agent**, an AI agent that delivers, assesses and certifies learners through a training course. It has a clear success metric (learner pass rate) and exercises agents, evals and production concerns together.

## Portfolio map

By week 26 there are three anchor projects, each showing one specialization.

| Specialization | Lead project | Supporting evidence | Skills demonstrated |
| --- | --- | --- | --- |
| Evals and reliability | Eval harness + course-agent eval report | Variance write-up; judge-human agreement numbers | Dataset design, judge bias, statistical significance |
| AI infrastructure | Inference Benchmark Dashboard | Quantization comparison; Ray Serve deployment | KV cache, batching, GPU memory math, cost trade-offs |
| Applied agent delivery | Course agent in production | Framework comparison write-up; security red-team notes | Scoping, shipping, debugging in production |

Other projects (soccer prediction, investment research, YouTube pipelines) stay as test beds and side material: soccer data for evals with verifiable outcomes, investment research for RAG over filings.

## Core resources

| Phase | Read or watch | Docs to live in |
| --- | --- | --- |
| 1 Agents | Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) and its engineering posts on context engineering and tool writing; Chip Huyen, *AI Engineering* (O'Reilly) | Claude API docs (tool use, prompt caching); [Model Context Protocol](https://modelcontextprotocol.io); LangGraph docs |
| 2 Evals | Hamel Husain and Shreya Shankar's writing and course on LLM evals; Anthropic's guidance on statistical approaches to evals | [Inspect](https://inspect.aisi.org.uk) docs; promptfoo docs |
| 3 Infra | vLLM paper (PagedAttention); Hugging Face LLM inference and quantization guides; Stanford CS336 lectures (systems parts) | [vLLM docs](https://docs.vllm.ai); Ray Serve docs |
| 4 Post-training | Hugging Face TRL docs and course; DPO paper; DeepSeek-R1 paper (GRPO) | TRL / Unsloth docs |
| 5 LLMOps | OWASP Top 10 for LLM Applications; Langfuse or LangSmith guides | OpenTelemetry GenAI conventions |

## Weekly rhythm (~10–12 hours)

| Block | Hours | What |
| --- | --- | --- |
| Learn | 2–3 | Read the week's primary source; take notes |
| Build | 6–7 | The week's build, committed to GitHub |
| Measure | 1 | Run evals or benchmarks; record the number in [PROGRESS.md](PROGRESS.md) |
| Share | 1 | A short post on what broke and what I learned |

Checkpoint every 2 weeks: if more than a week behind, cut scope from the build rather than skipping the measure step.
