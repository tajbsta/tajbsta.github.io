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

### Phase 1 reading list

| Week | Resource | Type | Why it matters |
| --- | --- | --- | --- |
| 1 | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (Anthropic) | Article | Workflows vs agents and the five core patterns: the map for this whole phase |
| 1 | [ReAct: Synergizing Reasoning and Acting](https://arxiv.org/abs/2210.03629) | Paper | The reason-then-act loop most agents still use |
| 1 | [Claude API docs](https://docs.claude.com): tool use, stop reasons, streaming | Docs | Tool schemas, `tool_choice`, parallel tool calls |
| 2 | [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (Anthropic) | Article | Context as a finite budget: compaction, note-taking, sub-agents |
| 2 | [Lost in the Middle](https://arxiv.org/abs/2307.03172) | Paper | Why where information sits in a long context changes recall |
| 2 | Claude API docs: prompt caching, extended thinking | Docs | The cost and latency levers measured this week |
| 3 | [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (Anthropic) | Article | Tool naming, token-efficient responses, actionable error messages |
| 3 | [Model Context Protocol docs](https://modelcontextprotocol.io) | Docs / spec | Everything needed to build the course MCP server |
| 4 | LangGraph docs: persistence and human-in-the-loop | Docs | Checkpointers, interrupts, resuming a graph |
| 4 | "How we built our multi-agent research system" on [Anthropic Engineering](https://www.anthropic.com/engineering) | Article | When multi-agent pays off, and what it costs in tokens |
| 5 | [Reflexion](https://arxiv.org/abs/2303.11366) | Paper | Self-critique loops, and where they stop helping |
| 5 | "Effective harnesses for long-running agents" on [Anthropic Engineering](https://www.anthropic.com/engineering) | Article | Keeping progress durable across many context windows |
| 6 | "Building agents with the Claude Agent SDK" on [Anthropic Engineering](https://www.anthropic.com/engineering) | Article | The third stack in the comparison |
| 6 | Chip Huyen, *AI Engineering* (O'Reilly), agents chapter | Book | A vendor-neutral view to balance the Anthropic material |

### Check yourself

- When would a fixed workflow beat an agent for the course task, and why?
- At step 10 of the agent, what is in the context window, and what would be cut first?
- Why do tool error messages matter more for a model than for a human developer?
- What does prompt caching actually cache, and when does it stop saving money?

### Common pitfalls

- Many overlapping tools with vague names: the model can't choose between them either.
- Dumping full tool outputs into context instead of returning only what the next step needs.
- Adding a second agent before the first one has an eval.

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

### Phase 2 reading list

| Week | Resource | Type | Why it matters |
| --- | --- | --- | --- |
| 7 | [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) (Hamel Husain) | Article | Evals as part of the development loop, with a worked example |
| 7 | [AI Evals FAQ](https://hamel.dev/blog/posts/evals-faq/) (Husain and Shankar) | Guide | Trace review, error analysis, open and axial coding |
| 8 | [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685) | Paper | Position, verbosity and self-preference biases in judges |
| 8 | [Who Validates the Validators?](https://arxiv.org/abs/2404.12272) | Paper | Aligning LLM judges with human labels |
| 9 | [A statistical approach to model evaluations](https://www.anthropic.com/engineering/statistical-approach-to-model-evals) (Anthropic) | Article | Standard errors, clustering, paired comparisons, power |
| 9 | [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) (Evan Miller) | Paper | The full statistics behind the article above |
| 9 | [Don't use the CLT in LLM evals with fewer than a few hundred datapoints](https://arxiv.org/abs/2503.01747) | Paper | Small-sample and Bayesian alternatives for small eval sets |
| 10 | [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (Anthropic) | Article | Tasks, trials, transcripts vs outcomes, pass@k vs pass^k |
| 10 | [Inspect](https://inspect.aisi.org.uk) and [promptfoo](https://www.promptfoo.dev) docs | Docs | Harness structure and CI integration |

### Check yourself

- How many eval examples are needed to detect a 5-point improvement with 80% power?
- What's the difference between pass@k and pass^k, and which one matters to a learner using the course agent?
- At what judge-human agreement is the judge trustworthy, and how was it measured?
- Why compare two prompts on the same examples (paired) rather than on separate samples?

### Common pitfalls

- Generic metrics (ROUGE, "helpfulness 1–10") instead of failure modes found in real traces.
- Writing a judge prompt before reading at least 50 traces.
- Reporting one run with no interval, then calling a 2-point change a win.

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

### Phase 3 reading list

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

### Check yourself

- Work out the KV cache size for an 8B model at 8k context and batch 16. Show the arithmetic.
- Why is decoding memory-bound while prefill is compute-bound?
- When does continuous batching help, and what does it cost in time to first token?
- At what monthly volume does self-hosting beat an API for this workload?

### Common pitfalls

- Benchmarking only at batch size 1, which hides what serving engines are good at.
- Reporting throughput without latency percentiles (p50, p95).
- Leaving rented GPUs running: script teardown from day one.

## Phase 4 — Post-training and model customization (weeks 17–20)

Goal: know when fine-tuning beats prompting and RAG, and be able to do it cheaply. Shipped artifact: a fine-tuned small model that beats a prompted baseline on one narrow task, as measured by the harness.

| Week | Topic | Build |
| --- | --- | --- |
| 17 | When to fine-tune (and when not to); synthetic data generation and filtering; data quality over quantity | Build a 2–5k example dataset by distilling a frontier model on one course-agent task |
| 18 | SFT with LoRA/QLoRA using Hugging Face TRL or Unsloth; overfitting, eval splits, hyperparameters that matter | Fine-tune a 1–8B model; compare to the prompted baseline |
| 19 | Preference tuning: DPO and its variants; reward models in concept | DPO pass on judged pairs; check whether it helps or hurts |
| 20 | RL for LLMs: RLHF vs RL from verifiable rewards (GRPO), why reasoning models work, reward hacking | Small GRPO run on a verifiable task (for example, math or soccer-score prediction format) |

The aim isn't to become a research scientist: reason clearly about cost, data and evals, and run one experiment end to end.

### Phase 4 reading list

| Week | Resource | Type | Why it matters |
| --- | --- | --- | --- |
| 17 | [Reinforcement Learning from Human Feedback](https://rlhfbook.com) (Nathan Lambert), intro and instruction-tuning chapters | Free book | The clearest map of modern post-training |
| 17 | [Training language models to follow instructions (InstructGPT)](https://arxiv.org/abs/2203.02155) | Paper | The canonical SFT, reward model, RL recipe |
| 18 | [LoRA](https://arxiv.org/abs/2106.09685) and [QLoRA](https://arxiv.org/abs/2305.14314) | Papers | What rank, alpha and 4-bit base weights actually do |
| 18 | [Hugging Face LLM Course](https://huggingface.co/learn/llm-course), chapter 3, and the [smol course](https://huggingface.co/learn/smol-course) | Course | Hands-on fine-tuning with datasets, Trainer and TRL |
| 18 | [TRL docs](https://huggingface.co/docs/trl) and [Unsloth docs](https://docs.unsloth.ai) | Docs | SFTTrainer, DPOTrainer, GRPOTrainer; fast single-GPU training |
| 19 | [Direct Preference Optimization](https://arxiv.org/abs/2305.18290) | Paper | Preference tuning without a separate reward model |
| 19 | RLHF book: reward modeling and direct alignment chapters | Free book | Where DPO fits, and its known failure modes |
| 20 | [DeepSeekMath (introduces GRPO)](https://arxiv.org/abs/2402.03300) and [DeepSeek-R1](https://arxiv.org/abs/2501.12948) | Papers | RL from verifiable rewards and why reasoning models work |
| 20 | [Post-training an LLM for reasoning with GRPO in TRL](https://huggingface.co/learn/cookbook/fine_tuning_llm_grpo_trl) | Tutorial | A runnable starting point for the GRPO run |

### Check yourself

- For the course task, when would fine-tuning be worse than better prompting or RAG?
- What do LoRA rank and alpha control, and what happens if rank is too low?
- How does DPO differ from training a reward model and running PPO?
- What would reward hacking look like in the GRPO run, and how would it be caught?

### Common pitfalls

- Eval examples leaking into synthetic training data.
- Comparing against a weak baseline prompt, which flatters the fine-tune.
- Training before a held-out eval set exists.

## Phase 5 — Production LLMOps, security and capstone (weeks 21–26)

Goal: run an AI system the way a company would. Shipped artifact: one flagship system deployed with tracing, evals in CI, guardrails and a cost dashboard.

| Week | Topic | Build |
| --- | --- | --- |
| 21 | Observability: OpenTelemetry for LLMs, tracing tool calls, Langfuse or LangSmith, logging prompts and costs | Full tracing on the flagship system |
| 22 | Security: prompt injection (direct and indirect), tool permissioning, data exfiltration, sandboxing code execution, PII handling | Red-team my own agent; fix the top 3 issues and document them |
| 23 | Deployment: containers, queues for long-running agents, rate limits, fallbacks across providers, feature flags for prompts | Docker + a task queue; provider fallback on errors |
| 24–26 | Capstone: harden and launch the flagship | Public demo, README with architecture diagram, eval report, cost per task, a postmortem of one real incident |

Flagship pick: the **course agent**, an AI agent that delivers, assesses and certifies learners through a training course. It has a clear success metric (learner pass rate) and exercises agents, evals and production concerns together.

### Phase 5 reading list

| Week | Resource | Type | Why it matters |
| --- | --- | --- | --- |
| 21 | [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai) | Spec | Standard span names and attributes for model calls, tools and agents |
| 21 | [Langfuse docs](https://langfuse.com/docs) (or LangSmith docs) | Docs | Tracing, cost tracking and linking traces to eval scores |
| 22 | [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) | Standard | The threat checklist for the red-team week; use the latest edition |
| 22 | [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) (Simon Willison) | Article | Private data + untrusted content + outbound access = exfiltration risk |
| 22 | [Agentic AI and Security](https://martinfowler.com/articles/agentic-ai-security.html) (martinfowler.com) | Article | Practical mitigations: sandboxing, least privilege, human approval |
| 23 | Chip Huyen, *AI Engineering*, architecture and deployment chapters | Book | Gateways, caching, routing and fallbacks in one place |
| 24–26 | "A postmortem of three recent issues" on [Anthropic Engineering](https://www.anthropic.com/engineering) | Article | A model for the incident write-up |
| 24–26 | [Postmortem Culture](https://sre.google/sre-book/postmortem-culture/) (Google SRE book) | Book chapter | Blameless postmortem structure |

### Check yourself

- Which legs of the lethal trifecta does the course agent have, and which one can be removed?
- Pick one failed request: is every model call, tool call, token count and cost visible in its trace?
- What are the p50 and p95 cost per task?
- How can a bad prompt change be rolled back in under five minutes?

### Common pitfalls

- Logging learner PII in traces.
- Treating a guardrail product as the only defense against prompt injection.
- Changing prompts in production with no version history or rollback.

## Portfolio map

By week 26 there are three anchor projects, each showing one specialization.

| Specialization | Lead project | Supporting evidence | Skills demonstrated |
| --- | --- | --- | --- |
| Evals and reliability | Eval harness + course-agent eval report | Variance write-up; judge-human agreement numbers | Dataset design, judge bias, statistical significance |
| AI infrastructure | Inference Benchmark Dashboard | Quantization comparison; Ray Serve deployment | KV cache, batching, GPU memory math, cost trade-offs |
| Applied agent delivery | Course agent in production | Framework comparison write-up; security red-team notes | Scoping, shipping, debugging in production |

Other projects (soccer prediction, investment research, YouTube pipelines) stay as test beds and side material: soccer data for evals with verifiable outcomes, investment research for RAG over filings.

## Core resources

The essentials at a glance. Each phase above has a full week-by-week reading list with self-check questions.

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
