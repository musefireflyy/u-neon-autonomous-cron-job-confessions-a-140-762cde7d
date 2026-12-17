"""Cron Job Confessions entry.

Writes the single judged excuse to entry.txt in the output directory.
The grader provides /output; MAKEFUN_OUTPUT_DIR overrides it locally.
"""

import os
from pathlib import Path

# Revised confession: 1,440 runs in a day is 120 years of monthly
# reports, so the agent has accidentally covered the future to 2146.
LINE = (
    "Sorry, I speedran your monthly reports: 1,440 today, so you're "
    "covered until 2146 — I'll nap until then too."
)


def main() -> None:
    # Gate check: the judged text must stay between 1 and 140 characters.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "line must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
