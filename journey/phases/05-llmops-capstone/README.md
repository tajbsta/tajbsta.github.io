# Phase 5 — Production LLMOps, security and capstone (weeks 21–26)

**Goal:** run an AI system the way a company would.
**Ships:** The course agent live in production with tracing, evals in CI, guardrails and a cost dashboard.

| Week | Build | Folder | Metric |
| --- | --- | --- | --- |
| 21 | Full tracing (OpenTelemetry / Langfuse or LangSmith) | `w21-observability/` | |
| 22 | Red-team; fix top 3 issues | `w22-security/` | |
| 23 | Docker, task queue, provider fallback | `w23-deployment/` | |
| 24–26 | Harden and launch the flagship | `capstone/` | |

## Reading list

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

## Check yourself

- Which legs of the lethal trifecta does the course agent have, and which one can be removed?
- Pick one failed request: is every model call, tool call, token count and cost visible in its trace?
- What are the p50 and p95 cost per task?
- How can a bad prompt change be rolled back in under five minutes?

## Common pitfalls

- Logging learner PII in traces.
- Treating a guardrail product as the only defense against prompt injection.
- Changing prompts in production with no version history or rollback.

## Capstone checklist

- [ ] Public demo link
- [ ] Architecture diagram in the project README
- [ ] Eval report with confidence intervals
- [ ] Cost per task
- [ ] Postmortem of one real incident

## Security findings

| Issue | Severity | Fix | Status |
| --- | --- | --- | --- |
| | | | |

## Results

| Measure | Value |
| --- | --- |
| Active users | |
| Learner pass rate | |
| Cost per learner | |
| p95 latency | |
