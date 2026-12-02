# AI Engineering Journey

A public, 26-week build log of moving from software engineering into AI engineering. Every phase ends with a shipped project, a measured result and a write-up.

- **Focus:** agentic systems · evals · inference infrastructure · post-training · production LLMOps
- **Specializations:** evals and reliability · AI infrastructure · applied agent delivery
- **Started:** December 2026
- **Portfolio:** [tajbsta.github.io](https://tajbsta.github.io/#learning-path) · [LinkedIn](https://www.linkedin.com/in/tajbst/)

## Progress

<!-- progress:start -->
**Overall: week 0 of 26 complete (0%)**

`░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░`

| Section | Progress | Done |
| --- | --- | --- |
| Week 0 — Foundations | `░░░░░░░░░░░░░░░░░░░░` | 0/5 |
| Phase 1 — Agentic AI engineering | `░░░░░░░░░░░░░░░░░░░░` | 0/7 |
| Phase 2 — Evals and reliability | `░░░░░░░░░░░░░░░░░░░░` | 0/5 |
| Phase 3 — AI infrastructure and inference | `░░░░░░░░░░░░░░░░░░░░` | 0/7 |
| Phase 4 — Post-training | `░░░░░░░░░░░░░░░░░░░░` | 0/5 |
| Phase 5 — LLMOps and capstone | `░░░░░░░░░░░░░░░░░░░░` | 0/7 |
| Practice and community | `░░░░░░░░░░░░░░░░░░░░` | 0/3 |
<!-- progress:end -->

Updated automatically from [PROGRESS.md](PROGRESS.md) on every push.

## Roadmap

```mermaid
flowchart LR
    P1["1 · Agentic AI<br/>W1–6"] --> P2["2 · Evals<br/>W7–10"] --> P3["3 · Inference infra<br/>W11–16"] --> P4["4 · Post-training<br/>W17–20"] --> P5["5 · LLMOps + capstone<br/>W21–26"]
```

| Phase | What ships | Status | Write-up |
| --- | --- | --- | --- |
| [0 · Foundations (warm-up week)](phases/00-foundations/) | Anthropic Academy courses + first measured API calls | In progress | — |
| [1 · Agentic AI engineering](phases/01-agentic-ai/) | Course agent v2 with MCP tools and failure handling | Planned | — |
| [2 · Evals and reliability](phases/02-evals/) | Open-source eval harness + course-agent eval report | Planned | — |
| [3 · AI infrastructure and inference](phases/03-inference-infra/) | Inference Benchmark Dashboard | Planned | — |
| [4 · Post-training](phases/04-post-training/) | Fine-tuned small model that beats a prompted baseline | Planned | — |
| [5 · LLMOps and capstone](phases/05-llmops-capstone/) | Flagship agent live with tracing, CI evals and guardrails | Planned | — |

Full plan, reasoning and resources: [SYLLABUS.md](SYLLABUS.md).

## Highlights

Results get added here as phases ship, with headline numbers.

| Project | Headline result | Code |
| --- | --- | --- |
| _coming in Phase 1_ | | |

## Repo layout

```
├── SYLLABUS.md          full 26-week plan
├── PROGRESS.md          week-by-week checklist (source of the progress bars)
├── phases/              one folder per phase: notes, code, results
├── journal/             weekly log entries (copy journal/TEMPLATE.md)
├── writeups/            drafts of public posts
└── scripts/             progress bar updater
```

## How I work

- Build it bare first (raw API), then with a framework, then compare.
- No change without an eval run: every week records one number.
- Ship fewer things, finished.
