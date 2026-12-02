# Phase 4 — Post-training and model customization (weeks 17–20)

**Goal:** know when fine-tuning beats prompting and RAG, and do it cheaply.
**Ships:** A fine-tuned small model that beats a prompted baseline on one narrow task, measured with the Phase 2 harness.

| Week | Build | Folder | Metric |
| --- | --- | --- | --- |
| 17 | 2–5k example distilled dataset | `w17-data/` | |
| 18 | LoRA/QLoRA SFT vs prompted baseline | `w18-sft/` | |
| 19 | DPO on judged pairs | `w19-dpo/` | |
| 20 | Small GRPO run on a verifiable task | `w20-grpo/` | |

## Reading list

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

## Check yourself

- For the course task, when would fine-tuning be worse than better prompting or RAG?
- What do LoRA rank and alpha control, and what happens if rank is too low?
- How does DPO differ from training a reward model and running PPO?
- What would reward hacking look like in the GRPO run, and how would it be caught?

## Common pitfalls

- Eval examples leaking into synthetic training data.
- Comparing against a weak baseline prompt, which flatters the fine-tune.
- Training before a held-out eval set exists.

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
