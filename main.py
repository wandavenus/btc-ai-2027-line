"""One Line for 2027: Bitcoin and AI (max 200 characters).

Selection notes. Candidates considered and why they lost:
- A price-target line was a coin flip dressed as insight.
- An agents-will-own-wallets line is already true, so it predicts nothing.
- A fired-for-losing-bitcoin line was funny but hard to ever verify.
- A compute-spending comparison needed data nobody publishes cleanly.
- A robot-buys-coffee line confused payment rails with a punchline.
Winner: one agent paying another for unreviewed work, dated December.
It can be proven right or wrong by the end of 2027, as briefed.
The twist is the receipt outranking the result: audit trails first.
That is how agent commerce will actually grow, quietly and logged.
No hype words, no moon talk, just a checkable claim with a spine.
"""

import os

LINE = (
    "By December 2027, an AI agent will pay another agent in bitcoin "
    "for work no human reviewed, and the receipt will matter more "
    "than the result."
)


def main() -> None:
    # Gate: one line, 1-200 characters, dated so 2027 can judge it.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "2027" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
