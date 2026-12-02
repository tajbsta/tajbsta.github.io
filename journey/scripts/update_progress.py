#!/usr/bin/env python3
"""Count ticked boxes in PROGRESS.md and rewrite the progress block in README.md.

Run locally with `python scripts/update_progress.py`, or let the GitHub Action do it on push.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROGRESS = ROOT / "PROGRESS.md"
README = ROOT / "README.md"
START, END = "<!-- progress:start -->", "<!-- progress:end -->"

ITEM = re.compile(r"^- \[( |x|X)\] \*\*(W\d+|SHIP-\d+|PRACTICE|PREP)\*\*")


def bar(done: int, total: int, width: int = 20) -> str:
    filled = round(width * done / total) if total else 0
    return "█" * filled + "░" * (width - filled)


def main() -> None:
    sections: list[tuple[str, int, int]] = []
    current = None
    for line in PROGRESS.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            current = [line[3:].strip(), 0, 0]
            sections.append(current)
            continue
        m = ITEM.match(line)
        if m and current is not None:
            current[2] += 1
            if m.group(1).lower() == "x":
                current[1] += 1

    weeks_done = weeks_total = 0
    for line in PROGRESS.read_text(encoding="utf-8").splitlines():
        m = ITEM.match(line)
        if m and m.group(2).startswith("W"):
            weeks_total += 1
            weeks_done += m.group(1).lower() == "x"

    rows = ["| Section | Progress | Done |", "| --- | --- | --- |"]
    for name, done, total in sections:
        rows.append(f"| {name} | `{bar(done, total)}` | {done}/{total} |")

    pct = round(100 * weeks_done / weeks_total) if weeks_total else 0
    block = "\n".join(
        [
            START,
            f"**Overall: week {weeks_done} of {weeks_total} complete ({pct}%)**",
            "",
            f"`{bar(weeks_done, weeks_total, 30)}`",
            "",
            *rows,
            END,
        ]
    )

    text = README.read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, flags=re.S)
    if new != text:
        README.write_text(new, encoding="utf-8")
        print(f"README updated: {weeks_done}/{weeks_total} weeks")
    else:
        print("README already up to date")


if __name__ == "__main__":
    main()
