# Week 0 — Foundations (before Phase 1)

**Goal:** a solid mental model of how LLMs behave and how the Claude API works, so Phase 1 starts from building rather than reading docs.
**Time:** about 15–20 hours over one week. Courses are free at [anthropic.skilljar.com](https://anthropic.skilljar.com).

## Day-by-day plan

| Day | Learn | Do | Done when |
| --- | --- | --- | --- |
| 1 | AI Fluency: Framework & Foundations, first half | `day1_first_call.py`: tokens, cost and randomness | You can explain why the same prompt gives different answers |
| 2 | AI Fluency, second half; Claude 101 (skim) | Write down 3 tasks you'd delegate to AI and 3 you wouldn't, with reasons | Course certificate |
| 3 | [Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial), chapters 1–4 | Run every exercise in the notebooks | All chapter 1–4 exercises pass |
| 4 | Prompt tutorial, chapters 5–9 + appendix | Rewrite one prompt from an old project using what you learned; compare outputs side by side | Before/after saved in this folder |
| 5–6 | [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) | Follow along in code; focus on tool use and streaming | Course certificate |
| 7 | Introduction to Model Context Protocol | Run an example MCP server locally | You can explain tools vs resources vs prompts in MCP |

## Core ideas to own by the end of the week

- [ ] Tokens, the context window, and why cost and latency scale with them
- [ ] The Messages API is stateless: you resend the conversation every call
- [ ] System prompt vs user turns, and what each is for
- [ ] Temperature and sampling: why outputs vary, and why that makes evals necessary
- [ ] Structured output: getting reliable JSON back
- [ ] Tool use: the model asks, your code runs the tool, you send the result back

## Exercises

| File | What it does |
| --- | --- |
| [`day1_first_call.py`](day1_first_call.py) | First API call; prints tokens and cost; measures how often answers change across runs |

## Notes
