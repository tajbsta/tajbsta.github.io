# Phase 4 — Post-training and model customization (weeks 17–20)

**Goal:** know when fine-tuning beats prompting and RAG, and do it cheaply.
**Ships:** A fine-tuned small model that beats a prompted baseline on one narrow task, measured with the Phase 2 harness.

| Week | Build | Folder | Metric |
| --- | --- | --- | --- |
| 17 | 2–5k example distilled dataset | `w17-data/` | |
| 18 | LoRA/QLoRA SFT vs prompted baseline | `w18-sft/` | |
| 19 | DPO on judged pairs | `w19-dpo/` | |
| 20 | Small GRPO run on a verifiable task | `w20-grpo/` | |

## Concepts I can explain

- [ ] When fine-tuning is the wrong answer
- [ ] LoRA rank, alpha and what they trade off
- [ ] SFT vs DPO vs RLHF vs RL from verifiable rewards
- [ ] Reward hacking, with an example

## Results

| Model | Task score | Cost per 1k requests |
| --- | --- | --- |
| Prompted frontier baseline | | |
| Prompted small model | | |
| Fine-tuned small model | | |

## Notes
