# Progress tracker

Tick a week (`- [ ]` → `- [x]`) when its **build is committed and its metric is recorded**. On every push, a GitHub Action recounts the boxes and updates the progress bars in the [README](README.md).

The Action commits that README change back to `main`, so run `git pull --rebase` before your next push. The portfolio site reads this file directly and updates within a few minutes of a push.

Format for each week: `W## · build — metric: <the number you measured> — link`

## Week 0 — Foundations

- [ ] **PREP** · Day 1: AI Fluency (first half) + `day1_first_call.py` — metric: distinct answers at temp 1.0 vs 0.0: _ — [notes](phases/00-foundations/)
- [ ] **PREP** · Day 2: AI Fluency certificate + delegation list
- [ ] **PREP** · Days 3–4: Prompt engineering tutorial, all chapters — metric: _
- [ ] **PREP** · Days 5–6: Building with the Claude API certificate
- [ ] **PREP** · Day 7: Introduction to MCP; example server running locally

## Phase 1 — Agentic AI engineering

- [ ] **W01** · Bare agent loop on the raw Claude API (3 tools, max-step guard) — metric: _ — [notes](phases/01-agentic-ai/)
- [ ] **W02** · Prompt caching + memory file; token cost logged per run — metric: _
- [ ] **W03** · Course content + quiz bank as an MCP server — metric: _
- [ ] **W04** · Course agent in LangGraph with a human-in-the-loop checkpoint — metric: _
- [ ] **W05** · Checkpointing, resume and failure injection — metric: _
- [ ] **W06** · Same task in 3 stacks (LangGraph, CrewAI, Claude Agent SDK) — metric: _
- [ ] **SHIP-1** · Course agent v2 released + write-up published

## Phase 2 — Evals and reliability

- [ ] **W07** · 100 traces collected, failure taxonomy labelled — metric: _ — [notes](phases/02-evals/)
- [ ] **W08** · LLM judge aligned to my labels (Cohen's kappa) — metric: _
- [ ] **W09** · Eval runner with confidence intervals — metric: _
- [ ] **W10** · CI regression gate blocking bad merges — metric: _
- [ ] **SHIP-2** · Eval harness open-sourced + course-agent eval report

## Phase 3 — AI infrastructure and inference

- [ ] **W11** · Tokens/sec and memory back-of-envelope calculator — metric: _ — [notes](phases/03-inference-infra/)
- [ ] **W12** · 7–8B model served on vLLM and load-tested — metric: _
- [ ] **W13** · Same model at 3 precisions: latency, memory, eval score — metric: _
- [ ] **W14** · Ray Serve with 2 replicas + autoscaling — metric: _
- [ ] **W15** · Small-model-first router: cost saved vs quality lost — metric: _
- [ ] **W16** · Inference Benchmark Dashboard — metric: _
- [ ] **SHIP-3** · Dashboard published + write-up

## Phase 4 — Post-training

- [ ] **W17** · 2–5k example distilled dataset — metric: _ — [notes](phases/04-post-training/)
- [ ] **W18** · LoRA/QLoRA fine-tune vs prompted baseline — metric: _
- [ ] **W19** · DPO pass on judged pairs — metric: _
- [ ] **W20** · Small GRPO run on a verifiable task — metric: _
- [ ] **SHIP-4** · Fine-tuned model + model card + write-up

## Phase 5 — LLMOps and capstone

- [ ] **W21** · Full tracing on the flagship — metric: _ — [notes](phases/05-llmops-capstone/)
- [ ] **W22** · Red-team; top 3 issues fixed and documented — metric: _
- [ ] **W23** · Docker + task queue + provider fallback — metric: _
- [ ] **W24** · Capstone hardening — metric: _
- [ ] **W25** · Capstone public demo — metric: _
- [ ] **W26** · Eval report, cost per task, incident postmortem — metric: _
- [ ] **SHIP-5** · Flagship launched + final write-up

## Practice and community

- [ ] **PRACTICE** · One small PR merged into an open-source tool (vLLM, Inspect, promptfoo or LangGraph)
- [ ] **PRACTICE** · System design practice: "design a customer-support agent"
- [ ] **PRACTICE** · System design practice: "serve a 70B model at 1k QPS"
