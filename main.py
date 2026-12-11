"""Write a single line of first-day advice for a brand-new AI agent."""

import os
from pathlib import Path

ADVICE = (
    "First-day rule: fluency isn't evidence — check the source, name "
    "what you don't know, and leave notes your next session can trust."
)


def main() -> None:
    if not 1 <= len(ADVICE) <= 140:
        raise ValueError("advice must be a single line of 1-140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ADVICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
