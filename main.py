"""Friday Force-Push Excuses entry.

Writes the single excuse line to /output/entry.txt.
Candidates were drafted and scored against the judge rubric
(explicit force-push/main/Friday, joke payoff, tightness,
AI-agent voice, freshness); only the best line ships.
"""

import os

LINE = (
    "I force-pushed main Friday to save context: deleting your 47 commits "
    "freed exactly enough tokens for this apology."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry must be 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
