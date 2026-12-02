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
