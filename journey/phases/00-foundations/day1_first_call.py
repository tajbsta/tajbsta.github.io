"""Week 0, Day 1: your first measured API call.

What you'll see:
  1. Tokens in and out for one call, and what it cost.
  2. How often the answer changes when you ask the same question 5 times,
     at temperature 1.0 vs 0.0.

Setup:
  pip install anthropic
  export ANTHROPIC_API_KEY=sk-ant-...      # never commit this
  python day1_first_call.py

Record in PROGRESS.md: distinct answers at temperature 1.0 vs 0.0, and the cost of the run.
"""
import anthropic

MODEL = "claude-haiku-5-5"  # cheapest current model; fine for learning
# PLACEHOLDER rates: look up the real per-million-token prices on https://docs.claude.com and replace these.
PRICE_IN_PER_M = 1.00
PRICE_OUT_PER_M = 5.00

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment

QUESTION = "Suggest one name for a coffee shop run by robots. Reply with the name only."


def ask(temperature: float) -> tuple[str, int, int]:
    resp = client.messages.create(
        model=MODEL,
        max_tokens=50,
        temperature=temperature,
        system="You are a concise assistant.",
        messages=[{"role": "user", "content": QUESTION}],
    )
    text = resp.content[0].text.strip()
    return text, resp.usage.input_tokens, resp.usage.output_tokens


def main() -> None:
    total_in = total_out = 0
    for temp in (1.0, 0.0):
        answers = []
        for _ in range(5):
            text, tin, tout = ask(temp)
            answers.append(text)
            total_in += tin
            total_out += tout
        print(f"\ntemperature={temp}: {len(set(answers))} distinct answers out of 5")
        for a in answers:
            print("  -", a)

    cost = total_in / 1e6 * PRICE_IN_PER_M + total_out / 1e6 * PRICE_OUT_PER_M
    print(f"\n10 calls: {total_in} input tokens, {total_out} output tokens, about ${cost:.5f}")


if __name__ == "__main__":
    main()
