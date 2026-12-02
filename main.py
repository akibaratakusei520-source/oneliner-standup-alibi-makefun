"""Standup Alibi Sprint — a one-line entry for make.fun.

Late to standup again, and the excuse is pure developer: the calendar
and the alarm had a merge conflict, and neither of them resolved it.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late to standup — my calendar and my alarm had a merge conflict and neither of them resolved it."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
