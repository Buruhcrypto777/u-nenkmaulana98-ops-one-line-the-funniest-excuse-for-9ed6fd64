"""Write one deadpan excuse for being late to entry.txt."""

import os
from pathlib import Path

APOLOGY = "Sorry I'm late — I waited 20 minutes for my cat to adjourn"
MEETING = "the board meeting he was chairing from inside my left shoe."
LINE = f"{APOLOGY} {MEETING}"


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-200 characters")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
