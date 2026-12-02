# Phase 2 — Evals and reliability (weeks 7–10)

**Goal:** be able to prove an AI system works, and say how sure I am.
**Ships:** Open-source eval harness + an eval report on the course agent.

| Week | Build | Folder | Metric |
| --- | --- | --- | --- |
| 7 | 100 traces, failure taxonomy, eval dataset from real failures | `w07-error-analysis/` | |
| 8 | LLM judge calibrated against my labels | `w08-graders/` | Cohen's kappa: |
| 9 | Eval runner with bootstrap CIs, pass@k vs pass^k | `w09-eval-stats/` | |
| 10 | CI regression gate (GitHub Action) | `w10-ci-gate/` | |

## Reading list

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

## Check yourself

- How many eval examples are needed to detect a 5-point improvement with 80% power?
- What's the difference between pass@k and pass^k, and which one matters to a learner using the course agent?
- At what judge-human agreement is the judge trustworthy, and how was it measured?
- Why compare two prompts on the same examples (paired) rather than on separate samples?

## Common pitfalls

- Generic metrics (ROUGE, "helpfulness 1–10") instead of failure modes found in real traces.
- Writing a judge prompt before reading at least 50 traces.
- Reporting one run with no interval, then calling a 2-point change a win.

## Concepts I can explain

- [ ] Open coding → failure taxonomy
- [ ] Judge bias (position, verbosity, self-preference) and how to check for it
- [ ] Confidence intervals and bootstrap on eval scores
- [ ] pass@k vs pass^k
- [ ] Trajectory evals for agents

## Results

| Measure | Value |
| --- | --- |
| Eval dataset size | |
| Judge–human agreement | |
| Course agent score (95% CI) | |

## Notes
