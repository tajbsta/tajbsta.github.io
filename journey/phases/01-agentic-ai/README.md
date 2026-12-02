# Phase 1 — Agentic AI engineering (weeks 1–6)

**Goal:** understand agents from the loop up, then make the course agent production-grade.
**Ships:** Course agent v2 with tools exposed over MCP and a failure-handling story.

| Week | Build | Folder | Metric |
| --- | --- | --- | --- |
| 1 | ~200-line agent on the raw Claude API, 3 tools, max-step guard | `w01-bare-agent/` | |
| 2 | Prompt caching + memory file; token cost per run | `w02-context/` | |
| 3 | Course content + quiz bank as an MCP server | `w03-mcp-server/` | |
| 4 | Course agent in LangGraph with human-in-the-loop | `w04-langgraph/` | |
| 5 | Checkpointing, resume, failure injection | `w05-reliability/` | |
| 6 | Same task in LangGraph, CrewAI and Claude Agent SDK | `w06-stack-comparison/` | |

## Reading list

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

## Check yourself

- When would a fixed workflow beat an agent for the course task, and why?
- At step 10 of the agent, what is in the context window, and what would be cut first?
- Why do tool error messages matter more for a model than for a human developer?
- What does prompt caching actually cache, and when does it stop saving money?

## Common pitfalls

- Many overlapping tools with vague names: the model can't choose between them either.
- Dumping full tool outputs into context instead of returning only what the next step needs.
- Adding a second agent before the first one has an eval.

## Concepts I can explain

- [ ] ReAct vs plan-and-execute
- [ ] Reflection / evaluator-optimizer
- [ ] Tool-choice forcing and parallel tool calls
- [ ] Prompt caching: what gets cached and when it pays off
- [ ] Why multi-agent often loses to one well-tooled agent

## Results

| Measure | Value |
| --- | --- |
| Task success rate | |
| Median cost per run | |
| Median latency | |

## Notes
